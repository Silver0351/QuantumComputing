import numpy as np
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
import zlib
import hashlib
import logging
from utils.temporal_math_index import temporal_math_index

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

@dataclass
class CompressedEntry:
    """Represents a compressed data entry in the library"""
    hash_id: str
    compressed_data: bytes
    metadata: Dict[str, Any]
    timestamp: float

class CompressedLibraryCache:
    def __init__(self, chunk_size: int = 1024):
        """Initialize the compressed library cache"""
        self.chunk_size = chunk_size
        self.cache: Dict[str, CompressedEntry] = {}
        self.temporal_index = temporal_math_index
        logger.info("Initialized CompressedLibraryCache with chunk size: %d", chunk_size)

    def compress_data(self, data: Any) -> bytes:
        """Compress data using zlib with optimal settings"""
        try:
            if isinstance(data, np.ndarray):
                data_bytes = data.tobytes()
            else:
                data_bytes = str(data).encode('utf-8')
            compressed = zlib.compress(data_bytes, level=9)
            logger.debug("Compressed data from %d bytes to %d bytes", 
                        len(data_bytes), len(compressed))
            return compressed
        except Exception as e:
            logger.error("Failed to compress data: %s", str(e))
            raise

    def decompress_data(self, compressed_data: bytes) -> Any:
        """Decompress data with type detection"""
        try:
            decompressed = zlib.decompress(compressed_data)
            logger.debug("Decompressed data from %d bytes to %d bytes",
                        len(compressed_data), len(decompressed))
            try:
                # Try to reconstruct numpy array
                return np.frombuffer(decompressed)
            except:
                # Fall back to string
                return decompressed.decode('utf-8')
        except Exception as e:
            logger.error("Failed to decompress data: %s", str(e))
            raise

    def generate_hash(self, data: Any) -> str:
        """Generate unique hash for data entry"""
        try:
            if isinstance(data, np.ndarray):
                data_bytes = data.tobytes()
            else:
                data_bytes = str(data).encode('utf-8')
            hash_id = hashlib.sha256(data_bytes).hexdigest()
            logger.debug("Generated hash: %s", hash_id)
            return hash_id
        except Exception as e:
            logger.error("Failed to generate hash: %s", str(e))
            raise

    def store_entry(self, data: Any, metadata: Dict[str, Any]) -> str:
        """Store data in compressed form with temporal indexing"""
        try:
            hash_id = self.generate_hash(data)
            compressed_data = self.compress_data(data)

            entry = CompressedEntry(
                hash_id=hash_id,
                compressed_data=compressed_data,
                metadata=metadata,
                timestamp=self.temporal_index.current_frame / self.temporal_index.frame_count
            )

            self.cache[hash_id] = entry
            logger.info("Stored entry with hash %s, metadata: %s", hash_id, metadata)

            # Store reference in temporal index
            self.temporal_index.store_calculation(
                f'compressed_entry_{hash_id}',
                {'hash_id': hash_id, 'metadata': metadata},
                dependencies=metadata.get('dependencies', [])
            )

            return hash_id
        except Exception as e:
            logger.error("Failed to store entry: %s", str(e))
            raise

    def get_entry(self, hash_id: str) -> Optional[Any]:
        """Retrieve and decompress data entry"""
        try:
            entry = self.cache.get(hash_id)
            if entry:
                logger.debug("Retrieved entry with hash %s", hash_id)
                return self.decompress_data(entry.compressed_data)
            logger.warning("Entry not found for hash %s", hash_id)
            return None
        except Exception as e:
            logger.error("Failed to get entry: %s", str(e))
            return None

    def process_chunk(self, data: Any, chunk_index: int) -> Optional[Any]:
        """Process a chunk of data with temporal indexing"""
        try:
            if isinstance(data, np.ndarray):
                start_idx = chunk_index * self.chunk_size
                end_idx = min(start_idx + self.chunk_size, data.shape[0])
                if start_idx < data.shape[0]:
                    chunk = data[start_idx:end_idx]
                    logger.debug("Processing chunk %d, size: %d", chunk_index, chunk.size)
                    return self.store_entry(chunk, {
                        'chunk_index': chunk_index,
                        'total_size': data.shape[0],
                        'dependencies': [f'chunk_{chunk_index-1}'] if chunk_index > 0 else []
                    })
            return None
        except Exception as e:
            logger.error("Failed to process chunk: %s", str(e))
            return None

    def get_chunk(self, hash_id: str) -> Optional[Any]:
        """Retrieve a chunk of data with temporal coordination"""
        try:
            entry = self.cache.get(hash_id)
            if entry:
                data = self.decompress_data(entry.compressed_data)
                logger.debug("Retrieved chunk with hash %s", hash_id)
                # Update temporal index for smooth transitions
                self.temporal_index.store_calculation(
                    f'decompressed_chunk_{hash_id}',
                    data,
                    dependencies=[f'compressed_entry_{hash_id}']
                )
                return data
            logger.warning("Chunk not found for hash %s", hash_id)
            return None
        except Exception as e:
            logger.error("Failed to get chunk: %s", str(e))
            return None

# Global instance
compressed_library_cache = CompressedLibraryCache()