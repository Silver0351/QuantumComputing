import numpy as np
import logging
from utils.temporal_math_index import temporal_math_index
from utils.compressed_library_cache import compressed_library_cache

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def interpolate_quantum_state(start_state: np.ndarray, end_state: np.ndarray, steps: int = 60):
    """Interpolate between quantum states using temporal math index and compressed cache"""
    try:
        logger.info("Starting quantum state interpolation")
        # Store states in compressed cache
        start_hash = compressed_library_cache.store_entry(
            start_state,
            {'type': 'quantum_state', 'position': 'start'}
        )
        logger.debug("Stored start state with hash: %s", start_hash)

        end_hash = compressed_library_cache.store_entry(
            end_state,
            {'type': 'quantum_state', 'position': 'end'}
        )
        logger.debug("Stored end state with hash: %s", end_hash)

        # Store references in temporal index
        temporal_math_index.store_calculation('quantum_state_start', start_hash)
        temporal_math_index.store_calculation('quantum_state_end', end_hash)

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
        logger.error("Error during quantum state interpolation: %s", str(e))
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