"""Manages automatic updates of state indexes and routing chains"""
import numpy as np
from datetime import datetime
from typing import Dict, Optional, Tuple
import logging
from utils.temporal_math_index import temporal_math_index, CoordinateIndex
from utils.babel_library_cache import babel_library_cache
from utils.compressed_library_cache import compressed_library_cache

logger = logging.getLogger(__name__)

class StateIndexManager:
    """Manages automatic updates of state indexes and routing chains"""

    def __init__(self):
        self.temporal_index = temporal_math_index
        self.babel_cache = babel_library_cache
        self.compressed_cache = compressed_library_cache
        self.last_update = None

    def store_state(self, 
                   state_params: Dict[str, float],
                   visualization_type: str) -> bool:
        """
        Store state with consistent indexing across all caches
        """
        try:
            # Generate timestamp for temporal indexing
            current_time = datetime.now()

            # Create coordinate index for the state
            coords = self._calculate_bloch_coordinates(
                state_params['theta'],
                state_params['phi']
            )

            # Generate unique routing key based on coordinates
            routing_key = self._generate_routing_key(coords)

            # Create temporal key with ISO format timestamp
            temporal_key = f"state_{current_time.isoformat()}"

            # Store in temporal index with metadata
            self.temporal_index.store_calculation(
                temporal_key,
                {
                    'coordinates': coords,
                    'params': state_params,
                    'type': visualization_type
                },
                metadata={
                    'timestamp': current_time.isoformat(),
                    'visualization_type': visualization_type,
                    'coordinate_system': 'bloch_sphere',
                    'routing_key': routing_key
                }
            )

            # Store in babel cache with consistent key format
            self.babel_cache.store_entry(
                routing_key,
                temporal_key,
                coords
            )

            # Compress and store unified state data
            compressed_data = self._compress_state_data(
                state_params,
                coords,
                visualization_type
            )
            self.compressed_cache.store_entry(
                temporal_key,
                compressed_data
            )

            self.last_update = current_time
            logger.info(f"Successfully stored state indexes at {current_time}")
            return True

        except Exception as e:
            logger.error(f"Failed to store state indexes: {str(e)}")
            return False

    def get_state(self, temporal_key: Optional[str] = None) -> Optional[Dict]:
        """Retrieve state data with consistent access pattern"""
        try:
            if temporal_key is None and self.last_update:
                temporal_key = f"state_{self.last_update.isoformat()}"

            if temporal_key:
                return self.temporal_index.get_calculation(temporal_key)
            return None

        except Exception as e:
            logger.error(f"Error retrieving state: {str(e)}")
            return None

    def _calculate_bloch_coordinates(self, 
                                   theta: float, 
                                   phi: float) -> Tuple[float, float, float]:
        """Calculate coordinates on Bloch sphere with consistent notation"""
        try:
            x = np.sin(theta) * np.cos(phi)
            y = np.sin(theta) * np.sin(phi)
            z = np.cos(theta)
            return (float(x), float(y), float(z))
        except Exception as e:
            logger.error(f"Error calculating Bloch coordinates: {str(e)}")
            return (0.0, 0.0, 0.0)

    def _generate_routing_key(self, coords: Tuple[float, float, float]) -> str:
        """Generate unique routing key with consistent format"""
        coord_hash = hash(coords)
        return f"bloch_state_{coord_hash:016x}"

    def _compress_state_data(self,
                            params: Dict[str, float],
                            coords: Tuple[float, float, float],
                            viz_type: str) -> Dict:
        """Compress state data with unified structure"""
        return {
            'params': params,
            'coordinates': coords,
            'type': viz_type,
            'timestamp': self.last_update.isoformat() if self.last_update else None,
            'routing_key': self._generate_routing_key(coords)
        }