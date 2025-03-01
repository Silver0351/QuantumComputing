import numpy as np
from utils.temporal_math_index import temporal_math_index

def interpolate_quantum_state(start_state: np.ndarray, end_state: np.ndarray, steps: int = 60):
    """Interpolate between quantum states using temporal math index"""
    # Store initial and final states
    temporal_math_index.store_calculation('quantum_state_start', start_state)
    temporal_math_index.store_calculation('quantum_state_end', end_state)
    
    # Calculate interpolation frames
    frames = temporal_math_index.get_interpolation_frames('quantum_state')
    
    # Store interpolated states
    for i in range(frames):
        progress = i / (frames - 1)
        interpolated_state = temporal_math_index.interpolate_calculation(
            'quantum_state',
            0,  # start frame
            frames - 1,  # end frame
            i  # current frame
        )
        if interpolated_state is not None:
            temporal_math_index.store_calculation(
                f'quantum_state_frame_{i}',
                interpolated_state,
                dependencies=['quantum_state_start', 'quantum_state_end']
            )
        temporal_math_index.advance_frame()
    
    return [
        temporal_math_index.get_calculation(f'quantum_state_frame_{i}')
        for i in range(frames)
    ]
