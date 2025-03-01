import numpy as np
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging
from utils.compressed_library_cache import compressed_library_cache

logger = logging.getLogger(__name__)

@dataclass
class TemporalFrame:
    """Represents a single frame in the temporal matrix"""
    timestamp: float
    calculations: Dict[str, Any]
    dependencies: List[str]

class TemporalMathIndex:
    def __init__(self, frame_count: int = 120):  # Optimized for 2 seconds at 60fps
        """Initialize the temporal mathematical index"""
        self.frame_count = frame_count
        self.current_frame = 0
        self.frames = [None] * frame_count
        self.calculation_cache = {}
        logger.info(f"Initialized TemporalMathIndex with {frame_count} frames")

    def store_calculation(self, key: str, value: Any, dependencies: Optional[List[str]] = None):
        """Store a calculation in the current frame with compression"""
        try:
            timestamp = self.current_frame / self.frame_count

            # Store the value in compressed cache
            value_hash = compressed_library_cache.store_entry(
                value,
                {
                    'type': 'temporal_calculation',
                    'key': key,
                    'frame': self.current_frame,
                    'dependencies': dependencies or []
                }
            )

            frame = TemporalFrame(
                timestamp=timestamp,
                calculations={key: value_hash},  # Store hash instead of value
                dependencies=dependencies or []
            )

            # Compress and store the frame itself
            frame_hash = compressed_library_cache.store_entry(
                frame,
                {
                    'type': 'temporal_frame',
                    'frame_index': self.current_frame,
                    'timestamp': timestamp
                }
            )

            self.frames[self.current_frame] = frame_hash  # Store frame hash
            self.calculation_cache[key] = value  # Keep last value in memory for quick access
            logger.debug(f"Stored calculation {key} in frame {self.current_frame}")

        except Exception as e:
            logger.error(f"Error storing calculation: {str(e)}")

    def get_calculation(self, key: str, frame_index: Optional[int] = None) -> Any:
        """Get a calculation from a specific frame or the cache with decompression"""
        try:
            if frame_index is None:
                return self.calculation_cache.get(key)

            frame_hash = self.frames[frame_index]
            if frame_hash:
                frame = compressed_library_cache.get_entry(frame_hash)
                if frame and key in frame.calculations:
                    value_hash = frame.calculations[key]
                    return compressed_library_cache.get_entry(value_hash)
            return None

        except Exception as e:
            logger.error(f"Error getting calculation: {str(e)}")
            return None

    def interpolate_calculation(self, key: str, start_frame: int, end_frame: int, 
                           current_frame: int) -> Any:
        """Interpolate a calculation between frames"""
        try:
            start_value = self.get_calculation(key, start_frame)
            end_value = self.get_calculation(key, end_frame)

            if start_value is None or end_value is None:
                return None

            # Handle numerical interpolation
            if isinstance(start_value, (int, float)):
                progress = (current_frame - start_frame) / (end_frame - start_frame)
                return start_value + (end_value - start_value) * progress

            # Handle array interpolation
            if isinstance(start_value, np.ndarray):
                progress = (current_frame - start_frame) / (end_frame - start_frame)
                return start_value + (end_value - start_value) * progress

            # Return end value for non-interpolatable types
            return end_value

        except Exception as e:
            logger.error(f"Error interpolating calculation: {str(e)}")
            return None

    def advance_frame(self):
        """Advance to the next frame"""
        self.current_frame = (self.current_frame + 1) % self.frame_count

    def clear_frame(self, frame_index: int):
        """Clear a specific frame"""
        self.frames[frame_index] = None

    def get_dependencies(self, key: str) -> List[str]:
        """Get dependencies for a calculation"""
        for frame_hash in self.frames:
            if frame_hash:
                frame = compressed_library_cache.get_entry(frame_hash)
                if frame and key in frame.calculations:
                    return frame.dependencies
        return []

    def update_dependent_calculations(self, key: str):
        """Update all calculations that depend on the given key"""
        dependencies = self.get_dependencies(key)
        for dep in dependencies:
            if dep in self.calculation_cache:
                # Trigger recalculation (implementation depends on specific needs)
                pass

    def get_interpolation_frames(self, key: str) -> int:
        """Get optimal number of interpolation frames for a calculation"""
        # Adjust interpolation frames based on calculation complexity
        if key.startswith('quantum_state'):
            return min(60, self.frame_count // 2)  # Higher resolution for quantum states
        elif key.startswith('visualization'):
            return 30  # Standard smooth transitions
        else:
            return 15  # Basic interpolation for other calculations

# Global instance
temporal_math_index = TemporalMathIndex()