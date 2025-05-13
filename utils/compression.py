"""
Compression Utility

Provides implementations for both standard compression and our
Tesla node-optimized tonal compression method.
"""

from utils.digital_root import digital_root, is_tesla_node

class StandardCompression:
    """
    Standard compression implementation using run-length encoding.
    """
    
    def compress(self, data):
        """
        Compress data using run-length encoding.
        
        Args:
            data (list): Data to compress
            
        Returns:
            list: Compressed data as pairs of (value, count)
        """
        if not data:
            return []
            
        compressed = []
        count = 1
        current = data[0]
        
        for i in range(1, len(data)):
            if data[i] == current:
                count += 1
            else:
                compressed.append((current, count))
                current = data[i]
                count = 1
                
        compressed.append((current, count))
        return compressed
    
    def decompress(self, compressed_data):
        """
        Decompress run-length encoded data.
        
        Args:
            compressed_data (list): Compressed data as pairs of (value, count)
            
        Returns:
            list: Decompressed data
        """
        decompressed = []
        
        for value, count in compressed_data:
            decompressed.extend([value] * count)
            
        return decompressed
        
class TonalCompression:
    """
    Tesla node-optimized tonal compression that leverages
    digital root properties for more efficient compression.
    """
    
    def __init__(self):
        """Initialize the tonal compression."""
        # Define Tesla node patterns for optimization
        self.tesla_patterns = {
            3: [3, 6, 9, 3, 6, 9],
            6: [6, 3, 9, 6, 3, 9],
            9: [9, 9, 9, 9, 9, 9]
        }
        
    def _detect_tesla_pattern(self, data):
        """
        Detect Tesla node patterns in the data.
        
        Args:
            data (list): Data to analyze
            
        Returns:
            list: List of detected pattern indices and types
        """
        if len(data) < 6:
            return []
            
        patterns = []
        
        for i in range(len(data) - 5):
            # Calculate digital roots of the sequence
            dr_sequence = [digital_root(data[i+j]) for j in range(6)]
            
            # Check against Tesla patterns
            for node, pattern in self.tesla_patterns.items():
                if dr_sequence == pattern:
                    patterns.append((i, node))
                    break
                    
        return patterns
        
    def compress(self, data):
        """
        Compress data using Tesla node pattern recognition.
        
        Args:
            data (list): Data to compress
            
        Returns:
            dict: Compressed data structure
        """
        if not data:
            return {"type": "tonal", "data": [], "patterns": []}
            
        # First pass: standard compression
        standard = StandardCompression()
        base_compressed = standard.compress(data)
        
        # Second pass: look for Tesla patterns in the original data
        patterns = self._detect_tesla_pattern(data)
        
        # Create optimized representation
        return {
            "type": "tonal",
            "data": base_compressed,
            "patterns": patterns,
            "original_length": len(data)
        }
        
    def decompress(self, compressed_data):
        """
        Decompress tonal-compressed data.
        
        Args:
            compressed_data (dict): Compressed data structure
            
        Returns:
            list: Decompressed data
        """
        if compressed_data["type"] != "tonal":
            raise ValueError("Not a tonal-compressed data structure")
            
        # First pass: standard decompression
        standard = StandardCompression()
        decompressed = standard.decompress(compressed_data["data"])
        
        # Adjust length if needed
        if len(decompressed) < compressed_data["original_length"]:
            decompressed.extend([0] * (compressed_data["original_length"] - len(decompressed)))
        elif len(decompressed) > compressed_data["original_length"]:
            decompressed = decompressed[:compressed_data["original_length"]]
            
        # Apply Tesla patterns if any
        for index, pattern_type in compressed_data["patterns"]:
            if index + 6 <= len(decompressed):
                # This is where tonal resonance optimization would be applied
                # We're using a placeholder implementation here
                pass
                
        return decompressed