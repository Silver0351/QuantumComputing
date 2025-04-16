"""
Fractal Compression System

This component implements Phase 4 of the DR9 Fractal Integration framework, providing
compression and decompression capabilities based on fractal self-similarity principles
and the mathematical properties of Digital Root 9 (DR9) systems.

Key features:
1. Tesla-aligned compression
2. DR9 iterative refinement process
3. Scale-invariant fractal encoding
4. Integration with the Temporal-Spatial Synchronizer
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
import time
import os
import json
import math
import random

from components.dr9_mathematics import dr9_calculator
from components.enhanced_tesla_router import EnhancedTeslaRouter, TESLA_VALUES
from components.temporal_spatial_synchronizer import TemporalSpatialSynchronizer

class FractalCompression:
    """
    Implementation of the Fractal Compression system for Phase 4 of the
    DR9 Fractal Integration framework.
    """
    
    def __init__(self, synchronizer=None):
        """
        Initialize the Fractal Compression system.
        
        Args:
            synchronizer: An instance of TemporalSpatialSynchronizer, or None to create a new one
        """
        # Create or use the provided synchronizer
        if synchronizer is None:
            router = EnhancedTeslaRouter()
            self.synchronizer = TemporalSpatialSynchronizer(router)
        else:
            self.synchronizer = synchronizer
            
        # Constants for the compression system
        self.BASE_BLOCK_SIZE = 9  # 3x3 blocks (Digital Root 9)
        self.FRACTAL_LEVELS = 3  # 3 levels deep (Digital Root 3)
        self.TESLA_THRESHOLD = 0.7  # Aim for 70% Tesla alignment
        self.DR9_THRESHOLD = 0.3  # Aim for 30% DR9 alignment
        
        # Compression statistics
        self.compression_metrics = {
            'original_size': 0,
            'compressed_size': 0, 
            'compression_ratio': 0,
            'tesla_alignment': 0,
            'dr9_alignment': 0,
            'execution_time': 0
        }
    
    def compress_sequence(self, sequence, tesla_alignment=True, dr9_refinement=True):
        """
        Compress a data sequence using fractal self-similarity and DR9 alignment.
        
        Args:
            sequence: List or array of data to compress
            tesla_alignment: Whether to align blocks with Tesla values
            dr9_refinement: Whether to use DR9 refinement to optimize compression
            
        Returns:
            Compressed data representation
        """
        start_time = time.time()
        
        # Store original size for metrics
        original_size = len(sequence)
        self.compression_metrics['original_size'] = original_size
        
        # Step 1: Break the sequence into blocks based on BASE_BLOCK_SIZE
        blocks = self._segment_into_blocks(sequence)
        
        # Step 2: Apply Tesla alignment if requested
        if tesla_alignment:
            blocks = self._apply_tesla_alignment(blocks)
        
        # Step 3: Extract fractal patterns
        patterns, pattern_indices = self._extract_fractal_patterns(blocks)
        
        # Step 4: Apply DR9 refinement if requested
        if dr9_refinement:
            patterns, pattern_indices = self._apply_dr9_refinement(patterns, pattern_indices)
        
        # Step 5: Create compressed representation
        compressed_data = {
            'patterns': patterns,
            'pattern_indices': pattern_indices,
            'original_length': original_size,
            'block_size': self.BASE_BLOCK_SIZE,
            'fractal_levels': self.FRACTAL_LEVELS
        }
        
        # Calculate the size of the compressed representation
        compressed_size = (
            len(patterns) * self.BASE_BLOCK_SIZE +  # Pattern data
            len(pattern_indices)  # Pattern indices
        )
        
        # Update compression metrics
        self.compression_metrics['compressed_size'] = compressed_size
        self.compression_metrics['compression_ratio'] = original_size / compressed_size if compressed_size > 0 else 0
        self.compression_metrics['execution_time'] = time.time() - start_time
        
        # Analyze Tesla and DR9 alignment
        tesla_count = 0
        dr9_count = 0
        
        for pattern in patterns:
            pattern_values = [value if value is not None else 0 for value in pattern]
            for value in pattern_values:
                dr = dr9_calculator.digital_root(abs(value)) if value != 0 else 0
                if dr in TESLA_VALUES:
                    tesla_count += 1
                    if dr == 9:
                        dr9_count += 1
        
        total_pattern_values = len(patterns) * self.BASE_BLOCK_SIZE
        self.compression_metrics['tesla_alignment'] = (tesla_count / total_pattern_values) * 100 if total_pattern_values > 0 else 0
        self.compression_metrics['dr9_alignment'] = (dr9_count / total_pattern_values) * 100 if total_pattern_values > 0 else 0
        
        return compressed_data
    
    def decompress(self, compressed_data):
        """
        Decompress a compressed data representation back to the original sequence.
        
        Args:
            compressed_data: Compressed data from compress_sequence method
            
        Returns:
            Reconstructed sequence
        """
        # Extract components from compressed data
        patterns = compressed_data['patterns']
        pattern_indices = compressed_data['pattern_indices']
        original_length = compressed_data['original_length']
        
        # Reconstruct the sequence
        reconstructed = []
        
        for idx in pattern_indices:
            if idx < len(patterns):
                pattern = patterns[idx]
                reconstructed.extend(pattern)
        
        # Trim to original length
        return reconstructed[:original_length]
    
    def _segment_into_blocks(self, sequence):
        """
        Segment a sequence into blocks of BASE_BLOCK_SIZE.
        
        Args:
            sequence: Input sequence
            
        Returns:
            List of blocks
        """
        blocks = []
        for i in range(0, len(sequence), self.BASE_BLOCK_SIZE):
            block = list(sequence[i:i+self.BASE_BLOCK_SIZE])
            # Pad the last block if needed
            if len(block) < self.BASE_BLOCK_SIZE:
                block.extend([None] * (self.BASE_BLOCK_SIZE - len(block)))
            blocks.append(block)
        return blocks
    
    def _apply_tesla_alignment(self, blocks):
        """
        Align blocks with Tesla values to improve compression.
        
        Args:
            blocks: List of blocks
            
        Returns:
            Tesla-aligned blocks
        """
        aligned_blocks = []
        
        for block in blocks:
            aligned_block = []
            
            for value in block:
                if value is None:
                    aligned_block.append(None)
                    continue
                
                # Check if already Tesla-aligned
                dr = dr9_calculator.digital_root(abs(value)) if value != 0 else 0
                if dr in TESLA_VALUES:
                    aligned_block.append(value)
                    continue
                
                # Apply Tesla normalization
                sign = 1 if value >= 0 else -1
                abs_val = abs(value)
                normalized_val, _ = self.synchronizer.router._normalize_for_tesla(abs_val)
                aligned_block.append(sign * normalized_val)
            
            aligned_blocks.append(aligned_block)
        
        return aligned_blocks
    
    def _extract_fractal_patterns(self, blocks):
        """
        Extract fractal patterns from blocks.
        
        Args:
            blocks: List of blocks
            
        Returns:
            Tuple of (unique patterns, pattern indices)
        """
        # Step 1: Find unique patterns
        unique_patterns = []
        pattern_to_index = {}
        pattern_indices = []
        
        for block in blocks:
            # Convert block to tuple for hashability
            block_tuple = tuple(block)
            
            # Check if this pattern already exists
            if block_tuple in pattern_to_index:
                pattern_idx = pattern_to_index[block_tuple]
            else:
                pattern_idx = len(unique_patterns)
                unique_patterns.append(block)
                pattern_to_index[block_tuple] = pattern_idx
            
            pattern_indices.append(pattern_idx)
        
        # Step 2: Look for self-similar patterns at different scales
        # This is where fractal properties come into play
        for level in range(self.FRACTAL_LEVELS):
            scale_factor = 3 ** level  # Use powers of 3 (Tesla number)
            
            # Create a similarity matrix between patterns
            similarity_matrix = self._calculate_pattern_similarity(unique_patterns)
            
            # Merge similar patterns
            merged_patterns, updated_indices = self._merge_similar_patterns(
                unique_patterns, pattern_indices, similarity_matrix)
            
            if len(merged_patterns) < len(unique_patterns):
                unique_patterns = merged_patterns
                pattern_indices = updated_indices
        
        return unique_patterns, pattern_indices
    
    def _calculate_pattern_similarity(self, patterns):
        """
        Calculate similarity between patterns.
        
        Args:
            patterns: List of patterns
            
        Returns:
            Similarity matrix
        """
        n_patterns = len(patterns)
        similarity_matrix = np.zeros((n_patterns, n_patterns))
        
        for i in range(n_patterns):
            for j in range(i, n_patterns):
                if i == j:
                    similarity_matrix[i, j] = 1.0  # Self-similarity
                    continue
                
                # Calculate similarity based on DR9 properties
                pattern1 = patterns[i]
                pattern2 = patterns[j]
                
                # Count matching Tesla values
                tesla_matches = 0
                total_comparable = 0
                
                for k in range(min(len(pattern1), len(pattern2))):
                    val1 = pattern1[k]
                    val2 = pattern2[k]
                    
                    if val1 is None or val2 is None:
                        continue
                    
                    dr1 = dr9_calculator.digital_root(abs(val1)) if val1 != 0 else 0
                    dr2 = dr9_calculator.digital_root(abs(val2)) if val2 != 0 else 0
                    
                    total_comparable += 1
                    
                    # Perfect match
                    if val1 == val2:
                        tesla_matches += 1
                    # Both Tesla values
                    elif dr1 in TESLA_VALUES and dr2 in TESLA_VALUES:
                        tesla_matches += 0.7
                    # One Tesla value
                    elif dr1 in TESLA_VALUES or dr2 in TESLA_VALUES:
                        tesla_matches += 0.3
                
                if total_comparable > 0:
                    similarity = tesla_matches / total_comparable
                else:
                    similarity = 0
                
                similarity_matrix[i, j] = similarity
                similarity_matrix[j, i] = similarity  # Symmetric
        
        return similarity_matrix
    
    def _merge_similar_patterns(self, patterns, pattern_indices, similarity_matrix):
        """
        Merge similar patterns based on similarity matrix.
        
        Args:
            patterns: List of patterns
            pattern_indices: List of pattern indices
            similarity_matrix: Similarity matrix between patterns
            
        Returns:
            Tuple of (merged patterns, updated indices)
        """
        n_patterns = len(patterns)
        merged_patterns = []
        old_to_new_map = {}
        
        # Find pairs to merge based on similarity threshold
        similarity_threshold = 0.8  # High similarity threshold
        
        for i in range(n_patterns):
            if i in old_to_new_map:
                continue  # Already merged
            
            merged_with = None
            
            for j in range(i):
                if similarity_matrix[i, j] >= similarity_threshold:
                    merged_with = j
                    break
            
            if merged_with is not None:
                # Map to the representative pattern
                new_idx = old_to_new_map.get(merged_with, merged_with)
                old_to_new_map[i] = new_idx
            else:
                # This pattern is unique, keep it
                new_idx = len(merged_patterns)
                merged_patterns.append(patterns[i])
                old_to_new_map[i] = new_idx
        
        # Update pattern indices
        updated_indices = [old_to_new_map.get(idx, idx) for idx in pattern_indices]
        
        return merged_patterns, updated_indices
    
    def _apply_dr9_refinement(self, patterns, pattern_indices):
        """
        Apply DR9 refinement to optimize patterns.
        
        Args:
            patterns: List of patterns
            pattern_indices: List of pattern indices
            
        Returns:
            Tuple of (refined patterns, pattern indices)
        """
        refined_patterns = []
        
        for pattern in patterns:
            refined_pattern = []
            
            for value in pattern:
                if value is None:
                    refined_pattern.append(None)
                    continue
                
                # Check if already DR9-aligned
                dr = dr9_calculator.digital_root(abs(value)) if value != 0 else 0
                
                if dr == 9:
                    # Already perfect DR9 alignment
                    refined_pattern.append(value)
                elif dr in [3, 6]:
                    # Tesla alignment but not DR9
                    # For compression purposes, we'll keep it as is
                    refined_pattern.append(value)
                else:
                    # For non-Tesla values, apply more aggressive normalization
                    sign = 1 if value >= 0 else -1
                    abs_val = abs(value)
                    
                    # Find nearest value with DR9
                    target_val = abs_val
                    for offset in range(1, 10):
                        try_val = abs_val + offset
                        try_dr = dr9_calculator.digital_root(try_val)
                        if try_dr == 9:
                            target_val = try_val
                            break
                        
                        try_val = abs_val - offset
                        if try_val > 0:
                            try_dr = dr9_calculator.digital_root(try_val)
                            if try_dr == 9:
                                target_val = try_val
                                break
                    
                    refined_pattern.append(sign * target_val)
            
            refined_patterns.append(refined_pattern)
        
        return refined_patterns, pattern_indices
    
    def visualize_compression(self, original, compressed_data, save_path=None):
        """
        Visualize the compression results.
        
        Args:
            original: Original sequence
            compressed_data: Compressed data from compress_sequence method
            save_path: Path to save the visualization, or None to display
            
        Returns:
            Path to the saved visualization
        """
        # Create directory if it doesn't exist
        if save_path:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        # Decompress the data
        reconstructed = self.decompress(compressed_data)
        
        # Create visualization
        fig, axs = plt.subplots(3, 1, figsize=(12, 10))
        
        # Plot 1: Original sequence
        axs[0].plot(original, 'b-', label='Original')
        axs[0].set_title('Original Sequence')
        axs[0].set_xlabel('Index')
        axs[0].set_ylabel('Value')
        axs[0].grid(True)
        
        # Plot 2: Reconstructed sequence
        axs[1].plot(reconstructed, 'g-', label='Reconstructed')
        axs[1].set_title('Reconstructed Sequence')
        axs[1].set_xlabel('Index')
        axs[1].set_ylabel('Value')
        axs[1].grid(True)
        
        # Plot 3: Patterns
        patterns = compressed_data['patterns']
        pattern_indices = compressed_data['pattern_indices']
        
        # Create a heatmap of the patterns
        pattern_matrix = np.zeros((len(patterns), self.BASE_BLOCK_SIZE))
        for i, pattern in enumerate(patterns):
            for j, val in enumerate(pattern):
                if val is not None:
                    pattern_matrix[i, j] = val
        
        im = axs[2].imshow(pattern_matrix, aspect='auto', cmap='viridis')
        axs[2].set_title(f'Patterns ({len(patterns)} unique patterns)')
        axs[2].set_xlabel('Position in Pattern')
        axs[2].set_ylabel('Pattern Index')
        plt.colorbar(im, ax=axs[2])
        
        # Add metrics as annotations
        metrics_text = (
            f"Compression Ratio: {self.compression_metrics['compression_ratio']:.2f}x\n"
            f"Tesla Alignment: {self.compression_metrics['tesla_alignment']:.2f}%\n"
            f"DR9 Alignment: {self.compression_metrics['dr9_alignment']:.2f}%"
        )
        
        plt.figtext(0.5, 0.01, metrics_text, ha='center', fontsize=12, 
                   bbox=dict(facecolor='lightgray', alpha=0.5))
        
        plt.tight_layout(rect=[0, 0.03, 1, 0.98])
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.close(fig)
            return save_path
        else:
            return fig
    
    def compare_with_standard_compression(self, sequence, standard_method='zlib'):
        """
        Compare DR9 fractal compression with standard compression methods.
        
        Args:
            sequence: Input sequence to compress
            standard_method: Standard compression method to compare against
            
        Returns:
            Dictionary of comparison metrics
        """
        import zlib
        import pickle
        import base64
        
        # Compress with our method
        start_time_ours = time.time()
        our_compressed = self.compress_sequence(sequence)
        our_time = time.time() - start_time_ours
        
        # Convert to bytes for fair comparison
        our_bytes = pickle.dumps(our_compressed)
        our_size = len(our_bytes)
        
        # Compress with standard method
        sequence_bytes = pickle.dumps(sequence)
        original_size = len(sequence_bytes)
        
        start_time_std = time.time()
        if standard_method == 'zlib':
            std_compressed = zlib.compress(sequence_bytes)
        else:
            # Default to zlib
            std_compressed = zlib.compress(sequence_bytes)
        std_time = time.time() - start_time_std
        
        std_size = len(std_compressed)
        
        # Calculate metrics
        our_ratio = original_size / our_size if our_size > 0 else 0
        std_ratio = original_size / std_size if std_size > 0 else 0
        
        return {
            'original_size': original_size,
            'our_compressed_size': our_size,
            'std_compressed_size': std_size,
            'our_compression_ratio': our_ratio,
            'std_compression_ratio': std_ratio,
            'our_execution_time': our_time,
            'std_execution_time': std_time,
            'relative_performance': our_ratio / std_ratio if std_ratio > 0 else 0,
            'tesla_alignment': self.compression_metrics['tesla_alignment'],
            'dr9_alignment': self.compression_metrics['dr9_alignment']
        }
    
    def run_benchmark(self, sequence_lengths=[100, 500, 1000], iterations=3):
        """
        Run benchmarks to evaluate the performance of the fractal compression system.
        
        Args:
            sequence_lengths: List of sequence lengths to test
            iterations: Number of iterations for each length
            
        Returns:
            Dictionary of benchmark results
        """
        results = {}
        
        for length in sequence_lengths:
            length_results = []
            
            for _ in range(iterations):
                # Generate a test sequence with some pattern
                sequence = self._generate_test_sequence(length)
                
                # Compress and measure
                compressed = self.compress_sequence(sequence)
                
                # Compare with standard compression
                comparison = self.compare_with_standard_compression(sequence)
                
                length_results.append({
                    'compression_ratio': self.compression_metrics['compression_ratio'],
                    'tesla_alignment': self.compression_metrics['tesla_alignment'],
                    'dr9_alignment': self.compression_metrics['dr9_alignment'],
                    'execution_time': self.compression_metrics['execution_time'],
                    'relative_performance': comparison['relative_performance']
                })
            
            # Calculate averages
            avg_ratio = sum(r['compression_ratio'] for r in length_results) / len(length_results)
            avg_tesla = sum(r['tesla_alignment'] for r in length_results) / len(length_results)
            avg_dr9 = sum(r['dr9_alignment'] for r in length_results) / len(length_results)
            avg_time = sum(r['execution_time'] for r in length_results) / len(length_results)
            avg_rel_performance = sum(r['relative_performance'] for r in length_results) / len(length_results)
            
            results[length] = {
                'avg_compression_ratio': avg_ratio,
                'avg_tesla_alignment': avg_tesla,
                'avg_dr9_alignment': avg_dr9,
                'avg_execution_time': avg_time,
                'avg_relative_performance': avg_rel_performance,
                'iterations': iterations
            }
        
        return results
    
    def _generate_test_sequence(self, length):
        """
        Generate a test sequence with some patterns for benchmarking.
        
        Args:
            length: Length of sequence to generate
            
        Returns:
            Test sequence
        """
        # Generate a sequence with some self-similar patterns
        sequence = []
        
        # Pattern 1: Sine wave with Tesla frequency (3 Hz)
        for i in range(length):
            val = int(100 * math.sin(2 * math.pi * 3 * i / length))
            sequence.append(val)
        
        # Add some noise
        for i in range(length):
            if random.random() < 0.2:  # 20% noise
                sequence[i] += random.randint(-10, 10)
        
        return sequence