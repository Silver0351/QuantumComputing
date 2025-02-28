import hashlib
import json
import time
from typing import Any, Dict, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class TemporalSnapshot:
    """Represents a temporal snapshot of quantum state"""
    timestamp: float
    state_hash: str
    data: Dict[str, Any]

class QuantumStateCache:
    """Manages temporal indexing and caching for quantum states"""
    def __init__(self):
        self._cache: Dict[str, TemporalSnapshot] = {}
        self._temporal_index: Dict[float, str] = {}

    def compute_hash(self, data: Dict[str, Any]) -> str:
        """Compute hash for given quantum state data"""
        data_str = json.dumps(data, sort_keys=True)
        return hashlib.sha256(data_str.encode()).hexdigest()

    def store_snapshot(self, data: Dict[str, Any]) -> str:
        """Store a new temporal snapshot"""
        timestamp = time.time()
        state_hash = self.compute_hash(data)
        
        # Create snapshot
        snapshot = TemporalSnapshot(
            timestamp=timestamp,
            state_hash=state_hash,
            data=data
        )
        
        # Update cache and index
        self._cache[state_hash] = snapshot
        self._temporal_index[timestamp] = state_hash
        
        return state_hash

    def get_snapshot(self, state_hash: str) -> Optional[TemporalSnapshot]:
        """Retrieve a snapshot by its hash"""
        return self._cache.get(state_hash)

    def get_latest_snapshot(self) -> Optional[TemporalSnapshot]:
        """Get the most recent snapshot"""
        if not self._temporal_index:
            return None
        latest_time = max(self._temporal_index.keys())
        latest_hash = self._temporal_index[latest_time]
        return self._cache[latest_hash]

    def needs_update(self, data: Dict[str, Any], threshold_seconds: float = 300) -> bool:
        """Check if data needs to be updated based on time and content"""
        current_hash = self.compute_hash(data)
        snapshot = self.get_snapshot(current_hash)
        
        if not snapshot:
            return True
            
        current_time = time.time()
        return (current_time - snapshot.timestamp) > threshold_seconds

# Global cache instance
quantum_cache = QuantumStateCache()
