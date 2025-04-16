"""
Toroidal Logic Framework with DR9 Alignment

This module implements a framework for testing the theory of logical operations
through toroidal mapping with Digital Root 9 alignment. It creates a system where
logical operations are guided by resistance coefficients in a toroidal environment,
allowing for energy-guided logical pathways rather than explicitly programmed gates.

Key components:
1. DR9 pattern analysis for logical operations
2. Toroidal mapping of logical functions
3. Resistance coefficient calculation for logic pathways
4. Temporal cross-section visualization of logic evolution
5. Pre/post boolean function buffering
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from matplotlib import animation
from matplotlib.colors import LinearSegmentedColormap
import os
import sys
import time
import math

# For interactive vizualizations
try:
    import plotly.graph_objects as go
    import plotly.express as px
    from plotly.subplots import make_subplots
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False

# Local imports - these will use relative imports if module is imported
try:
    from braided_toroidal_simulation import BraidedToroidalVortex
    from temporal_serial_logging import TemporalSerialLogger
except ImportError:
    print("Warning: Unable to import supporting modules. Some functionality may be limited.")


class LogicalOperation:
    """
    Represents a logical operation in the toroidal environment.
    Each operation has a type, input nodes, and output nodes.
    """
    
    def __init__(self, operation_type, inputs=None, outputs=None, resistance=None):
        """
        Initialize a logical operation.
        
        Args:
            operation_type: Type of logical operation (AND, OR, XOR, etc.)
            inputs: List of input node indices
            outputs: List of output node indices
            resistance: Base resistance coefficient for this operation
        """
        self.operation_type = operation_type
        self.inputs = inputs or []
        self.outputs = outputs or []
        self.resistance = resistance
        
        # Default resistance values if none provided
        if self.resistance is None:
            # Assign default resistance values based on operation complexity
            if operation_type == "NOT":
                self.resistance = 0.1  # Simplest operation
            elif operation_type in ["AND", "OR"]:
                self.resistance = 0.2  # Basic operations
            elif operation_type in ["NAND", "NOR"]:
                self.resistance = 0.25  # Slightly more complex
            elif operation_type in ["XOR", "XNOR"]:
                self.resistance = 0.3  # More complex
            else:
                self.resistance = 0.5  # Default for unknown operations
    
    def calculate_adjusted_resistance(self, digital_roots):
        """
        Calculate adjusted resistance based on digital root alignment.
        
        Args:
            digital_roots: Digital roots of input values
            
        Returns:
            Adjusted resistance coefficient
        """
        # Basic implementation - improve with actual DR9 pattern analysis
        if all(dr == 9 for dr in digital_roots):
            # Perfect DR9 alignment has minimal resistance
            return self.resistance * 0.5
        elif any(dr in [3, 6, 9] for dr in digital_roots):
            # Partial Tesla number alignment
            return self.resistance * 0.75
        else:
            # No special alignment
            return self.resistance


class ToroidalLogicNode:
    """
    Represents a node in the toroidal logic environment.
    Each node has a position, value, digital root, and connections.
    """
    
    def __init__(self, position, value=0, logical_state=False):
        """
        Initialize a node in the toroidal environment.
        
        Args:
            position: (tier, angle) position in the toroidal structure
            value: Numerical value associated with the node
            logical_state: Boolean state of the node
        """
        self.position = position
        self.value = value
        self.logical_state = logical_state
        self.digital_root = self._calculate_digital_root(value)
        self.connections = []  # List of connected node indices
        self.operations = []   # List of logical operations this node participates in
    
    def _calculate_digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def update_value(self, new_value):
        """Update the node's value and recalculate digital root"""
        self.value = new_value
        self.digital_root = self._calculate_digital_root(new_value)
    
    def update_logical_state(self, new_state):
        """Update the node's logical state"""
        self.logical_state = new_state


class ToroidalLogicSystem:
    """
    Main class implementing the toroidal logic framework with DR9 alignment.
    """
    
    def __init__(self, num_tiers=3, tier_resolution=9, use_dr9_alignment=True):
        """
        Initialize the toroidal logic system.
        
        Args:
            num_tiers: Number of tiers in the toroidal structure
            tier_resolution: Number of nodes per tier
            use_dr9_alignment: Whether to use DR9 alignment for optimization
        """
        self.num_tiers = num_tiers
        self.tier_resolution = tier_resolution
        self.use_dr9_alignment = use_dr9_alignment
        
        # Initialize toroidal structure
        self.nodes = self._initialize_nodes()
        
        # Initialize logical operations
        self.logical_operations = []
        
        # Create temporal logger for tracking system evolution
        self.logger = TemporalSerialLogger(
            dimensions=2,  # Logical state and node value
            tier_count=num_tiers,
            use_toroidal_compression=True
        )
        
        # Pre/post boolean function buffer
        self.logic_buffer = {}  # Maps input patterns to precomputed outputs
        
        # Initialize underlying toroidal system (if available)
        try:
            self.toroidal_system = BraidedToroidalVortex(
                num_tiers=num_tiers,
                tier_resolution=tier_resolution,
                use_dr9_alignment=use_dr9_alignment
            )
            self.has_toroidal_system = True
        except (ImportError, NameError):
            self.has_toroidal_system = False
    
    def _initialize_nodes(self):
        """Initialize the toroidal structure with nodes"""
        nodes = []
        
        # Create nodes for each tier and angular position
        for tier in range(self.num_tiers):
            tier_nodes = []
            for angle_idx in range(self.tier_resolution):
                # Calculate angle in radians
                angle = (2 * np.pi * angle_idx) / self.tier_resolution
                
                # Create node with position (tier, angle)
                node = ToroidalLogicNode(position=(tier, angle))
                tier_nodes.append(node)
            
            nodes.append(tier_nodes)
        
        return nodes
    
    def add_logical_operation(self, operation_type, input_positions, output_positions):
        """
        Add a logical operation to the system.
        
        Args:
            operation_type: Type of logical operation (AND, OR, XOR, etc.)
            input_positions: List of (tier, angle_idx) for input nodes
            output_positions: List of (tier, angle_idx) for output nodes
            
        Returns:
            Index of the new operation in the logical_operations list
        """
        # Create the logical operation
        operation = LogicalOperation(operation_type)
        
        # Add input and output node indices
        for tier, angle_idx in input_positions:
            if 0 <= tier < self.num_tiers and 0 <= angle_idx < self.tier_resolution:
                node = self.nodes[tier][angle_idx]
                operation.inputs.append((tier, angle_idx))
                node.operations.append(len(self.logical_operations))
        
        for tier, angle_idx in output_positions:
            if 0 <= tier < self.num_tiers and 0 <= angle_idx < self.tier_resolution:
                node = self.nodes[tier][angle_idx]
                operation.outputs.append((tier, angle_idx))
                node.operations.append(len(self.logical_operations))
        
        # Add the operation to the list
        self.logical_operations.append(operation)
        
        return len(self.logical_operations) - 1
    
    def execute_logical_operation(self, operation_idx):
        """
        Execute a logical operation based on its inputs.
        
        Args:
            operation_idx: Index of the operation to execute
            
        Returns:
            Boolean result of the operation
        """
        if operation_idx < 0 or operation_idx >= len(self.logical_operations):
            raise IndexError(f"Operation index {operation_idx} out of range")
        
        operation = self.logical_operations[operation_idx]
        
        # Get input states
        input_states = []
        for tier, angle_idx in operation.inputs:
            node = self.nodes[tier][angle_idx]
            input_states.append(node.logical_state)
        
        # If no inputs, can't execute
        if not input_states:
            return False
        
        # Calculate result based on operation type
        result = False
        
        if operation.operation_type == "AND":
            result = all(input_states)
        elif operation.operation_type == "OR":
            result = any(input_states)
        elif operation.operation_type == "XOR":
            result = sum(input_states) % 2 == 1
        elif operation.operation_type == "NOT":
            result = not input_states[0] if input_states else False
        elif operation.operation_type == "NAND":
            result = not all(input_states)
        elif operation.operation_type == "NOR":
            result = not any(input_states)
        elif operation.operation_type == "XNOR":
            result = sum(input_states) % 2 == 0
        else:
            # Unknown operation type
            result = False
        
        # Update output nodes
        for tier, angle_idx in operation.outputs:
            node = self.nodes[tier][angle_idx]
            node.update_logical_state(result)
        
        return result
    
    def calculate_pathway_resistance(self, operation_idx):
        """
        Calculate the resistance of a logical pathway based on DR9 alignment.
        
        Args:
            operation_idx: Index of the logical operation
            
        Returns:
            Resistance coefficient for the operation pathway
        """
        if operation_idx < 0 or operation_idx >= len(self.logical_operations):
            raise IndexError(f"Operation index {operation_idx} out of range")
        
        operation = self.logical_operations[operation_idx]
        
        # Get digital roots of input nodes
        digital_roots = []
        for tier, angle_idx in operation.inputs:
            node = self.nodes[tier][angle_idx]
            digital_roots.append(node.digital_root)
        
        # Calculate adjusted resistance based on digital root alignment
        return operation.calculate_adjusted_resistance(digital_roots)
    
    def find_least_resistance_pathways(self):
        """
        Find the logical pathways with least resistance based on DR9 alignment.
        
        Returns:
            List of operation indices sorted by increasing resistance
        """
        # Calculate resistance for each logical operation
        resistances = []
        for i in range(len(self.logical_operations)):
            resistance = self.calculate_pathway_resistance(i)
            resistances.append((i, resistance))
        
        # Sort by resistance (ascending)
        resistances.sort(key=lambda x: x[1])
        
        # Return operation indices in order of increasing resistance
        return [idx for idx, _ in resistances]
    
    def precompute_logic_buffer(self):
        """
        Precompute logic outputs for all possible input combinations.
        This creates a buffer that can be used for faster execution.
        """
        # For each logical operation
        for op_idx, operation in enumerate(self.logical_operations):
            # Get number of inputs
            num_inputs = len(operation.inputs)
            if num_inputs == 0:
                continue
            
            # Generate all possible input combinations (for binary logic)
            for i in range(2 ** num_inputs):
                # Convert to binary and pad with zeros
                binary = bin(i)[2:].zfill(num_inputs)
                
                # Create input pattern
                input_pattern = tuple(bit == '1' for bit in binary)
                
                # Execute operation manually for this input pattern
                result = False
                
                if operation.operation_type == "AND":
                    result = all(input_pattern)
                elif operation.operation_type == "OR":
                    result = any(input_pattern)
                elif operation.operation_type == "XOR":
                    result = sum(input_pattern) % 2 == 1
                elif operation.operation_type == "NOT":
                    result = not input_pattern[0] if input_pattern else False
                elif operation.operation_type == "NAND":
                    result = not all(input_pattern)
                elif operation.operation_type == "NOR":
                    result = not any(input_pattern)
                elif operation.operation_type == "XNOR":
                    result = sum(input_pattern) % 2 == 0
                
                # Store in buffer
                buffer_key = (op_idx, input_pattern)
                self.logic_buffer[buffer_key] = result
    
    def execute_logical_step(self):
        """
        Execute all logical operations in order of least resistance.
        
        Returns:
            Dictionary mapping operation indices to their results
        """
        results = {}
        
        # Find pathway order based on resistance
        pathway_order = self.find_least_resistance_pathways()
        
        # Execute operations in order
        for op_idx in pathway_order:
            result = self.execute_logical_operation(op_idx)
            results[op_idx] = result
        
        return results
    
    def simulate_logic_flow(self, steps=10, input_patterns=None):
        """
        Simulate the flow of logical operations through the toroidal structure.
        
        Args:
            steps: Number of time steps to simulate
            input_patterns: List of input patterns to apply at each step
                           Each pattern is a dictionary mapping (tier, angle_idx) to boolean value
                           
        Returns:
            Dictionary of simulation results
        """
        # Initialize results tracking
        results = {
            'state_evolution': [],
            'resistance_evolution': [],
            'operation_sequence': []
        }
        
        # Precompute logic buffer for efficiency
        self.precompute_logic_buffer()
        
        # Run simulation steps
        for step in range(steps):
            # Apply input pattern for this step if provided
            if input_patterns and step < len(input_patterns):
                pattern = input_patterns[step]
                for position, value in pattern.items():
                    tier, angle_idx = position
                    if 0 <= tier < self.num_tiers and 0 <= angle_idx < self.tier_resolution:
                        self.nodes[tier][angle_idx].update_logical_state(value)
            
            # Find operation sequence based on resistance
            operation_sequence = self.find_least_resistance_pathways()
            
            # Execute operations and record results
            step_results = {}
            step_resistances = {}
            
            for op_idx in operation_sequence:
                # Calculate pathway resistance
                resistance = self.calculate_pathway_resistance(op_idx)
                step_resistances[op_idx] = resistance
                
                # Execute operation
                result = self.execute_logical_operation(op_idx)
                step_results[op_idx] = result
            
            # Record system state for this step
            state_snapshot = self._capture_system_state()
            
            # Log to temporal logger
            self._log_state_to_temporal_logger(step, state_snapshot)
            
            # Save results for this step
            results['state_evolution'].append(state_snapshot)
            results['resistance_evolution'].append(step_resistances)
            results['operation_sequence'].append(operation_sequence)
        
        return results
    
    def _capture_system_state(self):
        """Capture the current state of the system as a snapshot"""
        state = {
            'logical_states': {},
            'node_values': {},
            'digital_roots': {}
        }
        
        for tier in range(self.num_tiers):
            for angle_idx in range(self.tier_resolution):
                node = self.nodes[tier][angle_idx]
                position = (tier, angle_idx)
                
                state['logical_states'][position] = node.logical_state
                state['node_values'][position] = node.value
                state['digital_roots'][position] = node.digital_root
        
        return state
    
    def _log_state_to_temporal_logger(self, step, state_snapshot):
        """Log the current system state to the temporal logger"""
        # Extract the data to log
        logical_states = []
        node_values = []
        
        for tier in range(self.num_tiers):
            tier_logical_states = []
            tier_node_values = []
            
            for angle_idx in range(self.tier_resolution):
                position = (tier, angle_idx)
                tier_logical_states.append(int(state_snapshot['logical_states'][position]))
                tier_node_values.append(state_snapshot['node_values'][position])
            
            logical_states.append(tier_logical_states)
            node_values.append(tier_node_values)
        
        # Log to the temporal logger
        log_data = [logical_states, node_values]
        self.logger.log_system_state(step, log_data)
    
    def visualize_logical_state(self, step_index=None):
        """
        Visualize the logical state of the system at a given step.
        
        Args:
            step_index: Index of the step to visualize, or None for current state
            
        Returns:
            Matplotlib figure object
        """
        # If step_index is provided, use state from results
        if step_index is not None and hasattr(self, 'simulation_results'):
            if step_index < len(self.simulation_results['state_evolution']):
                state = self.simulation_results['state_evolution'][step_index]
            else:
                raise IndexError(f"Step index {step_index} out of range")
        else:
            # Use current state
            state = self._capture_system_state()
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': 'polar'})
        
        # Plot each tier as a circle
        for tier in range(self.num_tiers):
            # Calculate radius for this tier
            radius = 1.0 + tier * 0.5
            
            # Plot nodes around the circle
            for angle_idx in range(self.tier_resolution):
                # Calculate angle in radians
                angle = (2 * np.pi * angle_idx) / self.tier_resolution
                
                # Get node state
                position = (tier, angle_idx)
                logical_state = state['logical_states'][position]
                digital_root = state['digital_roots'][position]
                
                # Choose color based on logical state and digital root
                if logical_state:
                    if digital_root == 9:
                        color = 'green'  # True with DR9 alignment
                    elif digital_root in [3, 6]:
                        color = 'lime'   # True with Tesla number
                    else:
                        color = 'blue'   # True without special alignment
                else:
                    if digital_root == 9:
                        color = 'purple'  # False with DR9 alignment
                    elif digital_root in [3, 6]:
                        color = 'magenta' # False with Tesla number
                    else:
                        color = 'red'     # False without special alignment
                
                # Plot node
                ax.plot(angle, radius, 'o', markersize=10, color=color)
                
                # Add label with digital root
                ax.text(angle, radius, str(digital_root), 
                        ha='center', va='center', fontsize=8, color='white')
        
        # Add legend
        ax.set_title('Toroidal Logic State Visualization')
        
        # Clean up plot
        ax.grid(True, alpha=0.3)
        ax.set_rticks([])  # Remove radial ticks
        
        return fig
    
    def create_cross_section_pattern(self, results=None):
        """
        Create a temporal cross-section pattern similar to the hybrid shape matrix.
        
        Args:
            results: Simulation results to use, or None to use stored results
            
        Returns:
            Matplotlib figure object
        """
        if results is None:
            if hasattr(self, 'simulation_results'):
                results = self.simulation_results
            else:
                raise ValueError("No simulation results available")
        
        # Get number of steps
        num_steps = len(results['state_evolution'])
        
        # Create figure with grid layout
        fig, axes = plt.subplots(self.num_tiers, num_steps, 
                               figsize=(num_steps * 1.5, self.num_tiers * 1.5),
                               subplot_kw={'projection': 'polar'})
        
        # Handle case with single tier or single step
        if self.num_tiers == 1:
            axes = np.array([axes])
        if num_steps == 1:
            axes = np.array([axes]).T
        
        # Plot each step and tier
        for step in range(num_steps):
            state = results['state_evolution'][step]
            
            for tier in range(self.num_tiers):
                ax = axes[tier, step]
                
                # Clear previous content
                ax.clear()
                
                # Calculate positions for nodes
                angles = [(2 * np.pi * i) / self.tier_resolution for i in range(self.tier_resolution)]
                radius = 1.0
                
                # Plot each node
                for angle_idx, angle in enumerate(angles):
                    position = (tier, angle_idx)
                    logical_state = state['logical_states'][position]
                    digital_root = state['digital_roots'][position]
                    
                    # Choose marker based on digital root
                    if digital_root == 9:
                        marker = '*'  # Star for DR9
                        markersize = 12
                    elif digital_root in [3, 6]:
                        marker = '+'  # Plus for Tesla numbers
                        markersize = 10
                    else:
                        marker = 'o'  # Circle for other numbers
                        markersize = 8
                    
                    # Choose color based on logical state
                    color = 'blue' if logical_state else 'red'
                    
                    # Plot node
                    ax.plot(angle, radius, marker=marker, markersize=markersize, color=color)
                
                # Remove ticks and labels for cleaner appearance
                ax.set_rticks([])
                ax.set_xticks([])
                
                # Add tier and step labels for the edge plots
                if step == 0:
                    ax.set_ylabel(f"Tier {tier}", rotation=90, labelpad=20)
                if tier == 0:
                    ax.set_title(f"Step {step}")
        
        plt.tight_layout()
        fig.suptitle("Temporal Logic Cross-Section Pattern", fontsize=16, y=1.02)
        return fig
    
    def simulate_karnaugh_alignment(self, operation_type="AND"):
        """
        Simulate how a Karnaugh map for a specific operation would align
        with our toroidal structure based on DR9 patterns.
        
        Args:
            operation_type: Type of logical operation to simulate
            
        Returns:
            Visualization of the alignment
        """
        # Create Karnaugh map for the operation
        k_map = self._create_karnaugh_map(operation_type)
        
        # Map the K-map onto our toroidal structure based on DR9 alignment
        alignment = self._map_kmap_to_toroid(k_map, operation_type)
        
        # Visualize the alignment
        fig = self._visualize_kmap_alignment(k_map, alignment, operation_type)
        
        return fig
    
    def _create_karnaugh_map(self, operation_type, num_inputs=2):
        """Create a Karnaugh map for the specified operation"""
        # For simplicity, only create K-maps for 2-input operations
        if num_inputs != 2:
            num_inputs = 2
        
        # Create empty K-map
        k_map = np.zeros((2, 2), dtype=bool)
        
        # Fill K-map based on operation type
        for i in range(2):
            for j in range(2):
                a = bool(i)
                b = bool(j)
                
                if operation_type == "AND":
                    k_map[i, j] = a and b
                elif operation_type == "OR":
                    k_map[i, j] = a or b
                elif operation_type == "XOR":
                    k_map[i, j] = a != b
                elif operation_type == "NAND":
                    k_map[i, j] = not (a and b)
                elif operation_type == "NOR":
                    k_map[i, j] = not (a or b)
                elif operation_type == "XNOR":
                    k_map[i, j] = a == b
                else:
                    k_map[i, j] = False
        
        return k_map
    
    def _map_kmap_to_toroid(self, k_map, operation_type):
        """Map a Karnaugh map to positions on the toroidal structure"""
        # Create mapping of K-map cells to toroidal positions
        mapping = {}
        
        # Calculate position correspondence based on digital root patterns
        # This is a simplified implementation
        
        # For a 2x2 K-map, we want to map the 4 cells to positions on the toroid
        # We'll use the digital roots to guide this mapping
        
        # Find positions with optimal digital roots for each K-map cell
        optimal_positions = {
            (0, 0): [],  # K-map position (row, col)
            (0, 1): [],
            (1, 0): [],
            (1, 1): []
        }
        
        # Search for optimal positions based on digital root patterns
        for tier in range(self.num_tiers):
            for angle_idx in range(self.tier_resolution):
                node = self.nodes[tier][angle_idx]
                position = (tier, angle_idx)
                
                # Determine which K-map cell this position is best for
                # based on digital root
                dr = node.digital_root
                
                if dr == 9:
                    # DR9 is optimal for the (1,1) position (both inputs true)
                    optimal_positions[(1, 1)].append(position)
                elif dr == 6:
                    # DR6 good for (1,0) - second input true
                    optimal_positions[(1, 0)].append(position)
                elif dr == 3:
                    # DR3 good for (0,1) - first input true
                    optimal_positions[(0, 1)].append(position)
                elif dr == 1:
                    # DR1 good for (0,0) - both inputs false
                    optimal_positions[(0, 0)].append(position)
        
        # Assign the best positions to each K-map cell
        for kmap_pos, positions in optimal_positions.items():
            if positions:
                # Sort by tier to prefer inner tiers
                positions.sort(key=lambda pos: pos[0])
                mapping[kmap_pos] = positions[0]  # Take the best position
            else:
                # If no optimal position found, assign to a default position
                # Just use the next available position in the first tier
                used_positions = list(mapping.values())
                for angle_idx in range(self.tier_resolution):
                    position = (0, angle_idx)
                    if position not in used_positions:
                        mapping[kmap_pos] = position
                        break
        
        return mapping
    
    def _visualize_kmap_alignment(self, k_map, alignment, operation_type):
        """Visualize the alignment of a K-map with the toroidal structure"""
        # Create a figure with two subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))
        
        # Plot the Karnaugh map
        ax1.imshow(k_map, cmap='Blues', vmin=0, vmax=1)
        
        # Add K-map grid lines and labels
        ax1.grid(color='black', linestyle='-', linewidth=2)
        ax1.set_xticks([0, 1])
        ax1.set_yticks([0, 1])
        ax1.set_xticklabels(['0', '1'])
        ax1.set_yticklabels(['0', '1'])
        
        # Label the Karnaugh map axes
        ax1.set_xlabel('Input B')
        ax1.set_ylabel('Input A')
        ax1.set_title(f'Karnaugh Map for {operation_type} Operation')
        
        # Add values to K-map cells
        for i in range(2):
            for j in range(2):
                text = '1' if k_map[i, j] else '0'
                ax1.text(j, i, text, ha='center', va='center', 
                        color='black' if k_map[i, j] == 0 else 'white', fontsize=20)
        
        # Plot the toroidal alignment
        # Create polar axis for toroidal visualization
        ax2.remove()
        ax2 = fig.add_subplot(1, 2, 2, projection='polar')
        
        # Plot each tier as a circle
        for tier in range(self.num_tiers):
            # Calculate radius for this tier
            radius = 1.0 + tier * 0.5
            
            # Plot nodes around the circle
            for angle_idx in range(self.tier_resolution):
                # Calculate angle in radians
                angle = (2 * np.pi * angle_idx) / self.tier_resolution
                
                # Get node
                node = self.nodes[tier][angle_idx]
                position = (tier, angle_idx)
                
                # Determine if this position is part of the K-map alignment
                is_kmap_cell = False
                kmap_pos = None
                
                for kpos, pos in alignment.items():
                    if pos == position:
                        is_kmap_cell = True
                        kmap_pos = kpos
                        break
                
                # Choose color based on whether this is a K-map cell
                if is_kmap_cell:
                    # Color based on K-map value
                    color = 'blue' if k_map[kmap_pos] else 'red'
                    markersize = 15
                    marker = 's'  # Square for K-map cells
                else:
                    # Normal node, color based on digital root
                    if node.digital_root == 9:
                        color = 'green'
                    elif node.digital_root in [3, 6]:
                        color = 'orange'
                    else:
                        color = 'gray'
                    markersize = 10
                    marker = 'o'
                
                # Plot node
                ax2.plot(angle, radius, marker=marker, markersize=markersize, color=color)
                
                # Add label
                if is_kmap_cell:
                    # Show K-map coordinates
                    text = f"({kmap_pos[0]},{kmap_pos[1]})"
                    ax2.text(angle, radius, text, 
                            ha='center', va='center', fontsize=8, color='white')
                else:
                    # Show digital root
                    ax2.text(angle, radius, str(node.digital_root), 
                            ha='center', va='center', fontsize=8, color='black')
        
        ax2.set_title(f'Toroidal Alignment for {operation_type}')
        ax2.grid(True, alpha=0.3)
        ax2.set_rticks([])  # Remove radial ticks
        
        plt.tight_layout()
        return fig


def run_toroidal_logic_test():
    """
    Run a test of the toroidal logic framework and generate visualizations.
    
    Returns:
        Dictionary of test results
    """
    # Create a toroidal logic system
    system = ToroidalLogicSystem(num_tiers=3, tier_resolution=9, use_dr9_alignment=True)
    
    # Add some logical operations
    # AND gate
    and_op = system.add_logical_operation(
        "AND",
        input_positions=[(0, 0), (0, 3)],
        output_positions=[(1, 0)]
    )
    
    # OR gate
    or_op = system.add_logical_operation(
        "OR",
        input_positions=[(0, 1), (0, 4)],
        output_positions=[(1, 1)]
    )
    
    # NOT gate
    not_op = system.add_logical_operation(
        "NOT",
        input_positions=[(0, 2)],
        output_positions=[(1, 2)]
    )
    
    # NAND gate
    nand_op = system.add_logical_operation(
        "NAND",
        input_positions=[(0, 5), (0, 6)],
        output_positions=[(1, 5)]
    )
    
    # XOR gate
    xor_op = system.add_logical_operation(
        "XOR",
        input_positions=[(0, 7), (0, 8)],
        output_positions=[(1, 7)]
    )
    
    # Prepare input patterns for simulation
    input_patterns = []
    
    # Create 8 time steps with different input patterns
    for i in range(8):
        pattern = {}
        # Convert step number to binary to set inputs
        binary = bin(i)[2:].zfill(3)
        pattern[(0, 0)] = binary[0] == '1'  # First bit to first AND input
        pattern[(0, 3)] = binary[1] == '1'  # Second bit to second AND input
        pattern[(0, 1)] = binary[0] == '1'  # First bit to first OR input
        pattern[(0, 4)] = binary[2] == '1'  # Third bit to second OR input
        pattern[(0, 2)] = binary[1] == '1'  # Second bit to NOT input
        pattern[(0, 5)] = binary[0] == '1'  # First bit to first NAND input
        pattern[(0, 6)] = binary[2] == '1'  # Third bit to second NAND input
        pattern[(0, 7)] = binary[1] == '1'  # Second bit to first XOR input
        pattern[(0, 8)] = binary[2] == '1'  # Third bit to second XOR input
        
        input_patterns.append(pattern)
    
    # Initialize some node values to create DR9 alignment patterns
    # This would normally be done by the toroidal system
    for tier in range(system.num_tiers):
        for angle_idx in range(system.tier_resolution):
            # Set values that create interesting digital root patterns
            # Use a combination of position to create varied patterns
            value = (tier + 1) * 9 + angle_idx * 3
            system.nodes[tier][angle_idx].update_value(value)
    
    # Run simulation
    results = system.simulate_logic_flow(steps=8, input_patterns=input_patterns)
    
    # Store results
    system.simulation_results = results
    
    # Create visualizations
    visualizations = {}
    
    # Logical state visualization for step 0
    visualizations['initial_state'] = system.visualize_logical_state(step_index=0)
    
    # Logical state visualization for final step
    visualizations['final_state'] = system.visualize_logical_state(step_index=7)
    
    # Cross-section pattern
    visualizations['cross_section'] = system.create_cross_section_pattern(results)
    
    # Karnaugh map alignment for AND operation
    visualizations['and_alignment'] = system.simulate_karnaugh_alignment("AND")
    
    # Karnaugh map alignment for XOR operation
    visualizations['xor_alignment'] = system.simulate_karnaugh_alignment("XOR")
    
    return {
        'system': system,
        'results': results,
        'visualizations': visualizations
    }


if __name__ == "__main__":
    # Run the test
    test_results = run_toroidal_logic_test()
    
    # Display the visualizations
    for name, fig in test_results['visualizations'].items():
        plt.figure(fig.number)
        plt.title(f"Visualization: {name}")
        plt.savefig(f"toroidal_logic_{name}.png")
        plt.close(fig)
    
    # Print some results
    system = test_results['system']
    results = test_results['results']
    
    print("Operation sequence for first step:")
    print(results['operation_sequence'][0])
    
    print("\nResistance values for first step:")
    for op_idx, resistance in results['resistance_evolution'][0].items():
        op_type = system.logical_operations[op_idx].operation_type
        print(f"  {op_type} operation: {resistance:.4f}")
    
    print("\nSimulation complete. See generated visualizations for details.")