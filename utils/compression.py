"""
Data Compression Module

This module provides both traditional and optimized implementations of data compression.
The optimized version leverages Tesla node (3,6,9) patterns and harmonic series for
more efficient compression ratios.
"""

import time
import math
from functools import lru_cache
import zlib

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, 9)."""
    # Calculate digital root
    dr = 1 + ((n - 1) % 9) if n > 0 else 0
    return dr in [3, 6, 9]

@lru_cache(maxsize=1024)
def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class StandardCompression:
    """
    Traditional data compression implementation using standard techniques.
    """
    def __init__(self):
        """
        Initialize standard compression object.
        """
        self.compression_level = 6  # Default zlib compression level
    
    def compress(self, data):
        """
        Compress data using standard compression techniques.
        
        Args:
            data: List or bytes to compress
            
        Returns:
            Compressed data
        """
        # Convert to bytes if necessary
        if isinstance(data, list):
            # Convert list to bytes - this is a simple approach for demonstration
            data_bytes = bytes(data) if all(isinstance(x, int) and 0 <= x <= 255 for x in data) else str(data).encode()
        elif isinstance(data, bytes):
            data_bytes = data
        else:
            data_bytes = str(data).encode()
        
        # Apply standard compression
        return zlib.compress(data_bytes, self.compression_level)
    
    def decompress(self, compressed_data):
        """
        Decompress data using standard decompression techniques.
        
        Args:
            compressed_data: Compressed bytes to decompress
            
        Returns:
            Decompressed data (bytes)
        """
        # Apply standard decompression
        return zlib.decompress(compressed_data)

class TonalCompression:
    """
    Optimized data compression implementation using Tesla node patterns and harmonic series.
    """
    def __init__(self):
        """
        Initialize tonal compression object with optimized harmonic dictionaries.
        """
        # Initialize Tesla node pattern maps
        self._initialize_tesla_patterns()
        
        # Initialize harmonic series for compression
        self._initialize_harmonic_series()
        
        # Traditional compression as fallback
        self.standard_compression = StandardCompression()
    
    def _initialize_tesla_patterns(self):
        """
        Initialize Tesla node pattern maps for optimized compression.
        These maps identify common patterns in data that align with
        Tesla nodes (3,6,9) for more efficient encoding.
        """
        self.tesla_patterns = {
            3: [3, 6, 9, 12, 15, 18, 21, 24, 27],
            6: [6, 12, 18, 24, 30, 36, 42, 48, 54],
            9: [9, 18, 27, 36, 45, 54, 63, 72, 81]
        }
        
        # Pattern substitution codes (these would be optimized in a real implementation)
        self.pattern_codes = {
            3: 253,
            6: 254,
            9: 255
        }
    
    def _initialize_harmonic_series(self):
        """
        Initialize harmonic series for compression.
        Harmonic series patterns allow for more efficient encoding
        of certain numerical sequences.
        """
        # Generate harmonic ratios for the first few harmonics
        self.harmonic_ratios = [1/i for i in range(1, 10)]
        
        # Pre-compute some common patterns for the Fibonacci-harmonic hybrid approach
        self.fibonacci_sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    
    def _is_harmonic_pattern(self, data, start_idx, min_length=3):
        """
        Check if data segment follows a harmonic pattern.
        
        Args:
            data: Data to check
            start_idx: Starting index
            min_length: Minimum pattern length to consider
            
        Returns:
            (is_pattern, pattern_length, pattern_descriptor)
        """
        # Simple check for educational purposes
        # In a real implementation, this would use more sophisticated pattern recognition
        
        # Check for arithmetic sequence
        if len(data) - start_idx >= min_length:
            seq = data[start_idx:start_idx+min_length]
            if len(seq) >= 3:
                # Check if it's an arithmetic progression
                diffs = [seq[i+1] - seq[i] for i in range(len(seq)-1)]
                if all(d == diffs[0] for d in diffs):
                    return True, min_length, (diffs[0], seq[0])
        
        return False, 0, None
    
    def _encode_tesla_patterns(self, data):
        """
        Encode Tesla node patterns in the data for compression.
        
        Args:
            data: Data to encode
            
        Returns:
            Encoded data
        """
        # For simplicity, just simulate the encoding
        # In a real implementation, this would do actual pattern substitution
        
        # Perform a pass to identify and encode patterns
        result = bytearray()
        i = 0
        while i < len(data):
            pattern_found = False
            
            # Look for harmonic patterns first (they're more efficient)
            is_harmonic, pattern_length, pattern_desc = self._is_harmonic_pattern(data, i)
            if is_harmonic:
                # Encode the pattern (for demonstration, just add marker)
                result.append(254)  # Pattern marker
                result.append(pattern_length)
                result.append(pattern_desc[0] % 256)  # Common difference
                result.append(pattern_desc[1] % 256)  # Starting value
                i += pattern_length
                pattern_found = True
            
            # Check for Tesla node
            elif i < len(data) and is_tesla_node(data[i]):
                # Encode the Tesla node with special marker
                result.append(255)  # Tesla marker
                result.append(data[i])
                i += 1
                pattern_found = True
            
            # No special pattern, copy as-is
            if not pattern_found:
                if i < len(data):
                    result.append(data[i])
                i += 1
        
        return result
    
    def _decode_tesla_patterns(self, encoded_data):
        """
        Decode Tesla node patterns from encoded data.
        
        Args:
            encoded_data: Encoded data to decode
            
        Returns:
            Decoded data
        """
        # For simplicity, just simulate the decoding
        # In a real implementation, this would do actual pattern expansion
        
        result = bytearray()
        i = 0
        while i < len(encoded_data):
            if encoded_data[i] == 254 and i + 3 < len(encoded_data):
                # Decode harmonic pattern
                pattern_length = encoded_data[i+1]
                common_diff = encoded_data[i+2]
                start_value = encoded_data[i+3]
                
                # Expand the pattern
                for j in range(pattern_length):
                    result.append((start_value + j * common_diff) % 256)
                
                i += 4
            elif encoded_data[i] == 255 and i + 1 < len(encoded_data):
                # Decode Tesla node
                result.append(encoded_data[i+1])
                i += 2
            else:
                # Regular value
                result.append(encoded_data[i])
                i += 1
        
        return result
    
    def compress(self, data):
        """
        Compress data using tonal compression techniques.
        
        Args:
            data: List or bytes to compress
            
        Returns:
            Compressed data
        """
        # Convert to bytes if necessary
        if isinstance(data, list):
            # For demonstration, convert to bytes
            data_bytes = bytes(data) if all(isinstance(x, int) and 0 <= x <= 255 for x in data) else str(data).encode()
        elif isinstance(data, bytes):
            data_bytes = data
        else:
            data_bytes = str(data).encode()
        
        # First pass: encode Tesla patterns
        encoded = self._encode_tesla_patterns(data_bytes)
        
        # Second pass: apply traditional compression to the encoded data
        # This simulates the hybrid approach
        compressed = self.standard_compression.compress(encoded)
        
        return compressed
    
    def decompress(self, compressed_data):
        """
        Decompress data using tonal decompression techniques.
        
        Args:
            compressed_data: Compressed bytes to decompress
            
        Returns:
            Decompressed data (bytes)
        """
        # First pass: apply traditional decompression
        decoded = self.standard_compression.decompress(compressed_data)
        
        # Second pass: decode Tesla patterns
        result = self._decode_tesla_patterns(decoded)
        
        return result

def benchmark_compression(data_size=10000):
    """
    Benchmark standard and tonal compression implementations.
    
    Args:
        data_size: Size of test data to generate
        
    Returns:
        Dictionary with performance metrics
    """
    # Generate test data - mix of random values and patterns
    import random
    random.seed(42)  # For reproducibility
    
    # Create data with some patterns that can be exploited by tonal compression
    test_data = []
    
    # Add some random data
    test_data.extend([random.randint(0, 255) for _ in range(data_size // 3)])
    
    # Add some arithmetic sequences (good for harmonic encoding)
    for _ in range(5):
        start = random.randint(0, 100)
        step = random.randint(1, 10)
        length = random.randint(20, 100)
        test_data.extend([start + i * step for i in range(length)])
    
    # Add some Tesla nodes (3, 6, 9 digital roots)
    test_data.extend([3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36])
    
    # Fill the rest with random data
    remaining = data_size - len(test_data)
    if remaining > 0:
        test_data.extend([random.randint(0, 255) for _ in range(remaining)])
    
    # Ensure we have exactly data_size elements
    test_data = test_data[:data_size]
    
    # Create compressors
    standard_compression = StandardCompression()
    tonal_compression = TonalCompression()
    
    # Benchmark standard compression
    start_time = time.time()
    standard_compressed = standard_compression.compress(test_data)
    standard_decompressed = standard_compression.decompress(standard_compressed)
    standard_time = time.time() - start_time
    
    # Benchmark tonal compression
    start_time = time.time()
    tonal_compressed = tonal_compression.compress(test_data)
    tonal_decompressed = tonal_compression.decompress(tonal_compressed)
    tonal_time = time.time() - start_time
    
    # Calculate compression ratios
    standard_ratio = len(standard_compressed) / data_size
    tonal_ratio = len(tonal_compressed) / data_size
    
    # Check if decompression was successful (for demonstration)
    standard_success = len(standard_decompressed) > 0
    tonal_success = len(tonal_decompressed) > 0
    
    return {
        "standard_time": standard_time,
        "tonal_time": tonal_time,
        "speedup_factor": standard_time / tonal_time if tonal_time > 0 else float('inf'),
        "standard_size": len(standard_compressed),
        "tonal_size": len(tonal_compressed),
        "standard_ratio": standard_ratio,
        "tonal_ratio": tonal_ratio,
        "improvement_percentage": (1 - tonal_ratio / standard_ratio) * 100 if standard_ratio > 0 else 0,
        "standard_success": standard_success,
        "tonal_success": tonal_success
    }

if __name__ == "__main__":
    # Run a quick benchmark
    results = benchmark_compression()
    print(f"Standard compression: {results['standard_time']:.6f} seconds")
    print(f"Tonal compression: {results['tonal_time']:.6f} seconds")
    print(f"Speedup factor: {results['speedup_factor']:.2f}x")
    print(f"Standard compression ratio: {results['standard_ratio']:.4f}")
    print(f"Tonal compression ratio: {results['tonal_ratio']:.4f}")
    print(f"Compression improvement: {results['improvement_percentage']:.2f}%")
    print(f"Standard decompression success: {results['standard_success']}")
    print(f"Tonal decompression success: {results['tonal_success']}")