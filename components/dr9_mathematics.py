"""
DR9 Mathematics Core Module

This module implements the core mathematical foundation for the DR9 fractal integration system,
providing essential functions for digital root calculations, Tesla pathway identification,
and temporal-spatial mapping.

The mathematics of Digital Root 9 (DR9) alignment creates a foundation for efficient
computational pathways across multiple domains (spatial, temporal, logical, and compression).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from plotly import graph_objects as go
import logging

class DR9Mathematics:
    """
    Core Digital Root 9 mathematics implementation
    
    This class provides the fundamental mathematical operations for the DR9 fractal
    integration system, enabling operations across spatial, temporal, logical, and
    compression domains with mathematical coherence.
    """
    
    def __init__(self, use_cache=True):
        """
        Initialize the DR9 Mathematics module
        
        Args:
            use_cache: Whether to cache digital root calculations for performance
        """
        self.use_cache = use_cache
        self._dr_cache = {}  # Cache for digital root calculations
        self.logger = logging.getLogger("DR9Mathematics")
    
    def digital_root(self, n):
        """
        Calculate the digital root of a number
        
        The digital root is the single-digit sum obtained by repeatedly
        adding all digits until a single digit remains.
        
        Args:
            n: Number to calculate digital root for
            
        Returns:
            Digital root (1-9)
        """
        # Fast method for calculating digital root
        if n == 0:
            return 0
            
        # Check cache if enabled
        if self.use_cache and n in self._dr_cache:
            return self._dr_cache[n]
            
        # Digital root is 1 + ((n-1) mod 9)
        # This is faster than the recursive digit sum method
        dr = 1 + ((n - 1) % 9)
        
        # Cache result if caching is enabled
        if self.use_cache:
            self._dr_cache[n] = dr
            
        return dr
    
    def is_tesla_number(self, n):
        """
        Check if a number has a Tesla digital root (3, 6, or 9)
        
        Args:
            n: Number to check
            
        Returns:
            True if digital root is 3, 6, or 9; otherwise False
        """
        dr = self.digital_root(n)
        return dr in [3, 6, 9]
    
    def get_tesla_alignment(self, n):
        """
        Get the Tesla alignment category for a number
        
        Args:
            n: Number to categorize
            
        Returns:
            Category string: "Pure Tesla", "Near Tesla", or "Far from Tesla"
        """
        dr = self.digital_root(n)
        
        if dr in [3, 6, 9]:
            # Tesla number
            if dr == 9:
                return "Pure Tesla"
            else:
                return "Tesla"
        elif dr in [1, 2, 4, 5, 7, 8]:
            # Check if it's near a Tesla number
            distances = [
                min((dr - 3) % 9, (3 - dr) % 9),
                min((dr - 6) % 9, (6 - dr) % 9),
                min((dr - 9) % 9, (9 - dr) % 9)
            ]
            min_distance = min(distances)
            
            if min_distance == 1:
                return "Near Tesla"
            else:
                return "Far from Tesla"
        else:
            return "Unknown"  # This should never happen
    
    def get_nearest_tesla_number(self, n):
        """
        Get the nearest Tesla number by digital root
        
        Args:
            n: Number to find nearest Tesla number for
            
        Returns:
            Tesla digital root (3, 6, or 9) that is nearest
        """
        dr = self.digital_root(n)
        tesla_drs = [3, 6, 9]
        
        # Calculate circular distance to each Tesla number
        distances = []
        for t in tesla_drs:
            # Calculate distance in both directions (considering circular nature)
            dist_clockwise = (t - dr) % 9 
            dist_counter = (dr - t) % 9
            dist = min(dist_clockwise, dist_counter)
            if dist == 0:  # Already a Tesla number
                return t
            distances.append((t, dist))
        
        # Sort by distance
        distances.sort(key=lambda x: x[1])
        
        # Return the nearest Tesla number
        return distances[0][0]
    
    def get_tesla_offset(self, n):
        """
        Get offset needed to reach the nearest Tesla number
        
        Args:
            n: Original number
            
        Returns:
            (offset, target_tesla) tuple where:
                offset: Value to add to n to reach nearest Tesla number
                target_tesla: The target Tesla digital root (3, 6, or 9)
        """
        dr = self.digital_root(n)
        nearest_tesla = self.get_nearest_tesla_number(dr)
        
        # If already a Tesla number, no offset needed
        if dr == nearest_tesla:
            return 0, dr
        
        # Calculate the smallest offset to reach the nearest Tesla number
        for offset in range(1, 10):
            if self.digital_root(n + offset) == nearest_tesla:
                return offset, nearest_tesla
        
        # Should never reach here if implementation is correct
        self.logger.warning(f"Could not find Tesla offset for {n}")
        return 0, dr
    
    def normalize_for_tesla(self, n, target_tesla=None):
        """
        Normalize a number to have a Tesla digital root
        
        Args:
            n: Number to normalize
            target_tesla: Target Tesla digital root (3, 6, or 9), or None for nearest
            
        Returns:
            (normalized_value, offset) tuple
        """
        dr = self.digital_root(n)
        
        # If already a Tesla number and no specific target, no change needed
        if dr in [3, 6, 9] and (target_tesla is None or dr == target_tesla):
            return n, 0
        
        # If target is specified, use it; otherwise find nearest
        if target_tesla is not None:
            if target_tesla not in [3, 6, 9]:
                self.logger.warning(f"Invalid target Tesla: {target_tesla}. Using nearest.")
                target_tesla = self.get_nearest_tesla_number(n)
        else:
            target_tesla = self.get_nearest_tesla_number(n)
        
        # Find smallest offset to reach target
        for offset in range(1, 10):
            if self.digital_root(n + offset) == target_tesla:
                return n + offset, offset
        
        # Should never reach here if implementation is correct
        self.logger.warning(f"Could not normalize {n} to Tesla {target_tesla}")
        return n, 0
    
    def normalize_sequence_for_tesla(self, sequence, target_tesla=None):
        """
        Normalize a sequence of numbers to have Tesla digital roots
        
        Args:
            sequence: List of numbers to normalize
            target_tesla: Target Tesla digital root (3, 6, 9), or None for nearest
            
        Returns:
            (normalized_sequence, offsets) tuple
        """
        normalized = []
        offsets = []
        
        for n in sequence:
            norm_n, offset = self.normalize_for_tesla(n, target_tesla)
            normalized.append(norm_n)
            offsets.append(offset)
            
        return normalized, offsets
    
    def generate_digital_root_table(self):
        """
        Generate a digital root multiplication table
        
        Returns:
            9x9 numpy array of digital roots
        """
        table = np.zeros((9, 9), dtype=int)
        
        for i in range(1, 10):
            for j in range(1, 10):
                table[i-1, j-1] = self.digital_root(i * j)
                
        return table
    
    def calculate_tesla_distribution(self, start=1, end=1000):
        """
        Calculate distribution of Tesla numbers in a range
        
        Args:
            start: Start of range (inclusive)
            end: End of range (inclusive)
            
        Returns:
            Dictionary with counts and percentages
        """
        counts = {i: 0 for i in range(1, 10)}
        
        for n in range(start, end+1):
            dr = self.digital_root(n)
            counts[dr] += 1
            
        total = sum(counts.values())
        percentages = {dr: (count / total) * 100 for dr, count in counts.items()}
        
        tesla_count = counts[3] + counts[6] + counts[9]
        tesla_percentage = (tesla_count / total) * 100
        
        return {
            "counts": counts,
            "percentages": percentages,
            "tesla_count": tesla_count,
            "tesla_percentage": tesla_percentage
        }
    
    def calculate_resistance(self, values, operation_type=None):
        """
        Calculate computational resistance based on digital root alignment
        
        Lower resistance indicates more efficient processing through the
        DR9-aligned pathways.
        
        Args:
            values: List of values to calculate resistance for
            operation_type: Optional operation type ('AND', 'OR', etc.)
            
        Returns:
            Resistance value (0.0 to 1.0, lower is better)
        """
        # Base resistance varies by operation type
        base_resistance = 1.0
        if operation_type:
            if operation_type in ['AND', 'MULTIPLY']:
                base_resistance = 0.9
            elif operation_type in ['OR', 'ADD']:
                base_resistance = 0.8
            elif operation_type in ['XOR', 'SUBTRACT']:
                base_resistance = 0.95
        
        # Calculate digital roots
        drs = [self.digital_root(v) for v in values]
        
        # Count Tesla numbers
        tesla_count = sum(1 for dr in drs if dr in [3, 6, 9])
        tesla_ratio = tesla_count / len(drs) if drs else 0
        
        # Count pure DR9
        dr9_count = sum(1 for dr in drs if dr == 9)
        dr9_ratio = dr9_count / len(drs) if drs else 0
        
        # Calculate resistance reduction based on Tesla alignment
        reduction = 0.0
        
        if all(dr == 9 for dr in drs):
            # Pure DR9 alignment - maximum efficiency
            reduction = 0.9
        elif all(dr in [3, 6, 9] for dr in drs):
            # Pure Tesla alignment - high efficiency
            reduction = 0.75
        else:
            # Partial alignment - moderate efficiency
            reduction = 0.3 * tesla_ratio + 0.6 * dr9_ratio
        
        # Apply reduction to base resistance
        resistance = base_resistance * (1.0 - reduction)
        
        return resistance
    
    def map_temporal_to_spatial(self, temporal_index, base_frequency=240, spatial_dimensions=3, spatial_base=9):
        """
        Map temporal index to spatial coordinate in 9³ structure
        
        This function creates a coherent mapping between the temporal domain
        (240Hz with 72Hz chunks) and the spatial domain (9³ structure).
        
        Args:
            temporal_index: Index in temporal sequence
            base_frequency: Base frequency (default 240Hz)
            spatial_dimensions: Number of dimensions in spatial structure (default 3)
            spatial_base: Base of spatial structure (default 9)
            
        Returns:
            Tuple of spatial coordinates (x, y, z)
        """
        # For 3D case (9³)
        if spatial_dimensions == 3 and spatial_base == 9:
            # Map temporal index to spatial position
            x = temporal_index % 9
            y = (temporal_index // 9) % 9
            z = (temporal_index // 81) % 9
            
            return (x, y, z)
        else:
            # General case
            coords = []
            temp = temporal_index
            for _ in range(spatial_dimensions):
                coords.append(temp % spatial_base)
                temp //= spatial_base
                
            return tuple(coords)
    
    def map_spatial_to_temporal(self, spatial_coords, base_frequency=240, spatial_base=9):
        """
        Map spatial coordinate to temporal index
        
        This function creates a coherent mapping between the spatial domain
        (9³ structure) and the temporal domain (240Hz with 72Hz chunks).
        
        Args:
            spatial_coords: Tuple of spatial coordinates (x, y, z)
            base_frequency: Base frequency (default 240Hz)
            spatial_base: Base of spatial structure (default 9)
            
        Returns:
            Temporal index
        """
        # Calculate temporal index from spatial coordinates
        temporal_index = 0
        for i, coord in enumerate(spatial_coords):
            temporal_index += coord * (spatial_base ** i)
            
        return temporal_index
    
    def visualize_dr_table(self, figsize=(10, 8)):
        """
        Visualize the digital root multiplication table
        
        Args:
            figsize: Figure size tuple
            
        Returns:
            Matplotlib figure
        """
        dr_table = self.generate_digital_root_table()
        
        fig, ax = plt.subplots(figsize=figsize)
        im = ax.imshow(dr_table, cmap='viridis')
        
        # Set ticks and labels
        ax.set_xticks(np.arange(9))
        ax.set_yticks(np.arange(9))
        ax.set_xticklabels(np.arange(1, 10))
        ax.set_yticklabels(np.arange(1, 10))
        
        # Add colorbar
        cbar = ax.figure.colorbar(im, ax=ax)
        cbar.ax.set_ylabel("Digital Root", rotation=-90, va="bottom")
        
        # Annotate cells with digital root values
        for i in range(9):
            for j in range(9):
                text = ax.text(j, i, dr_table[i, j],
                              ha="center", va="center", color="w")
        
        ax.set_title("Digital Root Multiplication Table")
        ax.set_xlabel("Multiplier")
        ax.set_ylabel("Multiplicand")
        
        # Highlight Tesla numbers
        for i in range(9):
            for j in range(9):
                if dr_table[i, j] in [3, 6, 9]:
                    rect = plt.Rectangle((j-0.5, i-0.5), 1, 1, fill=False, 
                                         edgecolor='white', linewidth=1.5)
                    ax.add_patch(rect)
                if dr_table[i, j] == 9:
                    rect = plt.Rectangle((j-0.5, i-0.5), 1, 1, fill=False, 
                                         edgecolor='yellow', linewidth=2)
                    ax.add_patch(rect)
        
        plt.tight_layout()
        return fig
    
    def visualize_dr_distribution(self, start=1, end=100, figsize=(12, 6)):
        """
        Visualize the distribution of digital roots in a range
        
        Args:
            start: Start of range (inclusive)
            end: End of range (inclusive)
            figsize: Figure size tuple
            
        Returns:
            Matplotlib figure
        """
        distribution = self.calculate_tesla_distribution(start, end)
        counts = distribution["counts"]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        
        # Plot counts
        digital_roots = list(counts.keys())
        count_values = list(counts.values())
        
        bars = ax1.bar(digital_roots, count_values, color='blue', alpha=0.7)
        
        # Highlight Tesla numbers
        for dr in [3, 6, 9]:
            idx = digital_roots.index(dr)
            bars[idx].set_color('red')
            bars[idx].set_alpha(0.8)
        
        ax1.set_title(f"Digital Root Distribution ({start}-{end})")
        ax1.set_xlabel("Digital Root")
        ax1.set_ylabel("Count")
        ax1.set_xticks(digital_roots)
        
        # Plot percentage as pie chart
        tesla_percentage = distribution["tesla_percentage"]
        non_tesla_percentage = 100 - tesla_percentage
        
        ax2.pie([tesla_percentage, non_tesla_percentage], 
               labels=["Tesla Numbers", "Non-Tesla Numbers"],
               colors=['red', 'blue'], autopct='%1.1f%%',
               startangle=90, explode=(0.1, 0))
        
        ax2.set_title("Tesla vs. Non-Tesla Numbers")
        
        plt.tight_layout()
        return fig
    
    def visualize_tesla_pathways_3d(self, figsize=(12, 10)):
        """
        Visualize Tesla pathways in 3D space (9³ structure)
        
        Args:
            figsize: Figure size tuple
            
        Returns:
            Plotly figure
        """
        # Create figure
        fig = go.Figure()
        
        # Add all points
        for x in range(9):
            for y in range(9):
                for z in range(9):
                    # Calculate value and digital root
                    value = x + y*9 + z*81 + 1  # 1-indexed
                    dr = self.digital_root(value)
                    
                    # Determine color and size based on digital root
                    if dr == 9:
                        color = 'red'
                        size = 8
                        opacity = 0.9
                    elif dr in [3, 6]:
                        color = 'orange'
                        size = 6
                        opacity = 0.7
                    else:
                        color = 'blue'
                        size = 4
                        opacity = 0.3
                    
                    # Add point
                    fig.add_trace(go.Scatter3d(
                        x=[x],
                        y=[y],
                        z=[z],
                        mode='markers',
                        marker=dict(
                            size=size,
                            color=color,
                            opacity=opacity
                        ),
                        hovertext=f"Value: {value}, DR: {dr}",
                        showlegend=False
                    ))
        
        # Update layout
        fig.update_layout(
            title="Tesla Pathways in 9³ Structure",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='cube'
            ),
            width=figsize[0]*70,
            height=figsize[1]*70,
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        return fig


# Create a global instance for easy access
dr9_calculator = DR9Mathematics()

# Test functionality if run directly
if __name__ == "__main__":
    # Test basic functionality
    print("Testing DR9 Mathematics Module")
    
    # Test digital root calculation
    test_numbers = [9, 27, 81, 729, 6561, 12345]
    for n in test_numbers:
        dr = dr9_calculator.digital_root(n)
        print(f"Digital Root of {n} = {dr}")
    
    # Test Tesla number check
    for n in range(1, 10):
        is_tesla = dr9_calculator.is_tesla_number(n)
        print(f"{n} is {'a Tesla number' if is_tesla else 'not a Tesla number'}")
    
    # Test normalization
    for n in range(1, 10):
        norm, offset = dr9_calculator.normalize_for_tesla(n, target_tesla=9)
        print(f"Normalizing {n} to DR9: {norm} (offset: {offset})")
    
    # Generate and display digital root table
    dr_table = dr9_calculator.generate_digital_root_table()
    print("\nDigital Root Multiplication Table:")
    print(pd.DataFrame(dr_table, index=range(1, 10), columns=range(1, 10)))