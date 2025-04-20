"""
Temporal Trajectory Prediction Module

This module implements advanced predictive capabilities for computational string
trajectories across temporal dimensions, leveraging resonance patterns from
the existing analysis framework to project future states.

Features:
1. Multi-step trajectory forecasting using Tesla node patterns
2. Bifurcation analysis for identifying critical decision points
3. Resonant pathway prediction between computational strings
4. Temporal stability assessment for predicted trajectories
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from .polyphonic_calculus_bridge import calculate_digital_root

# Constants for trajectory prediction
PREDICTION_HORIZON = 5  # Default steps to predict into the future
TESLA_NODE_WEIGHT = 0.7  # Weighting for Tesla nodes in trajectory prediction
RESONANCE_THRESHOLD = 0.85  # Minimum threshold for resonance detection
BIFURCATION_THRESHOLD = 0.1  # Threshold for detecting bifurcation points

class TemporalTrajectoryPredictor:
    """
    Predicts future trajectory paths for computational strings
    using resonance patterns and Tesla node alignments.
    """
    
    def __init__(self, bridge):
        """
        Initialize the temporal trajectory predictor.
        
        Args:
            bridge: The PolyphonicCalculusBridge instance
        """
        self.bridge = bridge
        self.prediction_cache = {}
        self.trajectory_history = {}
        self.bifurcation_points = {}
        self.resonance_pathways = {}
    
    def _extract_string_features(self, string_name):
        """
        Extract features from a computational string for trajectory prediction.
        
        Args:
            string_name: Name of the computational string
            
        Returns:
            features: Dictionary of trajectory-relevant features
        """
        string = self.bridge.get_string(string_name)
        if not string or len(string.states) == 0:
            return None
        
        # Extract state values and Tesla positions
        values = []
        notes = []
        tesla_positions = []
        tesla_values = []
        
        for i, state in enumerate(string.states):
            value = state.value
            values.append(value)
            notes.append(state.note)
            
            dr = calculate_digital_root(int(value))
            if dr in [3, 6, 9]:
                tesla_positions.append(i)
                tesla_values.append(value)
        
        # Convert to arrays for numerical processing
        values_array = np.array(values)
        
        # Calculate temporal features
        features = {
            "values": values_array,
            "notes": notes,
            "length": len(values),
            "tesla_positions": tesla_positions,
            "tesla_values": tesla_values,
            "digital_roots": [calculate_digital_root(int(v)) for v in values],
            "first_differences": np.diff(values_array),
            "second_differences": np.diff(values_array, n=2) if len(values_array) > 2 else np.array([]),
            "periodic_patterns": self._detect_periodic_patterns(values_array),
            "tesla_pattern": self._analyze_tesla_pattern(tesla_positions, len(values))
        }
        
        return features
    
    def _detect_periodic_patterns(self, values):
        """
        Detect periodic patterns in the value sequence.
        
        Args:
            values: Array of values
            
        Returns:
            patterns: Dictionary of detected patterns
        """
        # Simple pattern detection using autocorrelation
        if len(values) < 4:
            return {"detected": False}
        
        # Compute autocorrelation
        n = len(values)
        mean = np.mean(values)
        var = np.var(values)
        
        if var == 0:  # Constant sequence
            return {"detected": True, "period": 1, "strength": 1.0}
        
        # Normalize values
        normalized = (values - mean) / np.sqrt(var)
        
        # Compute autocorrelation for different lags
        max_lag = min(n // 2, 10)  # Check up to half the sequence or 10 lags
        correlations = []
        
        for lag in range(1, max_lag + 1):
            # Correlation between sequence and lagged sequence
            corr = np.corrcoef(normalized[lag:], normalized[:-lag])[0, 1]
            correlations.append(corr)
        
        # Find the strongest correlation
        correlations = np.array(correlations)
        if len(correlations) == 0:
            return {"detected": False}
            
        max_corr_idx = np.argmax(correlations)
        max_corr = correlations[max_corr_idx]
        period = max_corr_idx + 1
        
        # Determine if pattern is strong enough
        pattern_detected = max_corr > 0.5
        
        return {
            "detected": pattern_detected,
            "period": period,
            "strength": max_corr,
            "correlations": correlations.tolist()
        }
    
    def _analyze_tesla_pattern(self, tesla_positions, sequence_length):
        """
        Analyze the pattern of Tesla nodes within the sequence.
        
        Args:
            tesla_positions: List of Tesla node positions
            sequence_length: Total length of the sequence
            
        Returns:
            tesla_pattern: Dictionary with Tesla pattern analysis
        """
        if not tesla_positions:
            return {"detected": False}
        
        # Calculate intervals between Tesla nodes
        tesla_intervals = np.diff(tesla_positions)
        
        # Check for consistent interval pattern
        if len(tesla_intervals) < 2:
            return {
                "detected": False,
                "positions": tesla_positions,
                "density": len(tesla_positions) / max(1, sequence_length)
            }
        
        # Check if intervals follow a pattern
        unique_intervals, counts = np.unique(tesla_intervals, return_counts=True)
        dominant_interval = unique_intervals[np.argmax(counts)]
        dominant_ratio = np.max(counts) / len(tesla_intervals)
        
        # Determine if a clear pattern exists
        pattern_detected = dominant_ratio > 0.5  # More than half follow the same interval
        
        return {
            "detected": pattern_detected,
            "positions": tesla_positions,
            "density": len(tesla_positions) / max(1, sequence_length),
            "intervals": tesla_intervals.tolist(),
            "dominant_interval": int(dominant_interval),
            "pattern_strength": dominant_ratio
        }
    
    def _predict_next_values(self, features, steps=PREDICTION_HORIZON):
        """
        Predict future values based on extracted features.
        
        Args:
            features: Dictionary of trajectory-relevant features
            steps: Number of steps to predict
            
        Returns:
            predictions: Dictionary with prediction results
        """
        if features is None:
            return None
        
        values = features["values"]
        if len(values) < 3:
            return {"error": "Insufficient data for prediction"}
        
        # Initialize prediction arrays
        predicted_values = np.zeros(steps)
        prediction_confidence = np.zeros(steps)
        
        # Extract pattern information
        periodic_patterns = features["periodic_patterns"]
        tesla_pattern = features["tesla_pattern"]
        
        # Determine prediction method based on available patterns
        if periodic_patterns["detected"] and periodic_patterns["strength"] > 0.7:
            # Use detected periodic pattern
            period = periodic_patterns["period"]
            
            for i in range(steps):
                # Use the value from the corresponding position in the cycle
                idx = (len(values) - period + (i % period)) % len(values)
                predicted_values[i] = values[idx]
                
                # Confidence decreases with distance
                prediction_confidence[i] = periodic_patterns["strength"] * (0.95 ** i)
        
        elif tesla_pattern["detected"]:
            # Use Tesla pattern for prediction
            # This approach leverages the structure provided by Tesla nodes
            
            # Get the last Tesla position
            last_tesla_pos = tesla_pattern["positions"][-1] if tesla_pattern["positions"] else -1
            
            # Get the dominant interval between Tesla nodes
            interval = tesla_pattern["dominant_interval"] if "dominant_interval" in tesla_pattern else 3
            
            # Track the next expected Tesla positions
            next_tesla_positions = []
            for i in range(steps):
                pos = last_tesla_pos + interval * (i + 1)
                if pos < len(values) + steps:
                    next_tesla_positions.append(pos - len(values))
            
            # Calculate the first and second differences
            first_diff = features["first_differences"]
            second_diff = features["second_differences"]
            
            # Use a combination of trend and acceleration for prediction
            avg_first_diff = np.mean(first_diff[-3:]) if len(first_diff) >= 3 else np.mean(first_diff)
            avg_second_diff = np.mean(second_diff[-3:]) if len(second_diff) >= 3 else 0
            
            # Initialize with the last value
            next_value = values[-1]
            
            for i in range(steps):
                # Update value using first and second differences
                next_value = next_value + avg_first_diff + (i * avg_second_diff / 2)
                
                # If this is a predicted Tesla position, adjust to ensure digital root is 3, 6, or 9
                if i in next_tesla_positions:
                    # Find the nearest value with digital root 3, 6, or 9
                    dr = calculate_digital_root(int(next_value))
                    if dr not in [3, 6, 9]:
                        # Adjust to nearest Tesla value
                        tesla_values = []
                        for adj in range(-10, 11):
                            adj_value = next_value + adj
                            if calculate_digital_root(int(adj_value)) in [3, 6, 9]:
                                tesla_values.append((adj_value, abs(adj)))
                        
                        # Sort by distance from original prediction
                        tesla_values.sort(key=lambda x: x[1])
                        
                        if tesla_values:
                            next_value = tesla_values[0][0]
                            # Boost confidence for Tesla nodes
                            prediction_confidence[i] = min(0.9, prediction_confidence[i] + 0.2)
                
                predicted_values[i] = next_value
                
                # Confidence decreases with distance and increases for Tesla nodes
                base_confidence = 0.9 * (0.9 ** i)
                is_tesla = i in next_tesla_positions
                prediction_confidence[i] = base_confidence * (1.2 if is_tesla else 1.0)
        
        else:
            # Fallback to trend-based prediction
            # Use polynomial fitting for smooth trajectory prediction
            
            # Calculate polynomial coefficients (quadratic fit)
            x = np.arange(len(values))
            coeffs = np.polyfit(x, values, min(2, len(values) - 1))
            
            # Predict future values
            for i in range(steps):
                next_x = len(values) + i
                next_value = np.polyval(coeffs, next_x)
                predicted_values[i] = next_value
                
                # Confidence decreases with distance
                prediction_confidence[i] = 0.8 * (0.85 ** i)
        
        # Create prediction results
        predictions = {
            "values": predicted_values.tolist(),
            "confidence": prediction_confidence.tolist(),
            "digital_roots": [calculate_digital_root(int(v)) for v in predicted_values],
            "tesla_nodes": [i for i, dr in enumerate(predictions["digital_roots"]) if dr in [3, 6, 9]],
            "method": (
                "periodic" if periodic_patterns["detected"] else 
                "tesla" if tesla_pattern["detected"] else 
                "trend"
            )
        }
        
        # Identify bifurcation points
        # These are points where the trajectory could diverge significantly
        bifurcation_points = []
        for i in range(1, steps):
            # Check for Tesla transitions (entering or leaving Tesla node)
            is_prev_tesla = predictions["digital_roots"][i-1] in [3, 6, 9]
            is_curr_tesla = predictions["digital_roots"][i] in [3, 6, 9]
            
            if is_prev_tesla != is_curr_tesla:
                # Transition between Tesla and non-Tesla states is a potential bifurcation
                bifurcation_points.append({
                    "position": i,
                    "value": predicted_values[i],
                    "confidence": prediction_confidence[i],
                    "type": "tesla_transition",
                    "description": f"{'Entering' if is_curr_tesla else 'Leaving'} Tesla node state"
                })
            
            # Check for significant value changes
            elif i > 1:
                prev_diff = abs(predicted_values[i-1] - predicted_values[i-2])
                curr_diff = abs(predicted_values[i] - predicted_values[i-1])
                
                if curr_diff > prev_diff * (1 + BIFURCATION_THRESHOLD):
                    # Significant acceleration in value change
                    bifurcation_points.append({
                        "position": i,
                        "value": predicted_values[i],
                        "confidence": prediction_confidence[i],
                        "type": "acceleration",
                        "description": "Significant acceleration in value change"
                    })
        
        predictions["bifurcation_points"] = bifurcation_points
        
        return predictions
    
    def predict_string_trajectory(self, string_name, steps=PREDICTION_HORIZON):
        """
        Predict the future trajectory of a computational string.
        
        Args:
            string_name: Name of the computational string
            steps: Number of steps to predict
            
        Returns:
            trajectory: Dictionary with trajectory prediction
        """
        # Extract features from the string
        features = self._extract_string_features(string_name)
        if features is None:
            return {"error": "Unable to extract features from string"}
        
        # Predict next values
        predictions = self._predict_next_values(features, steps)
        if predictions is None:
            return {"error": "Unable to generate predictions"}
        
        # Create complete trajectory
        trajectory = {
            "string_name": string_name,
            "original_values": features["values"].tolist(),
            "original_digital_roots": features["digital_roots"],
            "original_tesla_positions": features["tesla_positions"],
            "predicted_values": predictions["values"],
            "predicted_digital_roots": predictions["digital_roots"],
            "predicted_tesla_nodes": predictions["tesla_nodes"],
            "prediction_confidence": predictions["confidence"],
            "bifurcation_points": predictions["bifurcation_points"],
            "prediction_method": predictions["method"],
            "prediction_horizon": steps,
            "has_periodic_pattern": features["periodic_patterns"]["detected"],
            "has_tesla_pattern": features["tesla_pattern"]["detected"]
        }
        
        # Cache this trajectory
        self.trajectory_history[string_name] = trajectory
        
        return trajectory
    
    def analyze_resonance_pathways(self, string_names, steps=PREDICTION_HORIZON):
        """
        Analyze resonance pathways between multiple computational strings.
        
        Args:
            string_names: List of computational string names
            steps: Number of steps to predict
            
        Returns:
            resonance_analysis: Dictionary with resonance pathways
        """
        if len(string_names) < 2:
            return {"error": "At least two strings are required for resonance analysis"}
        
        # Predict trajectories for all strings
        trajectories = {}
        for name in string_names:
            trajectory = self.predict_string_trajectory(name, steps)
            if "error" not in trajectory:
                trajectories[name] = trajectory
        
        if not trajectories:
            return {"error": "Unable to predict trajectories for strings"}
        
        # Analyze resonance patterns between trajectories
        resonance_points = []
        
        # Compare each pair of strings
        string_pairs = []
        for i, name1 in enumerate(trajectories.keys()):
            for name2 in list(trajectories.keys())[i+1:]:
                string_pairs.append((name1, name2))
                
                # Get predicted values and Tesla nodes
                values1 = trajectories[name1]["predicted_values"]
                values2 = trajectories[name2]["predicted_values"]
                tesla1 = trajectories[name1]["predicted_tesla_nodes"]
                tesla2 = trajectories[name2]["predicted_tesla_nodes"]
                
                # Find Tesla alignment points
                for pos1 in tesla1:
                    for pos2 in tesla2:
                        # Check if Tesla nodes are within 1 step of each other
                        if abs(pos1 - pos2) <= 1:
                            # Calculate resonance strength
                            base_strength = 1.0 - abs(pos1 - pos2) * 0.2
                            
                            # Stronger resonance if digital roots match exactly
                            dr1 = calculate_digital_root(int(values1[pos1]))
                            dr2 = calculate_digital_root(int(values2[pos2]))
                            
                            root_match = dr1 == dr2
                            resonance_strength = base_strength * (1.2 if root_match else 1.0)
                            
                            if resonance_strength >= RESONANCE_THRESHOLD:
                                resonance_points.append({
                                    "string_pair": [name1, name2],
                                    "positions": [pos1, pos2],
                                    "values": [values1[pos1], values2[pos2]],
                                    "digital_roots": [dr1, dr2],
                                    "resonance_strength": resonance_strength,
                                    "resonance_type": "tesla_alignment",
                                    "description": (
                                        f"Tesla nodes at positions {pos1} and {pos2} with "
                                        f"{'matching' if root_match else 'different'} digital roots"
                                    )
                                })
        
        # Calculate overall resonance metrics
        overall_resonance = 0.0
        if resonance_points:
            # Average resonance strength across all points
            overall_resonance = sum(point["resonance_strength"] for point in resonance_points) / len(resonance_points)
        
        # Compile resonance analysis
        resonance_analysis = {
            "string_names": string_names,
            "string_pairs": string_pairs,
            "resonance_points": resonance_points,
            "overall_resonance": overall_resonance,
            "resonance_threshold": RESONANCE_THRESHOLD,
            "prediction_horizon": steps
        }
        
        # Save resonance pathways
        key = "+".join(sorted(string_names))
        self.resonance_pathways[key] = resonance_analysis
        
        return resonance_analysis
    
    def assess_temporal_stability(self, string_name, steps=PREDICTION_HORIZON):
        """
        Assess the temporal stability of a predicted trajectory.
        
        Args:
            string_name: Name of the computational string
            steps: Number of steps to predict
            
        Returns:
            stability_assessment: Dictionary with stability metrics
        """
        # Predict trajectory
        trajectory = self.predict_string_trajectory(string_name, steps)
        if "error" in trajectory:
            return trajectory
        
        # Extract key data
        predicted_values = trajectory["predicted_values"]
        confidence = trajectory["prediction_confidence"]
        predicted_tesla = trajectory["predicted_tesla_nodes"]
        bifurcation_points = trajectory["bifurcation_points"]
        
        # Calculate stability metrics
        
        # 1. Value volatility (normalized rate of change)
        volatility = 0.0
        if len(predicted_values) > 1:
            diffs = [abs(predicted_values[i] - predicted_values[i-1]) for i in range(1, len(predicted_values))]
            volatility = np.mean(diffs) / max(abs(predicted_values[0]), 1.0)
        
        # 2. Tesla node density
        tesla_density = len(predicted_tesla) / max(1, steps)
        
        # 3. Bifurcation density
        bifurcation_density = len(bifurcation_points) / max(1, steps)
        
        # 4. Average prediction confidence
        avg_confidence = np.mean(confidence) if confidence else 0.0
        
        # 5. Stability score - higher is more stable
        stability_score = (
            avg_confidence * 0.4 +  # Weight confidence
            (1.0 - volatility) * 0.3 +  # Lower volatility is better
            tesla_density * 0.2 +  # More Tesla nodes indicate stability
            (1.0 - bifurcation_density) * 0.1  # Fewer bifurcations is better
        ) * 100.0  # Convert to percentage
        
        # Determine stability category
        if stability_score >= 80:
            stability_category = "Very Stable"
            description = (
                "Highly predictable trajectory with excellent confidence, "
                "low volatility, and strong Tesla node presence."
            )
        elif stability_score >= 65:
            stability_category = "Stable"
            description = (
                "Predictable trajectory with good confidence, "
                "moderate volatility, and adequate Tesla node presence."
            )
        elif stability_score >= 50:
            stability_category = "Moderately Stable"
            description = (
                "Generally predictable trajectory with reasonable confidence, "
                "but some volatility and potential bifurcation points."
            )
        elif stability_score >= 35:
            stability_category = "Somewhat Unstable"
            description = (
                "Partially predictable trajectory with lower confidence, "
                "higher volatility, and multiple bifurcation points."
            )
        else:
            stability_category = "Highly Unstable"
            description = (
                "Difficult to predict trajectory with low confidence, "
                "high volatility, and numerous bifurcation points."
            )
        
        # Compile stability assessment
        stability_assessment = {
            "string_name": string_name,
            "stability_score": stability_score,
            "stability_category": stability_category,
            "description": description,
            "metrics": {
                "value_volatility": volatility,
                "tesla_density": tesla_density,
                "bifurcation_density": bifurcation_density,
                "average_confidence": avg_confidence
            },
            "trajectory": trajectory
        }
        
        return stability_assessment

def visualize_trajectory_prediction(trajectory):
    """
    Create a visualization of a predicted trajectory.
    
    Args:
        trajectory: Dictionary with trajectory prediction from TemporalTrajectoryPredictor
        
    Returns:
        fig: Plotly figure with trajectory visualization
    """
    if "error" in trajectory:
        return None
    
    # Create figure with subplots
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=("Value Trajectory", "Prediction Confidence"),
        vertical_spacing=0.15,
        row_heights=[0.7, 0.3]
    )
    
    # Extract data
    original_values = trajectory["original_values"]
    predicted_values = trajectory["predicted_values"]
    original_tesla = trajectory["original_tesla_positions"]
    predicted_tesla = trajectory["predicted_tesla_nodes"]
    
    # Adjust indices for prediction part
    x_original = list(range(len(original_values)))
    x_predicted = list(range(len(original_values), len(original_values) + len(predicted_values)))
    
    # Combine for a continuous line
    x_combined = x_original + x_predicted
    y_combined = original_values + predicted_values
    
    # 1. Plot the trajectory
    # Original values
    fig.add_trace(
        go.Scatter(
            x=x_original,
            y=original_values,
            mode="lines+markers",
            name="Original Values",
            line=dict(color="royalblue", width=2),
            marker=dict(size=8)
        ),
        row=1, col=1
    )
    
    # Predicted values
    fig.add_trace(
        go.Scatter(
            x=x_predicted,
            y=predicted_values,
            mode="lines+markers",
            name="Predicted Values",
            line=dict(color="firebrick", width=2, dash="dash"),
            marker=dict(size=8)
        ),
        row=1, col=1
    )
    
    # Highlight Tesla nodes in original
    if original_tesla:
        fig.add_trace(
            go.Scatter(
                x=[x_original[i] for i in original_tesla],
                y=[original_values[i] for i in original_tesla],
                mode="markers",
                name="Original Tesla Nodes",
                marker=dict(
                    symbol="star",
                    size=14,
                    color="gold",
                    line=dict(width=2, color="black")
                )
            ),
            row=1, col=1
        )
    
    # Highlight Tesla nodes in prediction
    if predicted_tesla:
        fig.add_trace(
            go.Scatter(
                x=[x_predicted[i] for i in predicted_tesla],
                y=[predicted_values[i] for i in predicted_tesla],
                mode="markers",
                name="Predicted Tesla Nodes",
                marker=dict(
                    symbol="star",
                    size=14,
                    color="gold",
                    line=dict(width=2, color="black")
                )
            ),
            row=1, col=1
        )
    
    # Highlight bifurcation points
    if "bifurcation_points" in trajectory and trajectory["bifurcation_points"]:
        bifurcation_x = [x_predicted[p["position"]] for p in trajectory["bifurcation_points"]]
        bifurcation_y = [p["value"] for p in trajectory["bifurcation_points"]]
        
        fig.add_trace(
            go.Scatter(
                x=bifurcation_x,
                y=bifurcation_y,
                mode="markers",
                name="Bifurcation Points",
                marker=dict(
                    symbol="diamond",
                    size=12,
                    color="red",
                    line=dict(width=2, color="black")
                )
            ),
            row=1, col=1
        )
    
    # Add vertical line separating original and prediction
    fig.add_shape(
        type="line",
        x0=len(original_values) - 0.5, x1=len(original_values) - 0.5,
        y0=min(y_combined) - 10, y1=max(y_combined) + 10,
        line=dict(color="gray", width=2, dash="dot"),
        row=1, col=1
    )
    
    # Add "Present" label
    fig.add_annotation(
        x=len(original_values) - 0.5,
        y=max(y_combined) + 5,
        text="Present",
        showarrow=False,
        font=dict(color="gray", size=12),
        row=1, col=1
    )
    
    # 2. Plot prediction confidence
    if "prediction_confidence" in trajectory:
        confidence = trajectory["prediction_confidence"]
        
        fig.add_trace(
            go.Bar(
                x=x_predicted,
                y=[c * 100 for c in confidence],  # Convert to percentage
                name="Confidence",
                marker_color="rgba(50, 171, 96, 0.7)"
            ),
            row=2, col=1
        )
    
    # Update layout
    fig.update_layout(
        title=f"Trajectory Prediction for '{trajectory['string_name']}'",
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.3,
            xanchor="center",
            x=0.5
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=700
    )
    
    # Update axes
    fig.update_xaxes(title_text="Sequence Position", row=1, col=1)
    fig.update_yaxes(title_text="Value", row=1, col=1)
    
    fig.update_xaxes(title_text="Prediction Position", row=2, col=1)
    fig.update_yaxes(title_text="Confidence (%)", range=[0, 100], row=2, col=1)
    
    # Add prediction method annotation
    method = trajectory.get("prediction_method", "unknown")
    method_desc = {
        "periodic": "Periodic Pattern Detection",
        "tesla": "Tesla Node Alignment",
        "trend": "Polynomial Trend Analysis"
    }.get(method, "Unknown Method")
    
    fig.add_annotation(
        x=0.02, y=0.98,
        xref="paper", yref="paper",
        text=f"Method: {method_desc}",
        showarrow=False,
        font=dict(color="white", size=12),
        align="left",
        bgcolor="rgba(0,0,0,0.5)",
        bordercolor="white",
        borderwidth=1,
        borderpad=4,
        xanchor="left",
        yanchor="top"
    )
    
    return fig

def visualize_resonance_pathways(resonance_analysis, predictor):
    """
    Create a visualization of resonance pathways between strings.
    
    Args:
        resonance_analysis: Resonance analysis from TemporalTrajectoryPredictor
        predictor: TemporalTrajectoryPredictor instance
        
    Returns:
        fig: Plotly figure with resonance visualization
    """
    if "error" in resonance_analysis or not resonance_analysis["resonance_points"]:
        return None
    
    # Create figure
    fig = go.Figure()
    
    # Get trajectories for all strings
    string_names = resonance_analysis["string_names"]
    trajectories = {}
    
    for name in string_names:
        if name in predictor.trajectory_history:
            trajectories[name] = predictor.trajectory_history[name]
    
    if not trajectories:
        return None
    
    # Set up colors for different strings
    string_colors = {
        name: f"hsl({i * 360 / len(string_names)}, 70%, 50%)"
        for i, name in enumerate(string_names)
    }
    
    # Plot trajectories
    for name, trajectory in trajectories.items():
        # Original values
        original_values = trajectory["original_values"]
        predicted_values = trajectory["predicted_values"]
        x_original = list(range(len(original_values)))
        x_predicted = list(range(len(original_values), len(original_values) + len(predicted_values)))
        
        # Plot original values
        fig.add_trace(
            go.Scatter(
                x=x_original,
                y=original_values,
                mode="lines",
                name=f"{name} (Original)",
                line=dict(color=string_colors[name], width=2)
            )
        )
        
        # Plot predicted values
        fig.add_trace(
            go.Scatter(
                x=x_predicted,
                y=predicted_values,
                mode="lines",
                name=f"{name} (Predicted)",
                line=dict(color=string_colors[name], width=2, dash="dash")
            )
        )
        
        # Highlight Tesla nodes in prediction
        predicted_tesla = trajectory["predicted_tesla_nodes"]
        if predicted_tesla:
            fig.add_trace(
                go.Scatter(
                    x=[x_predicted[i] for i in predicted_tesla],
                    y=[predicted_values[i] for i in predicted_tesla],
                    mode="markers",
                    name=f"{name} (Tesla Nodes)",
                    marker=dict(
                        symbol="star",
                        size=10,
                        color=string_colors[name],
                        line=dict(width=1, color="black")
                    ),
                    showlegend=False
                )
            )
    
    # Highlight resonance points
    for point in resonance_analysis["resonance_points"]:
        name1, name2 = point["string_pair"]
        pos1, pos2 = point["positions"]
        
        # Get trajectory data
        traj1 = trajectories[name1]
        traj2 = trajectories[name2]
        
        # Calculate actual positions (offset by original length)
        x1 = len(traj1["original_values"]) + pos1
        x2 = len(traj2["original_values"]) + pos2
        
        y1 = point["values"][0]
        y2 = point["values"][1]
        
        # Add resonance connector line
        fig.add_trace(
            go.Scatter(
                x=[x1, x2],
                y=[y1, y2],
                mode="lines",
                line=dict(
                    color="rgba(255, 255, 255, 0.7)",
                    width=2,
                    dash="dot"
                ),
                name=f"Resonance ({point['resonance_strength']:.2f})",
                showlegend=True if point == resonance_analysis["resonance_points"][0] else False
            )
        )
        
        # Add resonance markers
        for i, (x, y, name) in enumerate([(x1, y1, name1), (x2, y2, name2)]):
            fig.add_trace(
                go.Scatter(
                    x=[x],
                    y=[y],
                    mode="markers",
                    marker=dict(
                        symbol="circle",
                        size=12,
                        color="white",
                        line=dict(
                            color=string_colors[name],
                            width=2
                        )
                    ),
                    name=f"Resonance Point ({name})",
                    showlegend=True if i == 0 and point == resonance_analysis["resonance_points"][0] else False
                )
            )
    
    # Add vertical line for present time
    min_original_length = min(len(traj["original_values"]) for traj in trajectories.values())
    
    # Find min and max y-values for vertical line
    all_values = []
    for traj in trajectories.values():
        all_values.extend(traj["original_values"])
        all_values.extend(traj["predicted_values"])
    
    y_min = min(all_values) - 10
    y_max = max(all_values) + 10
    
    fig.add_shape(
        type="line",
        x0=min_original_length - 0.5, x1=min_original_length - 0.5,
        y0=y_min, y1=y_max,
        line=dict(color="gray", width=2, dash="dot")
    )
    
    fig.add_annotation(
        x=min_original_length - 0.5,
        y=y_max,
        text="Present",
        showarrow=False,
        font=dict(color="gray", size=12)
    )
    
    # Add overall resonance annotation
    fig.add_annotation(
        x=0.02, y=0.98,
        xref="paper", yref="paper",
        text=f"Overall Resonance: {resonance_analysis['overall_resonance'] * 100:.2f}%",
        showarrow=False,
        font=dict(color="white", size=14),
        align="left",
        bgcolor="rgba(0,0,0,0.5)",
        bordercolor="white",
        borderwidth=1,
        borderpad=4,
        xanchor="left",
        yanchor="top"
    )
    
    # Update layout
    fig.update_layout(
        title="Resonance Pathways Between Computational Strings",
        xaxis=dict(title="Sequence Position"),
        yaxis=dict(title="Value"),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        legend=dict(
            groupclick="toggleitem"
        ),
        height=600
    )
    
    return fig