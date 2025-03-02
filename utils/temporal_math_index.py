"""Temporal mathematical indexing system with simplified frame-based storage"""
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
import logging
from math import cos, sin, pi
from datetime import datetime

logger = logging.getLogger(__name__)

@dataclass
class BlochCoordinate:
    theta: float
    phi: float
    r: float = 1.0
    phase: float = 0.0
    frequency_bands: Optional[np.ndarray] = None
    dimension_index: int = 0
    babel_hash: str = ""
    nested_states: List[Any] = None

@dataclass
class CoordinateIndex:
    temporal: float
    spatial: Tuple[float, float, float]
    bloch_state: BlochCoordinate
    priority: float = 0.0
    branch_context: Dict[str, float] = None
    tertiary_priorities: Dict[str, Dict[str, float]] = None

class TemporalMathIndex:
    def __init__(self, frame_count: int = 120):
        """Initialize the temporal mathematical index"""
        self.frame_count = frame_count
        self.current_frame = 0
        self.frames = [None] * frame_count

        # Initialize frames with empty states
        for i in range(frame_count):
            self.frames[i] = {
                'state': None,
                'timestamp': None,
                'metadata': {},
                'routing_chain': []
            }

        logger.info(f"Initialized TemporalMathIndex with {frame_count} frames")

    def store_calculation(self, key: str, value: Any, metadata: Optional[Dict] = None):
        """Store a calculation with routing chain validation"""
        try:
            # Create timestamp and frame data
            timestamp = datetime.now().isoformat()
            frame_data = {
                'state': value,
                'timestamp': timestamp,
                'metadata': metadata or {},
                'routing_chain': [key]
            }

            # Store in current frame
            self.frames[self.current_frame] = frame_data

            # Update frame pointer
            self.current_frame = (self.current_frame + 1) % self.frame_count

            # Validate temporal loop
            self._validate_temporal_loop()

            logger.info(f"Stored calculation {key} at frame {self.current_frame}")
            return True

        except Exception as e:
            logger.error(f"Error storing calculation: {str(e)}")
            return False

    def get_calculation(self, key: str) -> Optional[Any]:
        """Get a calculation with routing chain validation"""
        try:
            # Search frames in reverse chronological order
            for i in range(self.frame_count):
                frame_idx = (self.current_frame - i - 1) % self.frame_count
                frame = self.frames[frame_idx]

                if frame and frame['routing_chain'] and frame['routing_chain'][0] == key:
                    return frame['state']
            return None

        except Exception as e:
            logger.error(f"Error getting calculation: {str(e)}")
            return None

    def _validate_temporal_loop(self):
        """Validate temporal loop completion"""
        valid_frames = sum(1 for f in self.frames if f['state'] is not None)
        completion = valid_frames / self.frame_count

        if completion < 0.8:
            logger.warning(f"Temporal loop incomplete: {completion:.2%} frames valid")
        else:
            logger.info(f"Temporal loop validated: {completion:.2%} frames valid")

    def create_coordinate_index(self, timestamp: float, calculation_data: Any) -> CoordinateIndex:
        """Create a coordinate index for temporal tracking"""
        if isinstance(calculation_data, dict) and 'theta' in calculation_data and 'phi' in calculation_data:
            theta = calculation_data['theta']
            phi = calculation_data['phi']
        else:
            # Default values if not provided
            theta = pi/2
            phi = 0.0

        bloch_state = BlochCoordinate(theta=theta, phi=phi)
        spatial = (sin(theta)*cos(phi), sin(theta)*sin(phi), cos(theta))

        return CoordinateIndex(
            temporal=timestamp,
            spatial=spatial,
            bloch_state=bloch_state
        )

# Global instance
temporal_math_index = TemporalMathIndex()