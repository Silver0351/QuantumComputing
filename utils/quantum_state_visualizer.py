import numpy as np
import logging
from utils.temporal_math_index import temporal_math_index
from utils.compressed_library_cache import compressed_library_cache
from datetime import datetime
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Add validation check before interpolation

def validate_quantum_indices(start_hash: str, end_hash: str) -> bool:
    """Validate index connections for quantum state transition"""
    try:
        # Verify start and end states exist in cache
        if not (compressed_library_cache.has_entry(start_hash) and 
                compressed_library_cache.has_entry(end_hash)):
            logger.error("Missing state entries in cache")
            return False

        # Get temporal index validation
        validation = temporal_math_index.validate_temporal_loop()
        if not validation['loop_complete']:
            logger.error(
                "Temporal loop validation failed during quantum state transition:\n" +
                f"Errors: {validation['index_errors']}\n" +
                f"Missing: {validation['missing_connections']}"
            )
            return False

        return True

    except Exception as e:
        logger.error(f"Error validating quantum indices: {str(e)}")
        return False

# Update interpolate_quantum_state to use validation
def interpolate_quantum_state(start_state: np.ndarray, end_state: np.ndarray, steps: int = 60):
    """Interpolate between quantum states using temporal math index and compressed cache"""
    try:
        logger.info("Starting quantum state interpolation")

        # Store states in compressed cache
        start_hash = compressed_library_cache.store_entry(
            start_state,
            {'type': 'quantum_state', 'position': 'start'}
        )
        logger.debug(f"Stored start state with hash: {start_hash}")

        end_hash = compressed_library_cache.store_entry(
            end_state,
            {'type': 'quantum_state', 'position': 'end'}
        )
        logger.debug(f"Stored end state with hash: {end_hash}")

        # Validate indices before proceeding
        if not validate_quantum_indices(start_hash, end_hash):
            raise ValueError("Index validation failed for quantum state transition")

        # Calculate interpolation frames
        frames = temporal_math_index.get_interpolation_frames('quantum_state')
        logger.info("Interpolating over %d frames", frames)

        # Store interpolated states
        interpolated_states = []
        for i in range(frames):
            progress = i / (frames - 1)
            current_state = start_state * (1 - progress) + end_state * progress

            # Store in compressed cache
            state_hash = compressed_library_cache.store_entry(
                current_state,
                {
                    'type': 'quantum_state',
                    'frame': i,
                    'dependencies': [start_hash, end_hash]
                }
            )
            logger.debug("Stored frame %d with hash: %s", i, state_hash)

            # Store reference in temporal index
            temporal_math_index.store_calculation(
                f'quantum_state_frame_{i}',
                state_hash,
                dependencies=['quantum_state_start', 'quantum_state_end']
            )

            interpolated_states.append(current_state)
            temporal_math_index.advance_frame()

        logger.info("Completed quantum state interpolation")
        return interpolated_states

    except Exception as e:
        logger.error(f"Error during quantum state interpolation: {str(e)}")
        raise

def get_quantum_state(frame_index: int) -> np.ndarray:
    """Retrieve quantum state from compressed cache using temporal index"""
    try:
        logger.debug("Retrieving quantum state for frame %d", frame_index)
        state_hash = temporal_math_index.get_calculation(f'quantum_state_frame_{frame_index}')
        if state_hash:
            logger.debug("Found state hash: %s", state_hash)
            state = compressed_library_cache.get_entry(state_hash)
            if state is not None:
                logger.debug("Successfully retrieved quantum state")
                return state
            logger.warning("Failed to retrieve state from compressed cache")
        else:
            logger.warning("No state hash found for frame %d", frame_index)
        return None
    except Exception as e:
        logger.error("Error retrieving quantum state: %s", str(e))
        return None

def visualize_error_correction(correction_type: str, error_rate: float) -> Dict[str, Any]:
    """Visualize error correction with proper index routing"""
    try:
        # Create error correction data
        correction_data = {
            'type': correction_type,
            'error_rate': error_rate,
            'timestamp': datetime.now().isoformat()
        }

        # Store with proper indexing
        key = temporal_math_index.store_error_correction_data(
            correction_type=correction_type,
            data=correction_data
        )

        # Validate indices
        validation_results = temporal_math_index.validate_temporal_loop()
        if not validation_results['loop_complete']:
            logger.warning(
                "Error correction visualization indices incomplete:\n" +
                f"Errors: {validation_results['index_errors']}\n" +
                f"Missing: {validation_results['missing_connections']}"
            )

        return {
            'key': key,
            'validation': validation_results,
            'routing_path': f'/quantum_concepts/error_correction/{correction_type}'
        }

    except Exception as e:
        logger.error(f"Error in error correction visualization: {str(e)}")
        raise