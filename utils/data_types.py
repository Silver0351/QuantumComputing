"""Base data types and utilities shared between temporal index and cache"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, Tuple, NamedTuple
import numpy as np

@dataclass
class BlochCoordinate:
    """Represents a position in the Bloch sphere"""
    theta: float  # Polar angle
    phi: float    # Azimuthal angle
    r: float      # Radius (usually 1)
    phase: float  # Quantum phase
    frequency_bands: Optional[np.ndarray] = None  # Multiband signal data
    tone_matrix: Optional[np.ndarray] = None  # Encoded tone matrix

@dataclass
class SpatialFrame:
    """Represents a quantum state frame in Bloch sphere coordinates"""
    coordinates: BlochCoordinate
    superposition_states: List[BlochCoordinate]
    timestamp: float
    frame_index: int
    audio_signal: Optional[np.ndarray] = None  # Compressed audio signal
    hash_cache: Optional[Dict[str, bytes]] = None  # Frame-level hash cache

@dataclass
class CoordinateIndex:
    """Represents a position in the temporal-spatial coordinate system"""
    temporal: float  # Time coordinate
    spatial: Tuple[float, float, float]  # 3D spatial coordinates
    bloch_state: Optional[BlochCoordinate] = None  # Quantum state representation
    priority: float = 0.5  # Priority level for buffering (0-1)

@dataclass
class AudioEncoding:
    """Audio encoding configuration for data compression"""
    frequency_bands: List[Tuple[float, float]]  # Frequency ranges for encoding
    amplitude_matrix: np.ndarray  # Amplitude values for each band
    phase_matrix: np.ndarray  # Phase values for each band
    compression_ratio: float  # Achieved compression ratio

@dataclass
class CacheEntry:
    """Base class for cached data entries"""
    key: str
    metadata: Dict[str, Any]
    data: Any
    spatial_frame: Optional[SpatialFrame] = None
    audio_encoding: Optional[AudioEncoding] = None
    priority: float = 0.5

@dataclass
class CompressionConfig:
    """Configuration for data compression"""
    block_size: int = 1024
    compression_threshold: int = 100
    max_priority: float = 1.0
    frequency_bands: int = 32  # Number of frequency bands for audio encoding
    min_frequency: float = 20.0  # Minimum frequency in Hz
    max_frequency: float = 20000.0  # Maximum frequency in Hz

@dataclass
class ToneMatrix:
    """Represents a tone matrix for data encoding"""
    frequencies: np.ndarray  # Frequency components
    amplitudes: np.ndarray  # Amplitude values
    phases: np.ndarray  # Phase values
    time_points: np.ndarray  # Time points for transitions
    encoded_data: bytes  # Compressed data payload