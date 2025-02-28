import hashlib
import json
import time
from typing import Any, Dict, Optional, List, Tuple
from dataclasses import dataclass
from datetime import datetime

@dataclass
class TemporalSnapshot:
    """Represents a temporal snapshot of quantum state"""
    timestamp: float
    state_hash: str
    data: Dict[str, Any]
    version: int = 1
    compression_ratio: float = 1.0

class QuantumStateCache:
    """Manages temporal indexing and caching for quantum states"""
    def __init__(self):
        self._cache: Dict[str, TemporalSnapshot] = {}
        self._temporal_index: Dict[float, str] = {}
        self._performance_metrics: Dict[str, List[float]] = {
            'hit_rate': [],
            'response_time': [],
            'compression_ratio': []
        }
        self._requests_count: int = 0
        self._hits_count: int = 0

    def compute_hash(self, data: Dict[str, Any]) -> str:
        """Compute hash for given quantum state data"""
        data_str = json.dumps(data, sort_keys=True)
        return hashlib.sha256(data_str.encode()).hexdigest()

    def store_snapshot(self, data: Dict[str, Any]) -> str:
        """Store a new temporal snapshot with enhanced metrics"""
        start_time = time.time()
        timestamp = start_time
        state_hash = self.compute_hash(data)

        # Create snapshot with version tracking
        snapshot = TemporalSnapshot(
            timestamp=timestamp,
            state_hash=state_hash,
            data=data,
            version=self._get_next_version(state_hash),
            compression_ratio=self._calculate_compression_ratio(data)
        )

        # Update cache and index
        self._cache[state_hash] = snapshot
        self._temporal_index[timestamp] = state_hash

        # Update performance metrics
        response_time = time.time() - start_time
        self._update_metrics(False, response_time)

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
        start_time = time.time()
        current_hash = self.compute_hash(data)
        snapshot = self.get_snapshot(current_hash)

        if not snapshot:
            self._update_metrics(False, time.time() - start_time)
            return True

        current_time = time.time()
        needs_update = (current_time - snapshot.timestamp) > threshold_seconds

        # Update performance metrics
        self._update_metrics(not needs_update, time.time() - start_time)

        return needs_update

    def get_performance_metrics(self) -> Dict[str, float]:
        """Get current performance metrics"""
        if not self._performance_metrics['hit_rate']:
            return {
                'hit_rate': 0.0,
                'avg_response_time': 0.0,
                'avg_compression_ratio': 1.0
            }

        return {
            'hit_rate': self._hits_count / max(1, self._requests_count) * 100,
            'avg_response_time': sum(self._performance_metrics['response_time']) / len(self._performance_metrics['response_time']),
            'avg_compression_ratio': sum(self._performance_metrics['compression_ratio']) / len(self._performance_metrics['compression_ratio'])
        }

    def _get_next_version(self, state_hash: str) -> int:
        """Get next version number for a state"""
        if state_hash in self._cache:
            return self._cache[state_hash].version + 1
        return 1

    def _calculate_compression_ratio(self, data: Dict[str, Any]) -> float:
        """Calculate compression ratio for stored data"""
        original_size = len(json.dumps(data).encode())
        compressed_size = len(json.dumps(data, separators=(',', ':')).encode())
        return original_size / max(1, compressed_size)

    def _update_metrics(self, is_hit: bool, response_time: float):
        """Update cache performance metrics"""
        self._requests_count += 1
        if is_hit:
            self._hits_count += 1

        self._performance_metrics['response_time'].append(response_time)
        if len(self._performance_metrics['response_time']) > 100:
            self._performance_metrics['response_time'].pop(0)

        latest_compression_ratio = self._calculate_compression_ratio(self.get_latest_snapshot().data) if self.get_latest_snapshot() else 1.0
        self._performance_metrics['compression_ratio'].append(latest_compression_ratio)
        if len(self._performance_metrics['compression_ratio']) > 100:
            self._performance_metrics['compression_ratio'].pop(0)


# Global cache instance
quantum_cache = QuantumStateCache()