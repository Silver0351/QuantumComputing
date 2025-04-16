"""
Toroidal Logic Routing with DR9 Alignment

This module implements logical operations through a toroidal mapping system where
operations follow paths of least resistance determined by digital root patterns.
Tesla numbers (3,6,9) create natural "logic highways" through the system,
minimizing resistance and maximizing operational efficiency.

Key components:
1. Digital Root Normalization for optimal pathway selection
2. Pattern Recognition for operation categorization
3. Resistance-Based Pathway Selection
4. Temporal Phase Alignment for time step coherence
5. Performance metrics tracking and visualization
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math
import time
from collections import defaultdict
import sys
import os

# Add parent directory to path for local imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from toroidal_multi_tier_model import ToroidalMultiTierModel, TESLA_VALUES
from temporal_serial_logging import TemporalSerialLogger

# Constants
OPERATION_TYPES = ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR', 'NOT']
PATTERN_CATEGORIES = {
    'Pure Tesla': '◆',  # Diamond
    'Mixed Tesla': '■',  # Square
    'Near Tesla': '▲',  # Triangle
    'Far-from-Tesla': '●'   # Circle
}

class ToroidalLogicRouter:
    """
    Implementation of the toroidal logic routing system with DR9 alignment
    for efficient logical operations.
    """
    
    def __init__(self, num_tiers=3, tier_resolution=9, use_dr9_alignment=True):
        """
        Initialize the toroidal logic router.
        
        Args:
            num_tiers: Number of nested tiers in the toroidal structure
            tier_resolution: Resolution (number of nodes) per tier
            use_dr9_alignment: Whether to use Digital Root 9 alignment
        """
        self.toroidal_model = ToroidalMultiTierModel(
            num_tiers=num_tiers,
            tier_resolution=tier_resolution,
            use_dr9_alignment=use_dr9_alignment
        )
        
        self.logger = TemporalSerialLogger(
            dimensions=3,
            tier_count=num_tiers,
            use_toroidal_compression=True
        )
        
        # Initialize performance metrics
        self.metrics = {
            'operations_executed': 0,
            'average_resistance': 0.0,
            'resistance_reduction': 0.0,
            'temporal_coherence': 0.0,
            'pattern_distribution': defaultdict(int),
            'pathway_efficiency': 0.0,
            'normalization_stats': {
                'total_normalizations': 0,
                'avg_offset': 0.0,
                'tesla_inputs_ratio': 0.0
            }
        }
        
        # Resistance cache for common operations
        self.resistance_cache = {}
        
        # Operation history for analysis
        self.operation_history = []
        
        # Initialize logical operation mapping
        self._initialize_logic_mapping()
    
    def _initialize_logic_mapping(self):
        """Initialize the mapping of logical operations to toroidal positions"""
        self.logic_mapping = {}
        
        # Map operations to specific tiers
        # Tier 0: Input collection
        # Tier 1: Operation processing
        # Tier 2: Result output
        
        # For each operation type, assign specific nodes
        for op_idx, operation in enumerate(OPERATION_TYPES):
            # Calculate optimal position based on operation type
            start_idx = (op_idx * 2) % self.toroidal_model.tier_resolution
            
            # Map operation to specific nodes in each tier
            self.logic_mapping[operation] = {
                'input_nodes': [
                    self.toroidal_model.tiers[0]['nodes'][start_idx],
                    self.toroidal_model.tiers[0]['nodes'][(start_idx + 1) % self.toroidal_model.tier_resolution]
                ],
                'processing_nodes': [
                    self.toroidal_model.tiers[1]['nodes'][start_idx]
                ],
                'output_nodes': [
                    self.toroidal_model.tiers[2]['nodes'][start_idx]
                ]
            }
    
    def _digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _normalize_input_value(self, value, operation_type):
        """
        Normalize input value based on digital root patterns
        for optimal processing in the specified operation type.
        
        Returns normalized value and offset for recovery.
        """
        dr = self._digital_root(value)
        
        # If already a Tesla number, no normalization needed
        if dr in TESLA_VALUES:
            return value, 0
        
        # Calculate optimal digital root based on operation
        if operation_type in ['AND', 'OR']:
            target_dr = 9  # Prefer DR9 for these operations
        else:
            # For other operations, prefer closest Tesla number
            tesla_diffs = [abs(dr - tv) for tv in TESLA_VALUES]
            target_dr = TESLA_VALUES[tesla_diffs.index(min(tesla_diffs))]
        
        # Find offset to reach target digital root
        if dr < target_dr:
            offset = target_dr - dr
        else:
            offset = 9 - (dr - target_dr) % 9
        
        # Normalize value
        normalized_value = value + offset
        
        # Update normalization statistics
        self.metrics['normalization_stats']['total_normalizations'] += 1
        self.metrics['normalization_stats']['avg_offset'] = (
            (self.metrics['normalization_stats']['avg_offset'] * 
             (self.metrics['normalization_stats']['total_normalizations'] - 1) + 
             offset) / self.metrics['normalization_stats']['total_normalizations']
        )
        
        return normalized_value, offset
    
    def _categorize_operation_pattern(self, inputs):
        """
        Categorize the operation pattern based on input digital roots.
        
        Returns pattern category and visual encoding.
        """
        # Calculate digital roots of inputs
        drs = [self._digital_root(inp) for inp in inputs]
        
        # Determine pattern category
        if all(dr in TESLA_VALUES for dr in drs):
            return "Pure Tesla", PATTERN_CATEGORIES["Pure Tesla"]
        elif any(dr in TESLA_VALUES for dr in drs):
            return "Mixed Tesla", PATTERN_CATEGORIES["Mixed Tesla"]
        elif any(abs(dr - tv) <= 1 for dr in drs for tv in TESLA_VALUES):
            return "Near Tesla", PATTERN_CATEGORIES["Near Tesla"]
        else:
            return "Far-from-Tesla", PATTERN_CATEGORIES["Far-from-Tesla"]
    
    def _calculate_resistance(self, inputs, operation_type):
        """
        Calculate the resistance coefficient for a logical operation
        based on input digital roots and operation type.
        
        Returns resistance value (lower is better).
        """
        # Check cache first
        cache_key = (tuple(inputs), operation_type)
        if cache_key in self.resistance_cache:
            return self.resistance_cache[cache_key]
        
        # Base resistance varies by operation complexity
        base_resistance = {
            'NOT': 0.8,
            'AND': 1.0,
            'OR': 1.0,
            'XOR': 1.2,
            'NAND': 1.1,
            'NOR': 1.1,
            'XNOR': 1.3
        }.get(operation_type, 1.0)
        
        # Calculate digital roots
        drs = [self._digital_root(inp) for inp in inputs]
        
        # Calculate alignment score based on digital roots
        alignment = 0.0
        
        # Special case for single input operations
        if len(drs) == 1:
            if drs[0] == 9:
                alignment = 1.0  # Perfect alignment for DR9
            elif drs[0] in TESLA_VALUES:
                alignment = 0.75  # Strong alignment for Tesla numbers
            else:
                alignment = 0.25  # Weak alignment for non-Tesla
        
        # For operations with multiple inputs
        elif len(drs) >= 2:
            # Check if all inputs have the same digital root
            if all(dr == drs[0] for dr in drs):
                if drs[0] == 9:
                    alignment = 1.0  # Perfect alignment for all DR9
                elif drs[0] in TESLA_VALUES:
                    alignment = 0.85  # Very strong for all same Tesla
                else:
                    alignment = 0.5  # Moderate for all same non-Tesla
            
            # Check if all inputs are Tesla numbers
            elif all(dr in TESLA_VALUES for dr in drs):
                alignment = 0.75  # Strong alignment for all Tesla
            
            # Check if at least one input is a Tesla number
            elif any(dr in TESLA_VALUES for dr in drs):
                alignment = 0.5  # Moderate alignment with some Tesla
            
            # Check for complementary digital roots (sum to 9)
            elif any(drs[i] + drs[j] == 9 for i in range(len(drs)) for j in range(i+1, len(drs))):
                alignment = 0.4  # Moderate alignment for complementary pairs
            
            else:
                alignment = 0.25  # Weak alignment for unrelated patterns
        
        # Calculate final resistance
        resistance = base_resistance * (1 - 0.75 * alignment)
        
        # Cache the result
        self.resistance_cache[cache_key] = resistance
        
        return resistance
    
    def _execute_logical_operation(self, operation_type, inputs):
        """
        Execute a logical operation using standard binary logic.
        
        Args:
            operation_type: Type of logical operation to perform
            inputs: List of input values
            
        Returns:
            Result of the logical operation
        """
        # Convert inputs to boolean for standard logical operations
        bool_inputs = [bool(inp) for inp in inputs]
        
        # Execute operation
        if operation_type == 'AND':
            return 1 if all(bool_inputs) else 0
        elif operation_type == 'OR':
            return 1 if any(bool_inputs) else 0
        elif operation_type == 'XOR':
            return 1 if sum(bool_inputs) % 2 == 1 else 0
        elif operation_type == 'NAND':
            return 0 if all(bool_inputs) else 1
        elif operation_type == 'NOR':
            return 0 if any(bool_inputs) else 1
        elif operation_type == 'XNOR':
            return 0 if sum(bool_inputs) % 2 == 1 else 1
        elif operation_type == 'NOT':
            return 0 if bool_inputs[0] else 1
        else:
            raise ValueError(f"Unknown operation type: {operation_type}")
    
    def _execute_numerical_operation(self, operation_type, inputs):
        """
        Execute a numerical operation based on operation type.
        This is for demonstrating digital root patterns in mathematical operations.
        
        Args:
            operation_type: Type of operation to perform
            inputs: List of input values
            
        Returns:
            Result of the numerical operation
        """
        if operation_type == 'AND':
            # Multiplication for AND
            result = 1
            for inp in inputs:
                result *= inp
            return result
        
        elif operation_type == 'OR':
            # Addition with cap for OR
            return sum(inputs)
        
        elif operation_type == 'XOR':
            # XOR implemented as sum of absolute differences
            result = inputs[0]
            for inp in inputs[1:]:
                result = abs(result - inp)
            return result
        
        elif operation_type == 'NAND':
            # Inverse of multiplication for NAND
            product = 1
            for inp in inputs:
                product *= inp
            return 1 if product == 0 else 0
        
        elif operation_type == 'NOR':
            # Inverse of sum for NOR
            return 1 if sum(inputs) == 0 else 0
        
        elif operation_type == 'XNOR':
            # Inverse of XOR
            xor_result = inputs[0]
            for inp in inputs[1:]:
                xor_result = abs(xor_result - inp)
            return 0 if xor_result else 1
        
        elif operation_type == 'NOT':
            # Simple inversion for NOT
            return 1 - inputs[0] if inputs[0] in [0, 1] else ~inputs[0]
        
        else:
            raise ValueError(f"Unknown operation type: {operation_type}")
    
    def execute_operation(self, operation_type, inputs, mode='binary'):
        """
        Execute a logical operation using the toroidal routing system.
        
        Args:
            operation_type: Type of logical operation (AND, OR, XOR, etc.)
            inputs: List of input values
            mode: Operation mode ('binary' for standard logic, 'numerical' for patterns)
            
        Returns:
            Dictionary containing operation results and metrics
        """
        start_time = time.time()
        
        # Validate operation type
        if operation_type not in OPERATION_TYPES:
            raise ValueError(f"Unsupported operation type: {operation_type}")
        
        # Validate inputs
        if operation_type == 'NOT' and len(inputs) != 1:
            raise ValueError("NOT operation requires exactly one input")
        elif operation_type != 'NOT' and len(inputs) < 2:
            raise ValueError(f"{operation_type} operation requires at least two inputs")
        
        # Normalize inputs for optimal routing
        normalized_inputs = []
        offsets = []
        
        for inp in inputs:
            norm_val, offset = self._normalize_input_value(inp, operation_type)
            normalized_inputs.append(norm_val)
            offsets.append(offset)
        
        # Categorize the operation pattern
        pattern_category, visual_pattern = self._categorize_operation_pattern(normalized_inputs)
        
        # Calculate resistance for this operation
        resistance = self._calculate_resistance(normalized_inputs, operation_type)
        
        # Calculate standard resistance (without normalization) for comparison
        standard_resistance = self._calculate_resistance(inputs, operation_type)
        
        # Calculate resistance reduction
        resistance_reduction = (standard_resistance - resistance) / standard_resistance * 100
        
        # Execute the operation based on mode
        if mode == 'binary':
            result = self._execute_logical_operation(operation_type, inputs)
            normalized_result = self._execute_logical_operation(operation_type, normalized_inputs)
        else:  # numerical mode
            result = self._execute_numerical_operation(operation_type, inputs)
            normalized_result = self._execute_numerical_operation(operation_type, normalized_inputs)
        
        # Check if results match (they should always match for binary mode)
        results_match = result == normalized_result if mode == 'binary' else True
        
        # Log the operation to the temporal logger
        self._log_operation(operation_type, inputs, normalized_inputs, result, resistance)
        
        # Update performance metrics
        self._update_metrics(operation_type, inputs, normalized_inputs, resistance, 
                           standard_resistance, pattern_category, results_match)
        
        # Calculate operation execution time
        execution_time = time.time() - start_time
        
        # Create operation record for history
        operation_record = {
            'operation_type': operation_type,
            'inputs': inputs,
            'normalized_inputs': normalized_inputs,
            'offsets': offsets,
            'result': result,
            'resistance': resistance,
            'standard_resistance': standard_resistance,
            'resistance_reduction': resistance_reduction,
            'pattern_category': pattern_category,
            'visual_pattern': visual_pattern,
            'execution_time': execution_time
        }
        
        # Add to operation history
        self.operation_history.append(operation_record)
        
        return operation_record
    
    def _log_operation(self, operation_type, inputs, normalized_inputs, result, resistance):
        """
        Log the operation to the temporal logger.
        
        Args:
            operation_type: Type of logical operation
            inputs: Original input values
            normalized_inputs: Normalized input values
            result: Operation result
            resistance: Resistance coefficient
        """
        # Create log data structure
        log_data = {
            1: {  # Dimension 1: Time
                0: {  # Tier 0: Basic operation data
                    'operation_type': operation_type,
                    'inputs': inputs,
                    'result': result,
                    'timestamp': time.time()
                }
            },
            2: {  # Dimension 2: Frequency/pattern domain
                0: {  # Tier 0: Input patterns
                    'input_drs': [self._digital_root(inp) for inp in inputs],
                    'normalized_drs': [self._digital_root(norm) for norm in normalized_inputs],
                    'pattern_signature': hash(tuple([self._digital_root(norm) for norm in normalized_inputs]))
                },
                1: {  # Tier 1: Processing patterns
                    'resistance': resistance,
                    'operation_type': operation_type
                }
            },
            3: {  # Dimension 3: Spatial domain
                0: {  # Tier 0: Input mapping
                    'input_nodes': [node['id'] for node in self.logic_mapping[operation_type]['input_nodes']]
                },
                1: {  # Tier 1: Processing mapping
                    'processing_nodes': [node['id'] for node in self.logic_mapping[operation_type]['processing_nodes']]
                },
                2: {  # Tier 2: Output mapping
                    'output_nodes': [node['id'] for node in self.logic_mapping[operation_type]['output_nodes']],
                    'result': result
                }
            }
        }
        
        # Log the state
        self.logger.log_state(log_data)
    
    def _update_metrics(self, operation_type, inputs, normalized_inputs, resistance, 
                      standard_resistance, pattern_category, results_match):
        """
        Update performance metrics based on operation results.
        
        Args:
            operation_type: Type of logical operation
            inputs: Original input values
            normalized_inputs: Normalized input values
            resistance: Actual resistance coefficient
            standard_resistance: Standard resistance (without normalization)
            pattern_category: Category of the operation pattern
            results_match: Whether normalized and standard results match
        """
        # Update operation count
        self.metrics['operations_executed'] += 1
        
        # Update average resistance (running average)
        self.metrics['average_resistance'] = (
            (self.metrics['average_resistance'] * (self.metrics['operations_executed'] - 1) + 
             resistance) / self.metrics['operations_executed']
        )
        
        # Update resistance reduction (running average)
        reduction = ((standard_resistance - resistance) / standard_resistance) * 100
        self.metrics['resistance_reduction'] = (
            (self.metrics['resistance_reduction'] * (self.metrics['operations_executed'] - 1) + 
             reduction) / self.metrics['operations_executed']
        )
        
        # Update pattern distribution
        self.metrics['pattern_distribution'][pattern_category] += 1
        
        # Update Tesla inputs ratio
        tesla_inputs = sum(1 for inp in inputs if self._digital_root(inp) in TESLA_VALUES)
        self.metrics['normalization_stats']['tesla_inputs_ratio'] = (
            (self.metrics['normalization_stats']['tesla_inputs_ratio'] * 
             (self.metrics['operations_executed'] - 1) + 
             tesla_inputs / len(inputs)) / self.metrics['operations_executed']
        )
        
        # Update pathway efficiency based on resistance
        # Lower resistance = higher efficiency
        efficiency = 1.0 - (resistance / standard_resistance)
        self.metrics['pathway_efficiency'] = (
            (self.metrics['pathway_efficiency'] * (self.metrics['operations_executed'] - 1) + 
             efficiency) / self.metrics['operations_executed']
        )
        
        # Update temporal coherence based on results matching
        # (In a real system, this would be more sophisticated)
        coherence_factor = 1.0 if results_match else 0.0
        self.metrics['temporal_coherence'] = (
            (self.metrics['temporal_coherence'] * (self.metrics['operations_executed'] - 1) + 
             coherence_factor) / self.metrics['operations_executed']
        )
    
    def analyze_operation_history(self, operation_type=None, last_n=None):
        """
        Analyze operation history to extract patterns and performance metrics.
        
        Args:
            operation_type: Filter by operation type, or None for all
            last_n: Analyze only the last N operations, or None for all
            
        Returns:
            Dictionary of analysis results
        """
        # Filter history if needed
        history = self.operation_history
        
        if operation_type:
            history = [op for op in history if op['operation_type'] == operation_type]
        
        if last_n is not None:
            history = history[-last_n:]
        
        if not history:
            return {"error": "No matching operations in history"}
        
        # Calculate average metrics
        avg_resistance = sum(op['resistance'] for op in history) / len(history)
        avg_reduction = sum(op['resistance_reduction'] for op in history) / len(history)
        avg_time = sum(op['execution_time'] for op in history) / len(history)
        
        # Calculate pattern distribution
        pattern_dist = defaultdict(int)
        for op in history:
            pattern_dist[op['pattern_category']] += 1
        
        # Convert to percentages
        total_ops = len(history)
        pattern_distribution = {
            category: (count / total_ops) * 100 
            for category, count in pattern_dist.items()
        }
        
        # Analyze Tesla number prevalence
        tesla_inputs = 0
        total_inputs = 0
        
        for op in history:
            for inp in op['inputs']:
                total_inputs += 1
                if self._digital_root(inp) in TESLA_VALUES:
                    tesla_inputs += 1
        
        tesla_ratio = (tesla_inputs / total_inputs) * 100 if total_inputs > 0 else 0
        
        return {
            "operations_analyzed": len(history),
            "avg_resistance": avg_resistance,
            "avg_resistance_reduction": avg_reduction,
            "avg_execution_time": avg_time,
            "pattern_distribution": pattern_distribution,
            "tesla_input_ratio": tesla_ratio
        }
    
    def visualize_resistance_comparison(self, history=None):
        """
        Create a visualization comparing standard vs. DR9-aligned resistance.
        
        Args:
            history: List of operations to visualize, or None for all history
            
        Returns:
            Plotly figure object
        """
        # Use provided history or all history
        if history is None:
            history = self.operation_history
            
        if not history:
            # Create empty figure with message if no data
            fig = go.Figure()
            fig.add_annotation(
                text="No operation data available",
                xref="paper", yref="paper",
                x=0.5, y=0.5,
                showarrow=False,
                font=dict(size=20)
            )
            return fig
        
        # Extract data for visualization
        op_types = [op['operation_type'] for op in history]
        standard_resistance = [op['standard_resistance'] for op in history]
        aligned_resistance = [op['resistance'] for op in history]
        reductions = [op['resistance_reduction'] for op in history]
        
        # Create figure with subplots
        fig = make_subplots(rows=2, cols=1, 
                           subplot_titles=("Resistance Comparison", "Resistance Reduction (%)"),
                           vertical_spacing=0.2,
                           shared_xaxes=True)
        
        # Add traces for resistance comparison
        fig.add_trace(
            go.Bar(
                x=op_types,
                y=standard_resistance,
                name="Standard Resistance",
                marker_color='rgb(158,202,225)'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=op_types,
                y=aligned_resistance,
                name="DR9-Aligned Resistance",
                marker_color='rgb(94,217,108)'
            ),
            row=1, col=1
        )
        
        # Add trace for resistance reduction
        fig.add_trace(
            go.Bar(
                x=op_types,
                y=reductions,
                name="Resistance Reduction",
                marker_color='rgb(255,161,90)'
            ),
            row=2, col=1
        )
        
        # Update layout
        fig.update_layout(
            title="DR9 Alignment Resistance Benefits",
            barmode='group',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            ),
            template="plotly_dark",
            height=600
        )
        
        # Update y-axes labels
        fig.update_yaxes(title_text="Resistance Coefficient", row=1, col=1)
        fig.update_yaxes(title_text="Reduction (%)", row=2, col=1)
        
        return fig
    
    def visualize_pattern_distribution(self):
        """
        Create a visualization of pattern distribution in operations.
        
        Returns:
            Plotly figure object
        """
        # Extract pattern distribution data
        categories = list(self.metrics['pattern_distribution'].keys())
        if not categories:
            # Create empty figure with message if no data
            fig = go.Figure()
            fig.add_annotation(
                text="No pattern data available",
                xref="paper", yref="paper",
                x=0.5, y=0.5,
                showarrow=False,
                font=dict(size=20)
            )
            return fig
        
        values = list(self.metrics['pattern_distribution'].values())
        total = sum(values)
        percentages = [(v / total) * 100 for v in values] if total > 0 else []
        
        # Associate visual patterns with categories
        visual_patterns = [PATTERN_CATEGORIES.get(cat, "●") for cat in categories]
        
        # Colors for categories
        colors = {
            'Pure Tesla': 'rgb(255,161,90)',
            'Mixed Tesla': 'rgb(94,217,108)',
            'Near Tesla': 'rgb(158,202,225)',
            'Far-from-Tesla': 'rgb(180,180,180)'
        }
        
        category_colors = [colors.get(cat, 'rgb(180,180,180)') for cat in categories]
        
        # Create pie chart
        fig = go.Figure(data=[go.Pie(
            labels=[f"{cat} {vis} ({p:.1f}%)" for cat, vis, p in zip(categories, visual_patterns, percentages)],
            values=values,
            hole=.4,
            marker_colors=category_colors
        )])
        
        # Update layout
        fig.update_layout(
            title="Operation Pattern Distribution",
            template="plotly_dark",
            height=500,
            annotations=[dict(
                text=f'Total: {total}',
                x=0.5, y=0.5,
                font_size=20,
                showarrow=False
            )]
        )
        
        return fig
    
    def visualize_performance_metrics(self):
        """
        Create a visualization of performance metrics.
        
        Returns:
            Plotly figure object
        """
        if self.metrics['operations_executed'] == 0:
            # Create empty figure with message if no data
            fig = go.Figure()
            fig.add_annotation(
                text="No performance data available",
                xref="paper", yref="paper",
                x=0.5, y=0.5,
                showarrow=False,
                font=dict(size=20)
            )
            return fig
        
        # Metrics to visualize
        metrics = [
            {'name': 'Pathway Efficiency', 'value': self.metrics['pathway_efficiency'] * 100},
            {'name': 'Resistance Reduction', 'value': self.metrics['resistance_reduction']},
            {'name': 'Temporal Coherence', 'value': self.metrics['temporal_coherence'] * 100},
            {'name': 'Tesla Inputs Ratio', 'value': self.metrics['normalization_stats']['tesla_inputs_ratio'] * 100}
        ]
        
        # Create gauge charts
        fig = make_subplots(
            rows=2, 
            cols=2,
            specs=[[{'type': 'indicator'}, {'type': 'indicator'}],
                  [{'type': 'indicator'}, {'type': 'indicator'}]],
            subplot_titles=[m['name'] for m in metrics]
        )
        
        # Color scheme based on value
        def get_color(value):
            if value >= 75:
                return "green"
            elif value >= 50:
                return "yellowgreen"
            elif value >= 25:
                return "orange"
            else:
                return "red"
        
        # Add gauge charts
        for i, metric in enumerate(metrics):
            row = i // 2 + 1
            col = i % 2 + 1
            
            fig.add_trace(
                go.Indicator(
                    mode="gauge+number",
                    value=metric['value'],
                    gauge={
                        'axis': {'range': [0, 100]},
                        'bar': {'color': get_color(metric['value'])},
                        'steps': [
                            {'range': [0, 25], 'color': "lightgray"},
                            {'range': [25, 50], 'color': "gray"},
                            {'range': [50, 75], 'color': "lightgreen"},
                            {'range': [75, 100], 'color': "darkgreen"}
                        ]
                    },
                    number={'suffix': "%", 'font': {'size': 24}},
                    title={'text': metric['name'], 'font': {'size': 14}}
                ),
                row=row, col=col
            )
        
        # Update layout
        fig.update_layout(
            title="DR9 Alignment Performance Metrics",
            template="plotly_dark",
            height=600
        )
        
        return fig
    
    def _plot_toroidal_pathway(self, operation_record):
        """
        Create a 3D visualization of the operation pathway through the toroid.
        
        Args:
            operation_record: Record of operation with pathway information
            
        Returns:
            Plotly figure object
        """
        # Create 3D figure
        fig = go.Figure()
        
        # Get operation mapping
        operation_type = operation_record['operation_type']
        mapping = self.logic_mapping[operation_type]
        
        # Extract node positions
        input_nodes = mapping['input_nodes']
        processing_nodes = mapping['processing_nodes']
        output_nodes = mapping['output_nodes']
        
        # Plot input nodes
        for i, node in enumerate(input_nodes):
            x, y = node['position']
            # Z position for visualization
            z = 0
            
            # Node color based on digital root of input
            dr = self._digital_root(operation_record['inputs'][i] if i < len(operation_record['inputs']) else 0)
            if dr == 9:
                color = 'red'
            elif dr in [3, 6]:
                color = 'orange'
            else:
                color = 'blue'
            
            # Add node
            fig.add_trace(go.Scatter3d(
                x=[x], y=[y], z=[z],
                mode='markers',
                marker=dict(
                    size=15,
                    color=color
                ),
                name=f"Input {i+1}: {operation_record['inputs'][i] if i < len(operation_record['inputs']) else 'N/A'}"
            ))
        
        # Plot processing nodes
        for i, node in enumerate(processing_nodes):
            x, y = node['position']
            # Z position for processing tier
            z = 1
            
            # Add node
            fig.add_trace(go.Scatter3d(
                x=[x], y=[y], z=[z],
                mode='markers',
                marker=dict(
                    size=20,
                    color='green',
                    symbol='diamond'
                ),
                name=f"Processing: {operation_type}"
            ))
        
        # Plot output nodes
        for i, node in enumerate(output_nodes):
            x, y = node['position']
            # Z position for output tier
            z = 2
            
            # Node color based on digital root of result
            dr = self._digital_root(operation_record['result'])
            if dr == 9:
                color = 'red'
            elif dr in [3, 6]:
                color = 'orange'
            else:
                color = 'blue'
            
            # Add node
            fig.add_trace(go.Scatter3d(
                x=[x], y=[y], z=[z],
                mode='markers',
                marker=dict(
                    size=15,
                    color=color
                ),
                name=f"Result: {operation_record['result']}"
            ))
        
        # Create pathways
        # Input to processing
        for i, input_node in enumerate(input_nodes):
            if i < len(processing_nodes):
                processing_node = processing_nodes[i % len(processing_nodes)]
                
                x = [input_node['position'][0], processing_node['position'][0]]
                y = [input_node['position'][1], processing_node['position'][1]]
                z = [0, 1]
                
                fig.add_trace(go.Scatter3d(
                    x=x, y=y, z=z,
                    mode='lines',
                    line=dict(
                        color='yellow',
                        width=5
                    ),
                    name=f"Input {i+1} Path"
                ))
        
        # Processing to output
        for i, proc_node in enumerate(processing_nodes):
            if i < len(output_nodes):
                output_node = output_nodes[i % len(output_nodes)]
                
                x = [proc_node['position'][0], output_node['position'][0]]
                y = [proc_node['position'][1], output_node['position'][1]]
                z = [1, 2]
                
                fig.add_trace(go.Scatter3d(
                    x=x, y=y, z=z,
                    mode='lines',
                    line=dict(
                        color='cyan',
                        width=5
                    ),
                    name="Result Path"
                ))
        
        # Update layout
        fig.update_layout(
            title=f"{operation_type} Operation Pathway (Pattern: {operation_record['pattern_category']})",
            scene=dict(
                xaxis_title="X Position",
                yaxis_title="Y Position",
                zaxis_title="Tier",
                aspectmode='manual',
                aspectratio=dict(x=1, y=1, z=0.8)
            ),
            template="plotly_dark",
            height=700
        )
        
        return fig

def run_demo_operations():
    """
    Run a demonstration of various logical operations with the toroidal router.
    
    Returns:
        Dictionary of results for different operations
    """
    # Create the router
    router = ToroidalLogicRouter()
    
    # Test cases for different operations
    test_cases = [
        {'op': 'AND', 'inputs': [3, 6]},
        {'op': 'AND', 'inputs': [9, 9]},
        {'op': 'AND', 'inputs': [5, 7]},
        {'op': 'OR', 'inputs': [3, 6]},
        {'op': 'OR', 'inputs': [9, 0]},
        {'op': 'OR', 'inputs': [4, 2]},
        {'op': 'XOR', 'inputs': [3, 6]},
        {'op': 'XOR', 'inputs': [9, 9]},
        {'op': 'XOR', 'inputs': [5, 2]},
        {'op': 'NOT', 'inputs': [9]},
        {'op': 'NOT', 'inputs': [3]},
        {'op': 'NOT', 'inputs': [5]}
    ]
    
    # Run operations
    results = []
    for test in test_cases:
        result = router.execute_operation(test['op'], test['inputs'])
        results.append(result)
    
    # Run numerical mode for pattern demonstration
    numerical_results = []
    for test in test_cases:
        result = router.execute_operation(test['op'], test['inputs'], mode='numerical')
        numerical_results.append(result)
    
    # Run complex demo with 4-bit adder simulation
    adder_results = simulate_4bit_adder(router)
    
    return {
        'binary_results': results,
        'numerical_results': numerical_results,
        'adder_results': adder_results,
        'metrics': router.metrics,
        'analysis': router.analyze_operation_history()
    }

def simulate_4bit_adder(router):
    """
    Simulate a 4-bit adder using the toroidal logic router.
    
    Args:
        router: ToroidalLogicRouter instance
        
    Returns:
        Dictionary with simulation results
    """
    # 4-bit input values to add
    a = 9  # 1001 in binary
    b = 6  # 0110 in binary
    
    # Extract individual bits
    a_bits = [(a >> i) & 1 for i in range(4)]
    b_bits = [(b >> i) & 1 for i in range(4)]
    
    # Initialize carry and results
    carry = 0
    sum_bits = []
    
    # Operation records
    operations = []
    
    # Process each bit position
    for i in range(4):
        # Calculate XOR of a and b
        xor1_result = router.execute_operation('XOR', [a_bits[i], b_bits[i]])
        operations.append(xor1_result)
        
        # Calculate XOR of previous result and carry
        xor2_result = router.execute_operation('XOR', [xor1_result['result'], carry])
        operations.append(xor2_result)
        
        # Add bit to sum
        sum_bits.append(xor2_result['result'])
        
        # Calculate carry
        and1_result = router.execute_operation('AND', [a_bits[i], b_bits[i]])
        operations.append(and1_result)
        
        and2_result = router.execute_operation('AND', [xor1_result['result'], carry])
        operations.append(and2_result)
        
        or_result = router.execute_operation('OR', [and1_result['result'], and2_result['result']])
        operations.append(or_result)
        
        # Update carry for next bit
        carry = or_result['result']
    
    # Calculate final result
    result = 0
    for i, bit in enumerate(sum_bits):
        result |= (bit << i)
    
    return {
        'a': a,
        'b': b,
        'expected_sum': a + b,
        'calculated_sum': result,
        'operations': operations
    }

if __name__ == "__main__":
    # Run demo operations
    results = run_demo_operations()
    
    # Print summary
    print("Toroidal Logic Router Demonstration")
    print("-" * 40)
    print(f"Operations Executed: {results['metrics']['operations_executed']}")
    print(f"Average Resistance Reduction: {results['metrics']['resistance_reduction']:.2f}%")
    print(f"Pattern Distribution: {dict(results['metrics']['pattern_distribution'])}")
    print(f"Pathway Efficiency: {results['metrics']['pathway_efficiency'] * 100:.2f}%")
    print("-" * 40)
    print("4-bit Adder Simulation:")
    print(f"  {results['adder_results']['a']} + {results['adder_results']['b']} = {results['adder_results']['calculated_sum']}")
"""