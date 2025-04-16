"""
Temporal-Spatial Mapper Module

This module implements the mapping between temporal sequences (240Hz with 72Hz chunks)
and spatial structures (9³) using Digital Root 9 alignment principles. It enables
bidirectional conversion between temporal indices and spatial coordinates with
mathematical coherence.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from plotly import graph_objects as go
import logging
from components.dr9_mathematics import dr9_calculator

class TemporalSpatialMapper:
    """
    Temporal-Spatial Mapper for 240Hz/72Hz to 9³ conversions
    
    This class implements bidirectional mapping between temporal sequences
    and spatial structures, maintaining mathematical coherence through
    Digital Root 9 alignment principles.
    """
    
    def __init__(self, base_frequency=240, chunk_frequency=72, spatial_dimensions=3, spatial_base=9):
        """
        Initialize the Temporal-Spatial Mapper
        
        Args:
            base_frequency: Base frequency in Hz (default 240Hz)
            chunk_frequency: Chunk frequency in Hz (default 72Hz)
            spatial_dimensions: Number of dimensions in spatial structure (default 3)
            spatial_base: Base of spatial structure (default 9)
        """
        self.base_frequency = base_frequency
        self.chunk_frequency = chunk_frequency
        self.chunk_ratio = base_frequency / chunk_frequency  # Should be 3.333...
        self.spatial_dimensions = spatial_dimensions
        self.spatial_base = spatial_base
        self.spatial_capacity = spatial_base ** spatial_dimensions
        self.logger = logging.getLogger("TemporalSpatialMapper")
        
        # Calculate chunk boundaries
        self.chunk_boundaries = []
        chunk_size = int(base_frequency / chunk_frequency)
        for i in range(int(self.chunk_ratio)):
            self.chunk_boundaries.append(i * chunk_size)
        
        # Initialize DR9 alignment map
        self._initialize_dr9_alignment()
    
    def _initialize_dr9_alignment(self):
        """Initialize DR9 alignment map between temporal and spatial domains"""
        # Create mapping between temporal indices and their DR9 alignment status
        self.temporal_dr9_map = {}
        self.spatial_dr9_map = {}
        
        # Map temporal indices
        for i in range(self.base_frequency):
            dr = dr9_calculator.digital_root(i+1)  # 1-indexed
            self.temporal_dr9_map[i] = {
                "digital_root": dr,
                "is_tesla": dr in [3, 6, 9],
                "is_dr9": dr == 9,
                "is_chunk_boundary": i in self.chunk_boundaries
            }
        
        # Map spatial coordinates
        indices = list(np.ndindex(tuple([self.spatial_base] * self.spatial_dimensions)))
        for idx in indices:
            # Calculate 1-indexed value
            value = self._coords_to_value(idx)
            dr = dr9_calculator.digital_root(value)
            self.spatial_dr9_map[idx] = {
                "value": value,
                "digital_root": dr,
                "is_tesla": dr in [3, 6, 9],
                "is_dr9": dr == 9
            }
    
    def _coords_to_value(self, coords):
        """Convert spatial coordinates to 1-indexed value"""
        value = 0
        for i, coord in enumerate(coords):
            value += coord * (self.spatial_base ** i)
        return value + 1  # 1-indexed
    
    def _value_to_coords(self, value):
        """Convert 1-indexed value to spatial coordinates"""
        value = value - 1  # Convert to 0-indexed
        coords = []
        for _ in range(self.spatial_dimensions):
            coords.append(value % self.spatial_base)
            value //= self.spatial_base
        return tuple(coords)
    
    def temporal_to_spatial(self, temporal_index):
        """
        Map temporal index to spatial coordinates
        
        Args:
            temporal_index: Index in temporal sequence (0 to base_frequency-1)
            
        Returns:
            Tuple of spatial coordinates
        """
        if temporal_index < 0 or temporal_index >= self.base_frequency:
            self.logger.warning(f"Temporal index {temporal_index} out of range")
            return None
        
        # Map directly to spatial coordinate
        value = temporal_index + 1  # Convert to 1-indexed
        return self._value_to_coords(value)
    
    def spatial_to_temporal(self, spatial_coords):
        """
        Map spatial coordinates to temporal index
        
        Args:
            spatial_coords: Tuple of spatial coordinates
            
        Returns:
            Temporal index (0 to base_frequency-1)
        """
        if not all(0 <= c < self.spatial_base for c in spatial_coords):
            self.logger.warning(f"Spatial coordinates {spatial_coords} out of bounds")
            return None
        
        # Calculate value and convert to temporal index
        value = self._coords_to_value(spatial_coords)
        temporal_index = value - 1  # Convert to 0-indexed
        
        # Ensure within temporal range
        if temporal_index >= self.base_frequency:
            self.logger.warning(f"Mapped temporal index {temporal_index} exceeds base frequency")
            return None
            
        return temporal_index
    
    def map_sequence_to_pathway(self, temporal_sequence):
        """
        Map a temporal sequence to a pathway through spatial structure
        
        Args:
            temporal_sequence: List of temporal indices
            
        Returns:
            List of spatial coordinates
        """
        return [self.temporal_to_spatial(idx) for idx in temporal_sequence 
                if self.temporal_to_spatial(idx) is not None]
    
    def map_pathway_to_sequence(self, spatial_pathway):
        """
        Map a pathway through spatial structure to a temporal sequence
        
        Args:
            spatial_pathway: List of spatial coordinates
            
        Returns:
            List of temporal indices
        """
        return [self.spatial_to_temporal(coords) for coords in spatial_pathway 
                if self.spatial_to_temporal(coords) is not None]
    
    def find_optimal_temporal_sequence(self, length, prefer_tesla=True, prefer_chunks=True):
        """
        Find an optimal temporal sequence of specified length
        
        This method identifies a temporal sequence optimized for DR9 alignment
        and chunk boundary alignment, ideal for efficient processing.
        
        Args:
            length: Desired sequence length
            prefer_tesla: Whether to prefer Tesla numbers (DR 3, 6, 9)
            prefer_chunks: Whether to prefer chunk boundaries
            
        Returns:
            List of temporal indices
        """
        if length <= 0:
            return []
            
        if length > self.base_frequency:
            self.logger.warning(f"Requested length {length} exceeds base frequency")
            length = self.base_frequency
        
        # Score each temporal index based on preferences
        scored_indices = []
        for i in range(self.base_frequency):
            score = 0
            
            # Base score for all indices
            score += 1
            
            if prefer_tesla:
                # Bonus for Tesla numbers
                dr = self.temporal_dr9_map[i]["digital_root"]
                if dr == 9:
                    score += 3  # Highest bonus for DR9
                elif dr in [3, 6]:
                    score += 2  # Medium bonus for DR3/6
            
            if prefer_chunks and i in self.chunk_boundaries:
                # Bonus for chunk boundaries
                score += 4  # Higher than Tesla bonus
            
            scored_indices.append((i, score))
        
        # Sort by score (descending)
        scored_indices.sort(key=lambda x: x[1], reverse=True)
        
        # Take top 'length' indices
        optimal_sequence = [idx for idx, _ in scored_indices[:length]]
        
        # Sort by index to maintain temporal order
        optimal_sequence.sort()
        
        return optimal_sequence
    
    def find_chunk_aligned_sequence(self, chunks=3, points_per_chunk=8):
        """
        Find a temporal sequence aligned with chunk boundaries
        
        This method creates a sequence with points distributed within
        each chunk, ideal for 72Hz-aligned processing within 240Hz base.
        
        Args:
            chunks: Number of chunks to include
            points_per_chunk: Number of points per chunk
            
        Returns:
            List of temporal indices
        """
        if chunks <= 0 or points_per_chunk <= 0:
            return []
            
        # Ensure we don't exceed capacity
        max_chunks = int(self.chunk_ratio)
        if chunks > max_chunks:
            self.logger.warning(f"Requested chunks {chunks} exceeds maximum {max_chunks}")
            chunks = max_chunks
        
        # Calculate points per chunk
        chunk_size = int(self.base_frequency / self.chunk_ratio)
        if points_per_chunk > chunk_size:
            self.logger.warning(f"Requested points {points_per_chunk} exceeds chunk size {chunk_size}")
            points_per_chunk = chunk_size
        
        # Create sequence
        sequence = []
        for i in range(chunks):
            chunk_start = i * chunk_size
            
            # Distribute points evenly within chunk
            if points_per_chunk > 1:
                step = chunk_size / points_per_chunk
                for j in range(points_per_chunk):
                    idx = int(chunk_start + j * step)
                    sequence.append(idx)
            else:
                # Just use chunk boundary
                sequence.append(chunk_start)
        
        return sequence
    
    def analyze_sequence_dr9_alignment(self, sequence):
        """
        Analyze DR9 alignment characteristics of a temporal sequence
        
        Args:
            sequence: List of temporal indices
            
        Returns:
            Dictionary of sequence metrics
        """
        if not sequence:
            return {
                "length": 0,
                "tesla_count": 0,
                "tesla_percentage": 0,
                "dr9_count": 0,
                "dr9_percentage": 0,
                "chunk_boundary_count": 0,
                "chunk_boundary_percentage": 0
            }
        
        # Calculate metrics
        drs = [self.temporal_dr9_map[idx]["digital_root"] for idx in sequence]
        tesla_count = sum(1 for idx in sequence if self.temporal_dr9_map[idx]["is_tesla"])
        tesla_percentage = (tesla_count / len(sequence)) * 100
        
        dr9_count = sum(1 for idx in sequence if self.temporal_dr9_map[idx]["is_dr9"])
        dr9_percentage = (dr9_count / len(sequence)) * 100
        
        chunk_boundary_count = sum(1 for idx in sequence if idx in self.chunk_boundaries)
        chunk_boundary_percentage = (chunk_boundary_count / len(sequence)) * 100
        
        return {
            "length": len(sequence),
            "digital_roots": drs,
            "tesla_count": tesla_count,
            "tesla_percentage": tesla_percentage,
            "dr9_count": dr9_count,
            "dr9_percentage": dr9_percentage,
            "chunk_boundary_count": chunk_boundary_count,
            "chunk_boundary_percentage": chunk_boundary_percentage
        }
    
    def calculate_temporal_coherence(self, sequence1, sequence2):
        """
        Calculate coherence between two temporal sequences
        
        This measures how well the two sequences align in terms of
        DR9 patterns and mathematical relationships.
        
        Args:
            sequence1: First temporal sequence
            sequence2: Second temporal sequence
            
        Returns:
            Coherence score (0.0 to 1.0)
        """
        if not sequence1 or not sequence2:
            return 0.0
        
        # Match by digital roots
        drs1 = [self.temporal_dr9_map[idx]["digital_root"] for idx in sequence1]
        drs2 = [self.temporal_dr9_map[idx]["digital_root"] for idx in sequence2]
        
        # Count matching pairs
        matches = 0
        total_pairs = min(len(drs1), len(drs2))
        
        for i in range(total_pairs):
            # Exact match
            if drs1[i] == drs2[i]:
                matches += 1
            # Tesla alignment (both Tesla)
            elif drs1[i] in [3, 6, 9] and drs2[i] in [3, 6, 9]:
                matches += 0.75
            # One Tesla, one non-Tesla
            elif (drs1[i] in [3, 6, 9]) != (drs2[i] in [3, 6, 9]):
                matches += 0.25
            # Digital root distance
            else:
                # Calculate circular distance
                dist = min((drs1[i] - drs2[i]) % 9, (drs2[i] - drs1[i]) % 9)
                # Convert to similarity (0 to 0.5)
                similarity = 0.5 * (1 - dist / 4.5)
                matches += similarity
        
        # Calculate coherence score
        coherence = matches / total_pairs if total_pairs > 0 else 0.0
        
        return coherence
    
    def visualize_temporal_sequence(self, sequence, figsize=(12, 6)):
        """
        Visualize a temporal sequence with DR9 alignment
        
        Args:
            sequence: List of temporal indices
            figsize: Figure size tuple
            
        Returns:
            Matplotlib figure
        """
        # Create figure
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize)
        
        # Generate full time axis
        time_axis = np.arange(self.base_frequency)
        
        # Create indicator array for sequence points
        sequence_indicators = np.zeros(self.base_frequency)
        sequence_indicators[sequence] = 1
        
        # Create digital root array
        dr_values = np.array([self.temporal_dr9_map[i]["digital_root"] for i in range(self.base_frequency)])
        
        # Plot digital roots
        ax1.plot(time_axis, dr_values, color='blue', alpha=0.7, label='Digital Root')
        
        # Highlight Tesla numbers
        tesla_mask = np.isin(dr_values, [3, 6, 9])
        ax1.scatter(time_axis[tesla_mask], dr_values[tesla_mask], color='orange', s=30, label='Tesla Number')
        
        # Highlight DR9
        dr9_mask = (dr_values == 9)
        ax1.scatter(time_axis[dr9_mask], dr_values[dr9_mask], color='red', s=50, label='DR9')
        
        # Mark chunk boundaries
        for boundary in self.chunk_boundaries:
            ax1.axvline(x=boundary, color='green', linestyle='--', alpha=0.7)
        
        # Highlight sequence points
        sequence_drs = [dr_values[idx] for idx in sequence]
        ax1.scatter(sequence, sequence_drs, color='magenta', s=100, alpha=0.7, label='Sequence Point')
        
        ax1.set_title('Digital Root Pattern of Temporal Sequence')
        ax1.set_xlabel('Temporal Index')
        ax1.set_ylabel('Digital Root')
        ax1.set_yticks(range(1, 10))
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot sequence indicator
        ax2.stem(time_axis, sequence_indicators, linefmt='C0-', markerfmt='C0o', basefmt='k-', label='Sequence Point')
        
        # Mark chunk boundaries
        for boundary in self.chunk_boundaries:
            ax2.axvline(x=boundary, color='green', linestyle='--', alpha=0.7, label='Chunk Boundary' if boundary == self.chunk_boundaries[0] else '')
        
        ax2.set_title('Temporal Sequence Visualization')
        ax2.set_xlabel('Temporal Index')
        ax2.set_ylabel('Presence')
        ax2.set_yticks([0, 1])
        ax2.set_yticklabels(['Absent', 'Present'])
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def visualize_temporal_spatial_mapping(self, sequence, figsize=(12, 10)):
        """
        Visualize mapping between temporal sequence and spatial pathway
        
        Args:
            sequence: List of temporal indices
            figsize: Figure size tuple
            
        Returns:
            Plotly figure (for 3D) or Matplotlib figure (for 2D)
        """
        # Convert temporal sequence to spatial pathway
        pathway = self.map_sequence_to_pathway(sequence)
        
        # For 3D case
        if self.spatial_dimensions == 3:
            # Create figure
            fig = go.Figure()
            
            # Extract coordinates
            xs = [coords[0] for coords in pathway]
            ys = [coords[1] for coords in pathway]
            zs = [coords[2] for coords in pathway]
            
            # Create hover texts
            hover_texts = []
            for i, (idx, coords) in enumerate(zip(sequence, pathway)):
                dr = self.temporal_dr9_map[idx]["digital_root"]
                is_tesla = "Yes" if dr in [3, 6, 9] else "No"
                is_chunk = "Yes" if idx in self.chunk_boundaries else "No"
                
                hover_texts.append(
                    f"Point {i+1}/{len(sequence)}<br>" +
                    f"Temporal Index: {idx}<br>" +
                    f"Spatial Coords: {coords}<br>" +
                    f"Digital Root: {dr}<br>" +
                    f"Tesla Number: {is_tesla}<br>" +
                    f"Chunk Boundary: {is_chunk}"
                )
            
            # Add points
            fig.add_trace(go.Scatter3d(
                x=xs,
                y=ys,
                z=zs,
                mode='markers',
                marker=dict(
                    size=8,
                    color=sequence,  # Color by temporal index
                    colorscale='Viridis',
                    colorbar=dict(title="Temporal Index"),
                    opacity=0.8
                ),
                hovertext=hover_texts,
                name="Mapping Points"
            ))
            
            # Add lines to show sequence order
            fig.add_trace(go.Scatter3d(
                x=xs,
                y=ys,
                z=zs,
                mode='lines',
                line=dict(
                    color='rgba(0, 0, 255, 0.7)',
                    width=5
                ),
                name="Temporal Sequence"
            ))
            
            # Update layout
            fig.update_layout(
                title="Temporal-Spatial Mapping Visualization",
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
        else:
            # For non-3D case (simplified 2D plot)
            fig, ax = plt.subplots(figsize=figsize)
            
            # Create spatial index from coordinates
            spatial_indices = [self._coords_to_value(coords) - 1 for coords in pathway]  # Convert to 0-indexed
            
            # Plot temporal to spatial mapping
            ax.plot(sequence, spatial_indices, 'o-', color='blue', alpha=0.7)
            
            # Highlight Tesla numbers
            tesla_temporal = [idx for idx in sequence if self.temporal_dr9_map[idx]["is_tesla"]]
            tesla_spatial = [self._coords_to_value(self.temporal_to_spatial(idx)) - 1 for idx in tesla_temporal]
            ax.scatter(tesla_temporal, tesla_spatial, color='orange', s=100, alpha=0.7, label='Tesla Number')
            
            # Highlight DR9
            dr9_temporal = [idx for idx in sequence if self.temporal_dr9_map[idx]["digital_root"] == 9]
            dr9_spatial = [self._coords_to_value(self.temporal_to_spatial(idx)) - 1 for idx in dr9_temporal]
            ax.scatter(dr9_temporal, dr9_spatial, color='red', s=150, alpha=0.7, label='DR9')
            
            # Highlight chunk boundaries
            chunk_indices = [idx for idx in sequence if idx in self.chunk_boundaries]
            chunk_spatial = [self._coords_to_value(self.temporal_to_spatial(idx)) - 1 for idx in chunk_indices]
            ax.scatter(chunk_indices, chunk_spatial, color='green', s=200, alpha=0.7, marker='*', label='Chunk Boundary')
            
            ax.set_title('Temporal to Spatial Mapping')
            ax.set_xlabel('Temporal Index')
            ax.set_ylabel('Spatial Index')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            return fig


# Test functionality if run directly
if __name__ == "__main__":
    print("Testing Temporal-Spatial Mapper")
    
    # Create mapper
    mapper = TemporalSpatialMapper()
    
    # Test basic mapping
    temporal_index = 72  # One of our special indices
    spatial_coords = mapper.temporal_to_spatial(temporal_index)
    
    print(f"Temporal index {temporal_index} maps to spatial coordinates {spatial_coords}")
    print(f"Mapping back: {mapper.spatial_to_temporal(spatial_coords)}")
    
    # Test sequence mapping
    sequence = mapper.find_chunk_aligned_sequence(chunks=3, points_per_chunk=4)
    pathway = mapper.map_sequence_to_pathway(sequence)
    
    print(f"Chunk-aligned sequence: {sequence}")
    print(f"Maps to pathway: {pathway[:3]}... (total {len(pathway)} points)")
    
    # Analyze sequence
    metrics = mapper.analyze_sequence_dr9_alignment(sequence)
    print(f"Tesla percentage: {metrics['tesla_percentage']:.2f}%")
    print(f"DR9 percentage: {metrics['dr9_percentage']:.2f}%")
    print(f"Chunk boundary percentage: {metrics['chunk_boundary_percentage']:.2f}%")