import numpy as np
import time
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class StateCheckpoint:
    """Represents a static checkpoint of system state"""
    timestamp: float
    index: str
    metrics: Dict[str, Any]
    coherence_value: float
    node_states: Dict[str, Any]

class StateManager:
    """Manages state checkpoints and references for the quantum system"""
    
    def __init__(self):
        self.checkpoints: Dict[str, StateCheckpoint] = {}
        self.current_index = 0
        self.logger = logging.getLogger(__name__)
    
    def create_checkpoint(self, metrics: Dict[str, Any], node_states: Dict[str, Any]) -> str:
        """Create a new state checkpoint with serialized index"""
        try:
            # Generate serial index
            checkpoint_index = f"cp_{self.current_index:08d}_{int(time.time())}"
            self.current_index += 1
            
            # Calculate coherence based on node states
            coherence = self._calculate_coherence(node_states)
            
            # Create checkpoint
            checkpoint = StateCheckpoint(
                timestamp=time.time(),
                index=checkpoint_index,
                metrics=metrics.copy(),  # Deep copy to ensure immutability
                coherence_value=coherence,
                node_states=node_states.copy()
            )
            
            self.checkpoints[checkpoint_index] = checkpoint
            self.logger.info(f"Created checkpoint: {checkpoint_index} with coherence: {coherence:.4f}")
            
            return checkpoint_index
            
        except Exception as e:
            self.logger.error(f"Failed to create checkpoint: {str(e)}")
            return ""
    
    def get_checkpoint(self, index: str) -> Optional[StateCheckpoint]:
        """Retrieve a specific checkpoint by index"""
        return self.checkpoints.get(index)
    
    def _calculate_coherence(self, node_states: Dict[str, Any]) -> float:
        """Calculate system coherence from node states"""
        try:
            # Extract state values for coherence calculation
            state_values = np.array([
                float(val) if isinstance(val, (int, float)) else 0.0 
                for val in node_states.values()
            ])
            
            # Calculate normalized coherence metric
            coherence = np.mean(np.abs(state_values)) / np.std(state_values) if len(state_values) > 0 else 0.0
            return min(max(coherence, 0.0), 1.0)  # Normalize to [0,1]
            
        except Exception as e:
            self.logger.error(f"Coherence calculation failed: {str(e)}")
            return 0.0
    
    def get_latest_checkpoint(self) -> Optional[StateCheckpoint]:
        """Get the most recent checkpoint"""
        if not self.checkpoints:
            return None
        latest_index = max(self.checkpoints.keys(), key=lambda x: self.checkpoints[x].timestamp)
        return self.checkpoints[latest_index]
    
    def create_page_checkpoint(self, page_index: str, content: Dict[str, Any]) -> str:
        """Create a checkpoint specifically for page content"""
        node_states = {
            'page_index': page_index,
            'content_hash': self._hash_content(content),
            'timestamp': time.time()
        }
        return self.create_checkpoint(
            metrics={'page_metrics': self._get_page_metrics()},
            node_states=node_states
        )
    
    def _hash_content(self, content: Dict[str, Any]) -> str:
        """Create a hash of page content for verification"""
        content_str = str(sorted(content.items()))  # Deterministic string representation
        return f"hash_{hash(content_str)}"
    
    def _get_page_metrics(self) -> Dict[str, Any]:
        """Get current metrics for page checkpointing"""
        return {
            'checkpoint_count': len(self.checkpoints),
            'last_checkpoint_time': time.time(),
            'coherence_average': np.mean([cp.coherence_value for cp in self.checkpoints.values()]) \
                               if self.checkpoints else 0.0
        }

    def verify_checkpoint_coherence(self, checkpoint_index: str) -> bool:
        """Verify the coherence of a specific checkpoint"""
        checkpoint = self.get_checkpoint(checkpoint_index)
        if not checkpoint:
            return False
            
        # Verify checkpoint integrity
        current_hash = self._hash_content(checkpoint.node_states)
        stored_hash = checkpoint.node_states.get('content_hash', '')
        
        return current_hash == stored_hash and checkpoint.coherence_value > 0.9
