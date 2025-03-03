"""
Quantum State Management System
"""
import numpy as np
from typing import Dict, List
from .temporal_engine import TemporalEngine
from .compression_core import CompressionCore

class StateManager:
    def __init__(self):
        self.temporal_engine = TemporalEngine()
        self.compression_core = CompressionCore()
        self.active_states = {}
        
    def create_quantum_state(self, state_id: str, initial_values: np.ndarray):
        """Create and initialize a new quantum state"""
        self.temporal_engine.initialize_state(state_id, initial_values)
        self.active_states[state_id] = {
            'created_at': np.datetime64('now'),
            'compression_ratio': 1.0,
            'evolution_steps': 0
        }
        
    def evolve_state(self, state_id: str, steps: int = 1):
        """Evolve quantum state through specified steps"""
        for _ in range(steps):
            self.temporal_engine.evolve_state(state_id, 0.1)
            self.active_states[state_id]['evolution_steps'] += 1
            
    def compress_and_store(self, state_id: str) -> str:
        """Compress and store quantum state"""
        state_data = self.temporal_engine.get_state_metrics(state_id)['state_vector']
        compressed_data, metadata = self.compression_core.compress_quantum_state(state_data)
        
        # Generate unique filename using state ID and timestamp
        filename = f"quantum_state_{state_id}_{np.datetime64('now')}.qstate"
        self.compression_core.save_compressed_state(compressed_data, filename)
        
        # Update compression metrics
        compression_ratio = len(state_data) / len(compressed_data)
        self.active_states[state_id]['compression_ratio'] = compression_ratio
        
        return filename
    
    def load_and_decompress(self, filename: str) -> str:
        """Load and decompress quantum state"""
        compressed_data = self.compression_core.load_compressed_state(filename)
        metadata = {
            'original_shape': (2, 2),  # Default shape for qubit state
            'encoding_params': {
                'carrier_freq': 440,
                'data_freq': 20
            }
        }
        reconstructed_state = self.compression_core.decompress_quantum_state(
            compressed_data, metadata
        )
        
        # Create new state ID and initialize
        new_state_id = f"reconstructed_{np.datetime64('now')}"
        self.create_quantum_state(new_state_id, reconstructed_state)
        
        return new_state_id
    
    def get_state_summary(self, state_id: str) -> Dict:
        """Get comprehensive summary of quantum state"""
        metrics = self.temporal_engine.get_state_metrics(state_id)
        return {
            **metrics,
            **self.active_states[state_id]
        }
