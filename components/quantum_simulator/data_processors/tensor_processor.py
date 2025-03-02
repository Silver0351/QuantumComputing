"""Tensor processing and decomposition system"""
import numpy as np
import logging
from typing import List, Optional

logger = logging.getLogger(__name__)

class TensorProcessor:
    def __init__(self):
        """Initialize the tensor processor."""
        self.current_tensor = None

    def decompose_tensor(self, tensor: np.ndarray, rank: int) -> Optional[List[np.ndarray]]:
        """
        Decompose a tensor into specified rank using PARAFAC decomposition.
        
        Args:
            tensor: Input tensor as NumPy array
            rank: Positive integer specifying decomposition rank
            
        Returns:
            List of factor matrices
        """
        try:
            if not isinstance(tensor, np.ndarray):
                raise ValueError("Input tensor must be a NumPy array")
            if rank < 1 or not isinstance(rank, int):
                raise ValueError("Rank must be a positive integer")

            # Simple implementation of tensor decomposition
            # In practice, this would use tensorly or another specialized library
            self.current_tensor = tensor
            factor_matrices = []
            
            # For each mode of the tensor
            for i in range(tensor.ndim):
                # Unfold the tensor along this mode
                unfolded = np.reshape(tensor, (tensor.shape[i], -1))
                # Take SVD and keep top 'rank' components
                U, _, _ = np.linalg.svd(unfolded, full_matrices=False)
                factor_matrices.append(U[:, :rank])

            return factor_matrices
            
        except Exception as e:
            logger.error(f"Error decomposing tensor: {str(e)}")
            raise
