"""
Enhanced Tesla Pathway Router

This module implements an enhanced toroidal logic router with DR9 fractal integration,
leveraging the core DR9 mathematics to provide more efficient pathways for logical
operations through the 9³ toroidal structure.

This is Phase 2 of the DR9 fractal integration framework, building on the mathematical
foundation established in Phase 1.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import logging
from collections import defaultdict
import os
import sys

# Import DR9 framework components from Phase 1
from components.dr9_mathematics import dr9_calculator
from components.tesla_pathway_router import TeslaPathwayRouter
from components.temporal_spatial_mapper import TemporalSpatialMapper

# Import existing toroidal components
from components.toroidal_logic_routing import OPERATION_TYPES, PATTERN_CATEGORIES

# Constants
TESLA_VALUES = [3, 6, 9]
FRACTAL_TIERS = 3
SPATIAL_BASE = 9
TEMPORAL_BASE = 729  # 9³ - Full spatial capacity 
CHUNK_FREQUENCY = 216  # Temporal_base / 3.375 (similar ratio to 240/72)

class EnhancedTeslaRouter:
    """
    Enhanced Tesla Router with DR9 Fractal Integration
    
    This class extends the toroidal logic routing system with the more advanced
    DR9 fractal integration framework, providing optimized pathways for logical
    operations through the 9³ structure with Tesla number alignment.
    """
    
    def __init__(self, spatial_dimensions=3, spatial_base=SPATIAL_BASE, 
                 temporal_base=TEMPORAL_BASE, chunk_frequency=CHUNK_FREQUENCY):
        """
        Initialize the enhanced Tesla router
        
        Args:
            spatial_dimensions: Number of dimensions in spatial structure (default 3)
            spatial_base: Base of spatial structure (default 9)
            temporal_base: Base frequency for temporal mapping (default 729)
            chunk_frequency: Chunk frequency for temporal alignment (default 216)
        """
        # Initialize DR9 framework components
        self.tesla_router = TeslaPathwayRouter(
            dimensions=spatial_dimensions,
            base=spatial_base
        )
        
        self.temporal_mapper = TemporalSpatialMapper(
            base_frequency=temporal_base,
            chunk_frequency=chunk_frequency,
            spatial_dimensions=spatial_dimensions,
            spatial_base=spatial_base
        )
        
        # Router configuration
        self.spatial_dimensions = spatial_dimensions
        self.spatial_base = spatial_base
        self.temporal_base = temporal_base
        self.chunk_frequency = chunk_frequency
        self.logger = logging.getLogger("EnhancedTeslaRouter")
        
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
            },
            'spatial_pathway_metrics': {
                'average_path_length': 0.0,
                'tesla_node_ratio': 0.0,
                'dr9_node_ratio': 0.0,
                'average_path_resistance': 0.0
            }
        }
        
        # Resistance cache for common operations
        self.resistance_cache = {}
        
        # Operation history for analysis
        self.operation_history = []
        
        # Initialize logical operation mapping in spatial-temporal space
        self._initialize_operation_mapping()
    
    def _initialize_operation_mapping(self):
        """Initialize mapping of logical operations to spatial-temporal positions"""
        self.operation_mapping = {}
        
        # Map each operation type to specific regions in the spatial structure
        for op_idx, operation in enumerate(OPERATION_TYPES):
            # Calculate spatial positions for this operation
            start_region = op_idx % self.spatial_base
            
            # Starting coordinates in each dimension
            start_coords = tuple(start_region if i == 0 else 0 
                               for i in range(self.spatial_dimensions))
            
            # Temporal indices for inputs, processing, and outputs
            chunk_size = int(self.temporal_base / self.chunk_frequency)
            input_temporal_indices = [
                op_idx * chunk_size,
                (op_idx * chunk_size + chunk_size // 2) % self.temporal_base
            ]
            processing_temporal_index = (op_idx * chunk_size + chunk_size * 2) % self.temporal_base
            output_temporal_index = (op_idx * chunk_size + chunk_size * 3) % self.temporal_base
            
            # Map to spatial coordinates
            input_spatial_coords = [
                self.temporal_mapper.temporal_to_spatial(idx) 
                for idx in input_temporal_indices
            ]
            processing_spatial_coords = self.temporal_mapper.temporal_to_spatial(processing_temporal_index)
            output_spatial_coords = self.temporal_mapper.temporal_to_spatial(output_temporal_index)
            
            # Create mapping
            self.operation_mapping[operation] = {
                'input_temporal': input_temporal_indices,
                'input_spatial': input_spatial_coords,
                'processing_temporal': processing_temporal_index,
                'processing_spatial': processing_spatial_coords,
                'output_temporal': output_temporal_index,
                'output_spatial': output_spatial_coords
            }
    
    def _normalize_for_tesla(self, value, operation_type=None):
        """
        Normalize a value to have a Tesla digital root
        
        Args:
            value: Value to normalize
            operation_type: Optional operation type for specific targeting
            
        Returns:
            (normalized_value, offset) tuple
        """
        # Use operation type to determine target Tesla value
        if operation_type in ['AND', 'OR', 'MULTIPLY', 'ADD']:
            target_tesla = 9  # These operations benefit most from DR9
        elif operation_type in ['XOR', 'SUBTRACT', 'DIVIDE']:
            target_tesla = 3  # These benefit from DR3
        elif operation_type in ['NAND', 'NOR', 'NOT']:
            target_tesla = 6  # These benefit from DR6
        else:
            target_tesla = None  # Use nearest Tesla
        
        # Use DR9 mathematics module for normalization
        normalized_value, offset = dr9_calculator.normalize_for_tesla(value, target_tesla)
        
        # Update normalization metrics
        if offset > 0:
            self.metrics['normalization_stats']['total_normalizations'] += 1
            self.metrics['normalization_stats']['avg_offset'] = (
                (self.metrics['normalization_stats']['avg_offset'] * 
                 (self.metrics['normalization_stats']['total_normalizations'] - 1) + 
                 offset) / self.metrics['normalization_stats']['total_normalizations']
            )
        
        return normalized_value, offset
    
    def _categorize_pattern(self, values):
        """
        Categorize a pattern based on digital root properties
        
        Args:
            values: List of values to categorize
            
        Returns:
            (category, symbol) tuple describing the pattern
        """
        # Calculate digital roots
        drs = [dr9_calculator.digital_root(val) for val in values]
        
        # Check pattern type
        if all(dr == 9 for dr in drs):
            return "Pure DR9", PATTERN_CATEGORIES["Pure Tesla"]
        elif all(dr in TESLA_VALUES for dr in drs):
            return "All Tesla", PATTERN_CATEGORIES["Pure Tesla"]
        elif any(dr == 9 for dr in drs):
            return "Contains DR9", PATTERN_CATEGORIES["Mixed Tesla"]
        elif any(dr in TESLA_VALUES for dr in drs):
            return "Contains Tesla", PATTERN_CATEGORIES["Mixed Tesla"]
        else:
            # Check if any are near Tesla numbers
            if any(abs(dr - tv) <= 1 for dr in drs for tv in TESLA_VALUES):
                return "Near Tesla", PATTERN_CATEGORIES["Near Tesla"]
            else:
                return "Non-Tesla", PATTERN_CATEGORIES["Far-from-Tesla"]
    
    def _calculate_resistance(self, values, operation_type=None):
        """
        Calculate pathway resistance for a set of values
        
        Args:
            values: List of values to calculate resistance for
            operation_type: Optional operation type
            
        Returns:
            Resistance value (0.0 to 1.0, lower is better)
        """
        # Check cache first
        cache_key = (tuple(values), operation_type)
        if cache_key in self.resistance_cache:
            return self.resistance_cache[cache_key]
        
        # Use DR9 mathematics to calculate resistance
        resistance = dr9_calculator.calculate_resistance(values, operation_type)
        
        # Store in cache
        self.resistance_cache[cache_key] = resistance
        
        return resistance
    
    def _find_optimal_pathway(self, start_coords, end_coords):
        """
        Find optimal pathway between two points in the spatial structure
        
        Args:
            start_coords: Starting coordinates
            end_coords: Ending coordinates
            
        Returns:
            (pathway, resistance, metrics) tuple
        """
        # Use Tesla pathway router to find optimal path
        pathway, resistance = self.tesla_router.find_optimal_tesla_path(start_coords, end_coords)
        
        # Calculate pathway metrics
        metrics = self.tesla_router.calculate_path_metrics(pathway)
        
        return pathway, resistance, metrics
    
    def _map_temporal_sequence(self, sequence_length, prefer_tesla=True, prefer_chunks=True):
        """
        Create an optimal temporal sequence of specified length
        
        Args:
            sequence_length: Desired sequence length
            prefer_tesla: Whether to prefer Tesla-aligned indices
            prefer_chunks: Whether to prefer chunk-aligned indices
            
        Returns:
            List of temporal indices
        """
        return self.temporal_mapper.find_optimal_temporal_sequence(
            length=sequence_length,
            prefer_tesla=prefer_tesla,
            prefer_chunks=prefer_chunks
        )
    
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
    
    def _log_operation(self, operation_type, inputs, normalized_inputs, result, pathway):
        """
        Log an operation for analysis and visualization
        
        Args:
            operation_type: Type of operation
            inputs: Original input values
            normalized_inputs: Normalized input values
            result: Operation result
            pathway: Spatial pathway used
        """
        # Create log entry
        log_entry = {
            'timestamp': time.time(),
            'operation_type': operation_type,
            'inputs': inputs,
            'normalized_inputs': normalized_inputs,
            'input_drs': [dr9_calculator.digital_root(val) for val in inputs],
            'normalized_drs': [dr9_calculator.digital_root(val) for val in normalized_inputs],
            'result': result,
            'result_dr': dr9_calculator.digital_root(result),
            'pathway': pathway
        }
        
        # Add to operation history
        self.operation_history.append(log_entry)
        
        # Limit history size
        if len(self.operation_history) > 100:
            self.operation_history.pop(0)
    
    def _update_metrics(self, operation_type, inputs, normalized_inputs, result, pathway_metrics):
        """
        Update performance metrics after an operation
        
        Args:
            operation_type: Type of operation
            inputs: Original input values
            normalized_inputs: Normalized input values
            result: Operation result
            pathway_metrics: Metrics for the spatial pathway
        """
        # Increment operations counter
        self.metrics['operations_executed'] += 1
        
        # Calculate resistances
        original_resistance = self._calculate_resistance(inputs, operation_type)
        normalized_resistance = self._calculate_resistance(normalized_inputs, operation_type)
        
        # Calculate resistance reduction
        reduction = ((original_resistance - normalized_resistance) / original_resistance) * 100
        reduction = max(0, min(100, reduction))  # Clamp to 0-100%
        
        # Update average resistance
        prev_avg = self.metrics['average_resistance']
        ops_count = self.metrics['operations_executed']
        self.metrics['average_resistance'] = (
            (prev_avg * (ops_count - 1) + normalized_resistance) / ops_count
        )
        
        # Update resistance reduction
        prev_reduction = self.metrics['resistance_reduction']
        self.metrics['resistance_reduction'] = (
            (prev_reduction * (ops_count - 1) + reduction) / ops_count
        )
        
        # Update pattern distribution
        pattern_category, _ = self._categorize_pattern(normalized_inputs)
        self.metrics['pattern_distribution'][pattern_category] += 1
        
        # Update Tesla inputs ratio
        tesla_count = sum(1 for val in normalized_inputs if dr9_calculator.is_tesla_number(val))
        tesla_ratio = tesla_count / len(normalized_inputs)
        prev_tesla_ratio = self.metrics['normalization_stats']['tesla_inputs_ratio']
        self.metrics['normalization_stats']['tesla_inputs_ratio'] = (
            (prev_tesla_ratio * (ops_count - 1) + tesla_ratio) / ops_count
        )
        
        # Update spatial pathway metrics
        prev_length = self.metrics['spatial_pathway_metrics']['average_path_length']
        self.metrics['spatial_pathway_metrics']['average_path_length'] = (
            (prev_length * (ops_count - 1) + pathway_metrics['length']) / ops_count
        )
        
        prev_tesla = self.metrics['spatial_pathway_metrics']['tesla_node_ratio']
        self.metrics['spatial_pathway_metrics']['tesla_node_ratio'] = (
            (prev_tesla * (ops_count - 1) + pathway_metrics['tesla_percentage'] / 100) / ops_count
        )
        
        prev_dr9 = self.metrics['spatial_pathway_metrics']['dr9_node_ratio']
        self.metrics['spatial_pathway_metrics']['dr9_node_ratio'] = (
            (prev_dr9 * (ops_count - 1) + pathway_metrics['dr9_percentage'] / 100) / ops_count
        )
        
        prev_resistance = self.metrics['spatial_pathway_metrics']['average_path_resistance']
        self.metrics['spatial_pathway_metrics']['average_path_resistance'] = (
            (prev_resistance * (ops_count - 1) + pathway_metrics['average_resistance']) / ops_count
        )
    
    def execute_operation(self, operation_type, inputs, mode='binary'):
        """
        Execute a logical operation using the enhanced Tesla routing system
        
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
            norm_val, offset = self._normalize_for_tesla(inp, operation_type)
            normalized_inputs.append(norm_val)
            offsets.append(offset)
        
        # Get operation mapping for this operation type
        op_mapping = self.operation_mapping[operation_type]
        
        # Create pathways between input and processing nodes, and between processing and output nodes
        input_pathways = []
        input_path_metrics = []
        
        for input_coords in op_mapping['input_spatial']:
            pathway, resistance, metrics = self._find_optimal_pathway(
                input_coords, op_mapping['processing_spatial']
            )
            input_pathways.append(pathway)
            input_path_metrics.append(metrics)
        
        # Path from processing to output
        output_pathway, output_resistance, output_metrics = self._find_optimal_pathway(
            op_mapping['processing_spatial'], op_mapping['output_spatial']
        )
        
        # Execute the operation based on mode
        if mode == 'binary':
            result = self._execute_logical_operation(operation_type, inputs)
            normalized_result = self._execute_logical_operation(operation_type, normalized_inputs)
        else:  # numerical mode
            result = self._execute_numerical_operation(operation_type, inputs)
            normalized_result = self._execute_numerical_operation(operation_type, normalized_inputs)
        
        # Combine all pathways for full routing path
        full_pathway = []
        for pathway in input_pathways:
            full_pathway.extend(pathway[:-1])  # Exclude last point to avoid duplicates
        full_pathway.extend(output_pathway)
        
        # Calculate combined pathway metrics
        combined_metrics = {
            'length': sum(metrics['length'] for metrics in input_path_metrics) + output_metrics['length'],
            'total_resistance': sum(metrics['total_resistance'] for metrics in input_path_metrics) + output_metrics['total_resistance'],
            'tesla_nodes': sum(metrics['tesla_nodes'] for metrics in input_path_metrics) + output_metrics['tesla_nodes'],
            'dr9_nodes': sum(metrics['dr9_nodes'] for metrics in input_path_metrics) + output_metrics['dr9_nodes'],
            'average_resistance': 0.0
        }
        
        # Calculate percentages and average resistance
        total_nodes = combined_metrics['length']
        combined_metrics['tesla_percentage'] = (combined_metrics['tesla_nodes'] / total_nodes) * 100 if total_nodes > 0 else 0
        combined_metrics['dr9_percentage'] = (combined_metrics['dr9_nodes'] / total_nodes) * 100 if total_nodes > 0 else 0
        combined_metrics['average_resistance'] = combined_metrics['total_resistance'] / total_nodes if total_nodes > 0 else 0
        
        # Determine resistance improvement from normalization
        original_resistance = self._calculate_resistance(inputs, operation_type)
        normalized_resistance = self._calculate_resistance(normalized_inputs, operation_type)
        resistance_reduction = ((original_resistance - normalized_resistance) / original_resistance) * 100
        
        # Log the operation
        self._log_operation(operation_type, inputs, normalized_inputs, result, full_pathway)
        
        # Update performance metrics
        self._update_metrics(operation_type, inputs, normalized_inputs, result, combined_metrics)
        
        # Calculate execution time
        execution_time = time.time() - start_time
        
        # Return operation results
        return {
            'operation_type': operation_type,
            'inputs': inputs,
            'normalized_inputs': normalized_inputs,
            'offsets': offsets,
            'result': result,
            'normalized_result': normalized_result,
            'original_resistance': original_resistance,
            'normalized_resistance': normalized_resistance,
            'resistance_reduction': resistance_reduction,
            'pathway': full_pathway,
            'pathway_metrics': combined_metrics,
            'pattern_category': self._categorize_pattern(normalized_inputs)[0],
            'pattern_symbol': self._categorize_pattern(normalized_inputs)[1],
            'execution_time': execution_time
        }
    
    def analyze_efficiency(self, num_trials=100, operation_types=None, value_range=(1, 100)):
        """
        Analyze routing efficiency through multiple trials
        
        Args:
            num_trials: Number of trials to run
            operation_types: List of operation types to test, or None for all
            value_range: Range of input values
            
        Returns:
            Dictionary of efficiency metrics
        """
        if operation_types is None:
            operation_types = OPERATION_TYPES
        
        results = []
        
        # Run trials
        for _ in range(num_trials):
            for op_type in operation_types:
                # Generate random inputs
                if op_type == 'NOT':
                    inputs = [np.random.randint(*value_range)]
                else:
                    inputs = [np.random.randint(*value_range) for _ in range(2)]
                
                # Execute operation
                result = self.execute_operation(op_type, inputs, mode='numerical')
                results.append(result)
        
        # Calculate aggregate metrics
        avg_reduction = sum(r['resistance_reduction'] for r in results) / len(results)
        avg_tesla_ratio = sum(r['pathway_metrics']['tesla_percentage'] for r in results) / len(results)
        avg_dr9_ratio = sum(r['pathway_metrics']['dr9_percentage'] for r in results) / len(results)
        
        # Categorize by operation type
        by_operation = {}
        for op_type in operation_types:
            op_results = [r for r in results if r['operation_type'] == op_type]
            if op_results:
                by_operation[op_type] = {
                    'count': len(op_results),
                    'avg_reduction': sum(r['resistance_reduction'] for r in op_results) / len(op_results),
                    'avg_tesla_ratio': sum(r['pathway_metrics']['tesla_percentage'] for r in op_results) / len(op_results),
                    'avg_dr9_ratio': sum(r['pathway_metrics']['dr9_percentage'] for r in op_results) / len(op_results)
                }
        
        return {
            'trials': num_trials,
            'operations': len(results),
            'avg_resistance_reduction': avg_reduction,
            'avg_tesla_ratio': avg_tesla_ratio,
            'avg_dr9_ratio': avg_dr9_ratio,
            'by_operation': by_operation
        }
    
    def visualize_operation_pathway(self, operation_result):
        """
        Create a 3D visualization of an operation pathway
        
        Args:
            operation_result: Result dictionary from execute_operation
            
        Returns:
            Plotly figure
        """
        pathway = operation_result['pathway']
        
        # Create figure
        fig = go.Figure()
        
        # Extract coordinates
        xs = [coord[0] for coord in pathway]
        ys = [coord[1] for coord in pathway]
        zs = [coord[2] for coord in pathway]
        
        # Get digital roots for coloring
        pathway_values = [self.tesla_router.get_node_value(coord) for coord in pathway]
        pathway_drs = [dr9_calculator.digital_root(val) for val in pathway_values]
        
        # Create hover texts
        hover_texts = []
        for i, (coords, val, dr) in enumerate(zip(pathway, pathway_values, pathway_drs)):
            is_tesla = "Yes" if dr in TESLA_VALUES else "No"
            is_dr9 = "Yes" if dr == 9 else "No"
            
            hover_texts.append(
                f"Node {i+1}/{len(pathway)}<br>" +
                f"Coords: {coords}<br>" +
                f"Value: {val}<br>" +
                f"Digital Root: {dr}<br>" +
                f"Tesla: {is_tesla}<br>" +
                f"DR9: {is_dr9}"
            )
        
        # Add pathway points
        fig.add_trace(go.Scatter3d(
            x=xs,
            y=ys,
            z=zs,
            mode='markers',
            marker=dict(
                size=6,
                color=pathway_drs,  # Color by digital root
                colorscale=[
                    [0, 'blue'],     # Non-Tesla (DR1, 2, 4, 5, 7, 8)
                    [0.33, 'green'],  # DR3
                    [0.66, 'orange'], # DR6
                    [1, 'red']       # DR9
                ],
                opacity=0.8
            ),
            hovertext=hover_texts,
            name="Pathway Nodes"
        ))
        
        # Add pathway lines
        fig.add_trace(go.Scatter3d(
            x=xs,
            y=ys,
            z=zs,
            mode='lines',
            line=dict(
                color='rgba(0, 0, 255, 0.7)',
                width=3
            ),
            name="Pathway"
        ))
        
        # Highlight special points
        
        # Input points
        input_coords = [operation_result['pathway'][0]] if operation_result['operation_type'] == 'NOT' else operation_result['pathway'][:2]
        input_xs = [coord[0] for coord in input_coords]
        input_ys = [coord[1] for coord in input_coords]
        input_zs = [coord[2] for coord in input_coords]
        
        fig.add_trace(go.Scatter3d(
            x=input_xs,
            y=input_ys,
            z=input_zs,
            mode='markers',
            marker=dict(
                size=10,
                color='green',
                symbol='circle'
            ),
            name="Inputs"
        ))
        
        # Output point
        output_coords = operation_result['pathway'][-1]
        
        fig.add_trace(go.Scatter3d(
            x=[output_coords[0]],
            y=[output_coords[1]],
            z=[output_coords[2]],
            mode='markers',
            marker=dict(
                size=10,
                color='red',
                symbol='circle'
            ),
            name="Output"
        ))
        
        # Update layout
        fig.update_layout(
            title=f"{operation_result['operation_type']} Operation Pathway",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='cube'
            ),
            width=800,
            height=700,
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        return fig
    
    def visualize_metrics(self):
        """
        Create visualizations of router performance metrics
        
        Returns:
            Dictionary of plotly figures
        """
        figures = {}
        
        # Resistance reduction over operations
        history_length = len(self.operation_history)
        if history_length > 1:
            # Create resistance reduction chart
            resistance_fig = go.Figure()
            
            x = list(range(history_length))
            original_resistances = [op['original_resistance'] for op in self.operation_history]
            normalized_resistances = [op['normalized_resistance'] for op in self.operation_history]
            reductions = [op['resistance_reduction'] for op in self.operation_history]
            
            resistance_fig.add_trace(go.Scatter(
                x=x,
                y=original_resistances,
                mode='lines',
                name='Original Resistance',
                line=dict(color='red', width=2)
            ))
            
            resistance_fig.add_trace(go.Scatter(
                x=x,
                y=normalized_resistances,
                mode='lines',
                name='Normalized Resistance',
                line=dict(color='green', width=2)
            ))
            
            resistance_fig.update_layout(
                title="Resistance Reduction through DR9 Normalization",
                xaxis_title="Operation Index",
                yaxis_title="Resistance",
                legend=dict(x=0, y=1, orientation='h'),
                template='plotly_white'
            )
            
            figures['resistance_reduction'] = resistance_fig
            
            # Create pattern distribution chart
            pattern_counts = defaultdict(int)
            for op in self.operation_history:
                pattern_category = op['pattern_category']
                pattern_counts[pattern_category] += 1
            
            pattern_fig = go.Figure(data=[
                go.Pie(
                    labels=list(pattern_counts.keys()),
                    values=list(pattern_counts.values()),
                    hole=0.4,
                    marker_colors=['red', 'orange', 'yellow', 'blue']
                )
            ])
            
            pattern_fig.update_layout(
                title="Operation Pattern Distribution",
                template='plotly_white'
            )
            
            figures['pattern_distribution'] = pattern_fig
            
            # Create pathway metrics chart
            metrics_fig = go.Figure()
            
            # Tesla nodes percentage
            tesla_percentages = [op['pathway_metrics']['tesla_percentage'] for op in self.operation_history]
            dr9_percentages = [op['pathway_metrics']['dr9_percentage'] for op in self.operation_history]
            
            metrics_fig.add_trace(go.Scatter(
                x=x,
                y=tesla_percentages,
                mode='lines',
                name='Tesla Nodes %',
                line=dict(color='orange', width=2)
            ))
            
            metrics_fig.add_trace(go.Scatter(
                x=x,
                y=dr9_percentages,
                mode='lines',
                name='DR9 Nodes %',
                line=dict(color='red', width=2)
            ))
            
            metrics_fig.update_layout(
                title="Pathway Quality Metrics",
                xaxis_title="Operation Index",
                yaxis_title="Percentage",
                legend=dict(x=0, y=1, orientation='h'),
                template='plotly_white'
            )
            
            figures['pathway_metrics'] = metrics_fig
        
        return figures
    
    def get_aggregate_metrics(self):
        """
        Get aggregate performance metrics
        
        Returns:
            Dictionary of aggregate metrics
        """
        return {
            'operations_executed': self.metrics['operations_executed'],
            'average_resistance': self.metrics['average_resistance'],
            'resistance_reduction': self.metrics['resistance_reduction'],
            'tesla_node_ratio': self.metrics['spatial_pathway_metrics']['tesla_node_ratio'],
            'dr9_node_ratio': self.metrics['spatial_pathway_metrics']['dr9_node_ratio'],
            'average_path_length': self.metrics['spatial_pathway_metrics']['average_path_length'],
            'average_path_resistance': self.metrics['spatial_pathway_metrics']['average_path_resistance'],
            'pattern_distribution': dict(self.metrics['pattern_distribution'])
        }


# For testing
if __name__ == "__main__":
    # Create router
    router = EnhancedTeslaRouter()
    
    # Test operation execution
    test_operations = [
        ('AND', [3, 6]),
        ('OR', [5, 7]),
        ('XOR', [9, 18]),
        ('NOT', [4])
    ]
    
    for op_type, inputs in test_operations:
        result = router.execute_operation(op_type, inputs, mode='numerical')
        print(f"{op_type} {inputs} = {result['result']}")
        print(f"Resistance reduction: {result['resistance_reduction']:.2f}%")
        print(f"Pathway Tesla nodes: {result['pathway_metrics']['tesla_percentage']:.2f}%")
        print(f"Pathway DR9 nodes: {result['pathway_metrics']['dr9_percentage']:.2f}%")
        print()
    
    # Analyze efficiency
    efficiency = router.analyze_efficiency(num_trials=10)
    print(f"Average resistance reduction: {efficiency['avg_resistance_reduction']:.2f}%")
    print(f"Average Tesla node ratio: {efficiency['avg_tesla_ratio']:.2f}%")
    print(f"Average DR9 node ratio: {efficiency['avg_dr9_ratio']:.2f}%")