"""
Matrix Initialization and Quantum State Management
"""
import numpy as np
from typing import Dict, List, Tuple

class MatrixInitializer:
    def __init__(self):
        self.dimension = 2  # Default qubit dimension
        self.precision = 1e-10
        self.state_cache = {}
        
    def initialize_quantum_state(self, state_id: str, theta: float = 0, phi: float = 0) -> np.ndarray:
        """Initialize a new quantum state vector"""
        # Create quantum state using spherical coordinates
        alpha = np.cos(theta/2)
        beta = np.sin(theta/2) * np.exp(1j * phi)
        
        state = np.array([alpha, beta], dtype=complex)
        self.state_cache[state_id] = state
        return state
    
    def create_density_matrix(self, state: np.ndarray) -> np.ndarray:
        """Create density matrix from pure state"""
        return np.outer(state, state.conj())
    
    def apply_quantum_gate(self, state: np.ndarray, gate: np.ndarray) -> np.ndarray:
        """Apply quantum gate to state"""
        return gate @ state
    
    def measure_state(self, state: np.ndarray) -> Tuple[int, float]:
        """Perform quantum measurement"""
        probabilities = np.abs(state)**2
        outcome = np.random.choice([0, 1], p=probabilities)
        return outcome, probabilities[outcome]
    
    def create_bell_state(self) -> np.ndarray:
        """Create maximally entangled Bell state"""
        return np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    
    def create_temporal_basis(self, dimension: int) -> List[np.ndarray]:
        """Create temporal basis states"""
        basis_states = []
        for i in range(dimension):
            state = np.zeros(dimension, dtype=complex)
            state[i] = 1
            basis_states.append(state)
        return basis_states
    
    def initialize_qutrit(self, alpha: float, beta: float, gamma: float) -> np.ndarray:
        """Initialize three-level quantum state (qutrit)"""
        state = np.array([alpha, beta, gamma], dtype=complex)
        return state / np.linalg.norm(state)
    
    def get_state_statistics(self, state_id: str) -> Dict:
        """Get quantum state statistics"""
        if state_id not in self.state_cache:
            raise KeyError(f"State {state_id} not found in cache")
            
        state = self.state_cache[state_id]
        return {
            'norm': np.linalg.norm(state),
            'purity': np.abs(np.vdot(state, state))**2,
            'dimension': len(state)
        }
