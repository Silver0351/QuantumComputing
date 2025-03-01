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
        
    def update_state_indexes(self, 
                           state_params: Dict[str, float],
                           visualization_type: str) -> bool:
        """
        Updates all indexes with new state parameters
        
        Args:
            state_params: Dictionary containing theta, phi and other state parameters
            visualization_type: Type of visualization (e.g. "bloch_sphere")
            
        Returns:
            bool: Success status of the update
        """
        try:
            # Generate timestamp for temporal indexing
            current_time = datetime.now()
            
            # Create coordinate index for the state
            coords = self._calculate_bloch_coordinates(
                state_params['theta'],
                state_params['phi']
            )
            
            # Update temporal index
            temporal_key = f"state_{current_time.isoformat()}"
            self.temporal_index.add_calculation(
                temporal_key,
                {
                    'coordinates': coords,
                    'params': state_params,
                    'type': visualization_type
                }
            )
            
            # Update babel routing chains
            routing_key = self._generate_routing_key(coords)
            self.babel_cache.update_routing_chain(
                routing_key,
                temporal_key,
                coords
            )
            
            # Compress and cache state data
            compressed_data = self._compress_state_data(
                state_params,
                coords,
                visualization_type
            )
            self.compressed_cache.update_entry(
                temporal_key,
                compressed_data
            )
            
            self.last_update = current_time
            logger.info(f"Successfully updated indexes for state at {current_time}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to update state indexes: {str(e)}")
            return False
            
    def _calculate_bloch_coordinates(self, 
                                   theta: float, 
                                   phi: float) -> Tuple[float, float, float]:
        """Calculate coordinates on Bloch sphere"""
        try:
            x = np.sin(theta) * np.cos(phi)
            y = np.sin(theta) * np.sin(phi)
            z = np.cos(theta)
            return (float(x), float(y), float(z))
        except Exception as e:
            logger.error(f"Error calculating Bloch coordinates: {str(e)}")
            return (0.0, 0.0, 0.0)
            
    def _generate_routing_key(self, coords: Tuple[float, float, float]) -> str:
        """Generate unique routing key based on coordinates"""
        return f"bloch_{hash(coords)}"
        
    def _compress_state_data(self,
                            params: Dict[str, float],
                            coords: Tuple[float, float, float],
                            viz_type: str) -> Dict:
        """Compress state data for efficient storage"""
        return {
            'params': params,
            'coordinates': coords,
            'type': viz_type,
            'timestamp': self.last_update.isoformat() if self.last_update else None
        }
        
    def get_last_state(self) -> Optional[Dict]:
        """Retrieve the last updated state"""
        try:
            if not self.last_update:
                return None
                
            temporal_key = f"state_{self.last_update.isoformat()}"
            return self.temporal_index.get_calculation(temporal_key)
            
        except Exception as e:
            logger.error(f"Error retrieving last state: {str(e)}")
            return None
