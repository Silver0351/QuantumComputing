"""
E9 Lie Group Extension

This module provides tools for extending mathematical operations into higher-dimensional
spaces following E9 Lie Group patterns, with special emphasis on Tesla node (3,6,9)
relationships and dimensional gateway effects.
"""

import numpy as np
from utils.digital_root import digital_root, is_tesla_node

class E9Mapper:
    """
    Mapper for E9 Lie Group transformations.
    
    This class implements transformations that extend operations into a higher-dimensional
    space based on E9 Lie Group mathematics, with special emphasis on Tesla node (3,6,9)
    relationships.
    """
    
    def __init__(self, dimension_ceiling=248, gateway_pattern="12321/1/10"):
        """
        Initialize the E9 mapper.
        
        Args:
            dimension_ceiling: Maximum dimension for E9 extension (default: 248 = E8 dimensions)
            gateway_pattern: Palindromic pattern for dimensional gateways
        """
        self.dimension_ceiling = dimension_ceiling
        self.gateway_pattern = gateway_pattern
        self.tesla_nodes = [3, 6, 9]
        
        # Decompose gateway pattern
        parts = gateway_pattern.split("/")
        self.entry_pattern = parts[0] if len(parts) > 0 else "12321"
        self.singularity = int(parts[1]) if len(parts) > 1 else 1
        self.termination = int(parts[2]) if len(parts) > 2 else 10
        
        # Initialize Tesla alignment tracking
        self.tesla_alignment = 0.0
        self.operations_count = 0
    
    def transform(self, matrix):
        """
        Transform a matrix using E9 Lie Group extension.
        
        This transformation extends the matrix operation into a higher-dimensional
        space following E9 patterns, with special emphasis on Tesla node relationships.
        
        Args:
            matrix: Input matrix to transform
            
        Returns:
            Transformed matrix
        """
        # Increment operations count
        self.operations_count += 1
        
        # Get matrix shape
        if not isinstance(matrix, np.ndarray):
            matrix = np.array(matrix)
        
        rows, cols = matrix.shape
        
        # Phase 1: Entry through gateway pattern
        matrix = self._apply_gateway_entry(matrix)
        
        # Phase 2: E9 dimensional extension
        matrix = self._apply_e9_extension(matrix)
        
        # Phase 3: Tesla node resonance
        matrix = self._apply_tesla_resonance(matrix)
        
        # Phase 4: Exit through gateway pattern
        matrix = self._apply_gateway_exit(matrix)
        
        # Ensure output has same shape as input
        if matrix.shape != (rows, cols):
            # Resize back to original dimensions while preserving key properties
            matrix = self._resize_preserving_properties(matrix, (rows, cols))
        
        return matrix
    
    def _apply_gateway_entry(self, matrix):
        """
        Apply the entry gateway pattern to the matrix.
        
        The gateway pattern creates a "dimensional gateway" effect that enables
        the matrix to access higher-dimensional mathematical spaces.
        
        Args:
            matrix: Input matrix
            
        Returns:
            Matrix with gateway pattern applied
        """
        # Convert entry pattern to operation sequence
        operations = []
        for char in self.entry_pattern:
            digit = int(char)
            if digit == 1:
                operations.append('identity')
            elif digit == 2:
                operations.append('transpose')
            elif digit == 3:
                operations.append('tesla_fold')
            else:
                operations.append('rotation')
        
        # Apply operations in sequence
        result = matrix.copy()
        for op in operations:
            if op == 'identity':
                # Identity operation - no change
                pass
            elif op == 'transpose':
                # Transpose operation
                result = result.T
            elif op == 'tesla_fold':
                # Tesla fold operation - emphasize Tesla nodes
                dr_matrix = np.zeros_like(result)
                for i in range(result.shape[0]):
                    for j in range(result.shape[1]):
                        try:
                            dr = digital_root(int(result[i, j]))
                            dr_matrix[i, j] = dr
                        except:
                            dr_matrix[i, j] = 0
                
                # Emphasize Tesla nodes
                weight_matrix = np.ones_like(result)
                tesla_mask = np.isin(dr_matrix, self.tesla_nodes)
                weight_matrix[tesla_mask] = 3.0  # Triple weight for Tesla nodes
                
                # Apply weighted transformation
                result = result * weight_matrix
                
                # Track Tesla alignment
                self.tesla_alignment += np.sum(tesla_mask) / (result.shape[0] * result.shape[1])
            elif op == 'rotation':
                # Rotation operation - 90 degree rotation
                result = np.rot90(result)
        
        return result
    
    def _apply_e9_extension(self, matrix):
        """
        Apply E9 Lie Group extension to the matrix.
        
        This extends the matrix into higher-dimensional space following E9 patterns.
        
        Args:
            matrix: Input matrix
            
        Returns:
            Extended matrix
        """
        # Get original dimensions
        rows, cols = matrix.shape
        
        # Calculate extension dimensions
        # We want to extend to the nearest multiple of 9 that doesn't exceed dimension_ceiling
        target_dim = min(self.dimension_ceiling, 9 * ((max(rows, cols) + 8) // 9))
        
        # Create extended matrix
        extended = np.zeros((target_dim, target_dim))
        extended[:rows, :cols] = matrix
        
        # Fill extended space with E9 pattern
        # This follows the Lie Group root system structure
        for i in range(rows, target_dim):
            for j in range(cols, target_dim):
                # Determine fill pattern based on position
                row_dr = digital_root(i + 1)
                col_dr = digital_root(j + 1)
                
                if row_dr in self.tesla_nodes or col_dr in self.tesla_nodes:
                    # Tesla positions get special values
                    if i < rows and j < cols:
                        # Original section - already filled
                        pass
                    elif i < rows:
                        # Row extension - use column's digital root
                        extended[i, j] = col_dr
                    elif j < cols:
                        # Column extension - use row's digital root
                        extended[i, j] = row_dr
                    else:
                        # Full extension - use Tesla-aligned value
                        extended[i, j] = (row_dr * col_dr) % 9
                        if extended[i, j] == 0:
                            extended[i, j] = 9
                else:
                    # Non-Tesla positions
                    # Fill with harmonic values derived from nearest elements
                    if i < rows and j < cols:
                        # Original section - already filled
                        pass
                    elif i < rows:
                        # Row extension
                        extended[i, j] = extended[i, cols-1] * (j - cols + 1) / (target_dim - cols + 1)
                    elif j < cols:
                        # Column extension
                        extended[i, j] = extended[rows-1, j] * (i - rows + 1) / (target_dim - rows + 1)
                    else:
                        # Full extension - use average of nearest elements with digital root weighting
                        avg_val = (extended[i, cols-1] + extended[rows-1, j]) / 2
                        dr_weight = (row_dr + col_dr) / 18  # Normalize to 0-1 range
                        extended[i, j] = avg_val * (1 + dr_weight)
        
        return extended
    
    def _apply_tesla_resonance(self, matrix):
        """
        Apply Tesla node resonance to the matrix.
        
        This emphasizes Tesla node patterns and creates resonance effects.
        
        Args:
            matrix: Input matrix
            
        Returns:
            Matrix with Tesla resonance applied
        """
        # Get matrix dimensions
        rows, cols = matrix.shape
        
        # Create digital root matrix
        dr_matrix = np.zeros_like(matrix)
        for i in range(rows):
            for j in range(cols):
                try:
                    dr_matrix[i, j] = digital_root(int(matrix[i, j]))
                except:
                    dr_matrix[i, j] = 0
        
        # Create resonance matrix
        resonance = matrix.copy()
        
        # Apply Tesla resonance effects
        for i in range(rows):
            for j in range(cols):
                dr = dr_matrix[i, j]
                
                if dr in self.tesla_nodes:
                    # Tesla positions act as resonance points
                    # Find all connecting Tesla nodes
                    tesla_connections = []
                    
                    # Check row and column for other Tesla nodes
                    for k in range(rows):
                        if k != i and dr_matrix[k, j] in self.tesla_nodes:
                            tesla_connections.append((k, j))
                    
                    for k in range(cols):
                        if k != j and dr_matrix[i, k] in self.tesla_nodes:
                            tesla_connections.append((i, k))
                    
                    # Enhance connections between Tesla nodes
                    if tesla_connections:
                        # Calculate average value of connected Tesla nodes
                        avg_val = sum(matrix[x, y] for x, y in tesla_connections) / len(tesla_connections)
                        
                        # Create harmonic resonance between nodes
                        resonance[i, j] = (matrix[i, j] + avg_val) / 2
                        
                        # Track Tesla alignment
                        self.tesla_alignment += len(tesla_connections) / (rows * cols)
        
        return resonance
    
    def _apply_gateway_exit(self, matrix):
        """
        Apply the exit gateway pattern to return from higher-dimensional space.
        
        This completes the transformation by exiting through the dimensional gateway.
        
        Args:
            matrix: Input matrix
            
        Returns:
            Matrix with gateway exit applied
        """
        # Reverse the entry pattern for exit
        exit_pattern = self.entry_pattern[::-1]
        
        # Convert exit pattern to operation sequence
        operations = []
        for char in exit_pattern:
            digit = int(char)
            if digit == 1:
                operations.append('identity')
            elif digit == 2:
                operations.append('transpose')
            elif digit == 3:
                operations.append('tesla_fold')
            else:
                operations.append('rotation')
        
        # Apply operations in sequence
        result = matrix.copy()
        for op in operations:
            if op == 'identity':
                # Identity operation - no change
                pass
            elif op == 'transpose':
                # Transpose operation
                result = result.T
            elif op == 'tesla_fold':
                # Tesla fold operation - emphasize Tesla nodes
                dr_matrix = np.zeros_like(result)
                for i in range(result.shape[0]):
                    for j in range(result.shape[1]):
                        try:
                            dr = digital_root(int(result[i, j]))
                            dr_matrix[i, j] = dr
                        except:
                            dr_matrix[i, j] = 0
                
                # Emphasize Tesla nodes
                weight_matrix = np.ones_like(result)
                tesla_mask = np.isin(dr_matrix, self.tesla_nodes)
                weight_matrix[tesla_mask] = 3.0  # Triple weight for Tesla nodes
                
                # Apply weighted transformation
                result = result * weight_matrix
                
                # Track Tesla alignment
                self.tesla_alignment += np.sum(tesla_mask) / (result.shape[0] * result.shape[1])
            elif op == 'rotation':
                # Rotation operation - 90 degree rotation
                result = np.rot90(result)
        
        # Apply termination anchor
        result = self._apply_termination_anchor(result)
        
        return result
    
    def _apply_termination_anchor(self, matrix):
        """
        Apply the termination anchor to stabilize the transformation.
        
        This uses the singularity and termination values from the gateway pattern.
        
        Args:
            matrix: Input matrix
            
        Returns:
            Stabilized matrix
        """
        # Create stabilization factor based on singularity and termination
        stabilizer = self.singularity / self.termination
        
        # Apply stabilizer with preservation of Tesla nodes
        rows, cols = matrix.shape
        dr_matrix = np.zeros_like(matrix)
        
        for i in range(rows):
            for j in range(cols):
                try:
                    dr = digital_root(int(matrix[i, j]))
                    dr_matrix[i, j] = dr
                except:
                    dr_matrix[i, j] = 0
        
        # Create stabilized matrix
        stabilized = matrix.copy()
        
        # Apply stabilization with Tesla node preservation
        tesla_mask = np.isin(dr_matrix, self.tesla_nodes)
        non_tesla_mask = ~tesla_mask
        
        # Apply different stabilization to Tesla and non-Tesla nodes
        if np.any(tesla_mask):
            stabilized[tesla_mask] = matrix[tesla_mask] * (1 + stabilizer)
        if np.any(non_tesla_mask):
            stabilized[non_tesla_mask] = matrix[non_tesla_mask] * stabilizer
        
        return stabilized
    
    def _resize_preserving_properties(self, matrix, target_shape):
        """
        Resize matrix to target shape while preserving key mathematical properties.
        
        Args:
            matrix: Input matrix
            target_shape: Target shape (rows, cols)
            
        Returns:
            Resized matrix preserving properties
        """
        rows, cols = target_shape
        current_rows, current_cols = matrix.shape
        
        # If target is larger, we handled that in the extension phase
        if rows >= current_rows and cols >= current_cols:
            return matrix[:rows, :cols]
        
        # If target is smaller, we need to compress while preserving properties
        # Use weighted average with Tesla nodes emphasized
        result = np.zeros((rows, cols))
        
        # Create weight matrix emphasizing Tesla nodes
        weight_matrix = np.ones_like(matrix)
        dr_matrix = np.zeros_like(matrix)
        
        for i in range(current_rows):
            for j in range(current_cols):
                try:
                    dr = digital_root(int(matrix[i, j]))
                    dr_matrix[i, j] = dr
                    if dr in self.tesla_nodes:
                        weight_matrix[i, j] = 3.0  # Triple weight for Tesla nodes
                except:
                    pass
        
        # Calculate row and column scaling factors
        row_scale = current_rows / rows
        col_scale = current_cols / cols
        
        # Use weighted average to resize
        for i in range(rows):
            for j in range(cols):
                # Define region in original matrix
                row_start = int(i * row_scale)
                row_end = int((i + 1) * row_scale)
                col_start = int(j * col_scale)
                col_end = int((j + 1) * col_scale)
                
                # Clamp to valid range
                row_end = min(row_end, current_rows)
                col_end = min(col_end, current_cols)
                
                # Extract region
                region = matrix[row_start:row_end, col_start:col_end]
                weights = weight_matrix[row_start:row_end, col_start:col_end]
                
                # Calculate weighted average
                if np.sum(weights) > 0:
                    result[i, j] = np.sum(region * weights) / np.sum(weights)
                else:
                    result[i, j] = np.mean(region)
        
        return result
    
    def calculate_tesla_alignment(self):
        """
        Calculate the Tesla node alignment percentage.
        
        This measures how well the transformation aligns with Tesla nodes,
        which is a key indicator of the transformation's effectiveness.
        
        Returns:
            float: Tesla alignment percentage (0-100)
        """
        if self.operations_count == 0:
            return 0.0
        
        # Calculate average alignment across all operations
        avg_alignment = self.tesla_alignment / max(1, self.operations_count)
        
        # Convert to percentage and ensure in valid range
        return min(100.0, max(0.0, avg_alignment * 100.0))
    
    def reset_stats(self):
        """Reset the statistics tracking."""
        self.tesla_alignment = 0.0
        self.operations_count = 0