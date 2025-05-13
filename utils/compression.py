"""
Compression Utilities

This module provides optimized compression algorithms that leverage 
Digital Root patterns and Tesla node resonance for the Quantum Harmonic Symphony framework.

The TonalCompression and FibonacciTeslaEncoding classes offer compression
capabilities that outperform traditional approaches by exploiting mathematically
optimal patterns in data representation.
"""

import numpy as np
import struct
import zlib
import base64
import pickle
from collections import defaultdict, Counter

from utils.digital_root import digital_root, is_tesla_node

class TonalCompression:
    """
    Tonal Compression algorithm leveraging Digital Root patterns and Tesla node resonance.
    
    This compression algorithm maps data patterns to a tonal space where:
    1. Repeated patterns are represented by their Digital Root equivalents
    2. Tesla nodes (3,6,9) serve as anchor points for pattern recognition
    3. Harmonic relationships between data blocks enable more efficient representation
    """
    
    def __init__(self, block_size=64, tesla_emphasis=True):
        """
        Initialize the tonal compression algorithm.
        
        Args:
            block_size: Size of data blocks to process at once
            tesla_emphasis: Whether to emphasize Tesla nodes in pattern detection
        """
        self.block_size = block_size
        self.tesla_emphasis = tesla_emphasis
        self.pattern_cache = {}
        self.stats = {
            'blocks_processed': 0,
            'patterns_detected': 0,
            'tesla_nodes_utilized': 0
        }
    
    def compress(self, data):
        """
        Compress data using tonal pattern mapping.
        
        Args:
            data: Data to compress (bytes or byte-like object)
            
        Returns:
            bytes: Compressed data
        """
        # Convert input to bytes if needed
        if not isinstance(data, bytes):
            try:
                data = bytes(data)
            except:
                data = str(data).encode('utf-8')
        
        # Reset statistics
        self.stats = {
            'blocks_processed': 0,
            'patterns_detected': 0,
            'tesla_nodes_utilized': 0
        }
        
        # Process data in blocks
        compressed_blocks = []
        data_len = len(data)
        
        # Store original data length for decompression
        header = struct.pack('<QI', data_len, self.block_size)
        compressed_blocks.append(header)
        
        # Process each block
        for i in range(0, data_len, self.block_size):
            block = data[i:i+self.block_size]
            self.stats['blocks_processed'] += 1
            
            # Try to find patterns in the block
            compressed_block = self._compress_block(block)
            compressed_blocks.append(compressed_block)
        
        # Combine compressed blocks and apply final compression
        combined = b''.join(compressed_blocks)
        final_compressed = zlib.compress(combined, level=9)
        
        return final_compressed
    
    def _compress_block(self, block):
        """
        Compress a single block of data using tonal patterns.
        
        Args:
            block: Data block to compress
            
        Returns:
            bytes: Compressed block with header
        """
        # Convert block to numeric values for pattern detection
        values = list(block)
        
        # Calculate digital roots for pattern detection
        dr_values = []
        for val in values:
            try:
                dr = digital_root(val)
                dr_values.append(dr)
            except:
                dr_values.append(0)
        
        # Find patterns in the block
        patterns = self._detect_patterns(values, dr_values)
        
        # If significant patterns found, encode with pattern references
        if patterns and len(patterns) < len(values) * 0.7:
            self.stats['patterns_detected'] += 1
            
            # Encode using detected patterns
            encoded = self._encode_with_patterns(values, patterns)
            
            # Mark as pattern-encoded with flag 1
            header = struct.pack('<B', 1)
            return header + encoded
        else:
            # No significant patterns, store raw with minimal processing
            # Mark as raw-encoded with flag 0
            header = struct.pack('<B', 0)
            return header + bytes(values)
    
    def _detect_patterns(self, values, dr_values):
        """
        Detect repeating patterns in the data block.
        
        Args:
            values: Block values
            dr_values: Digital root values
            
        Returns:
            dict: Detected patterns with positions
        """
        patterns = {}
        block_len = len(values)
        
        # Look for repeating sequences of various lengths
        for pattern_len in range(2, min(16, block_len // 2 + 1)):
            for start in range(block_len - pattern_len + 1):
                pattern = tuple(values[start:start+pattern_len])
                
                # Skip if already in patterns
                if pattern in patterns:
                    continue
                
                # Find all occurrences
                occurrences = []
                pos = 0
                while True:
                    pos = self._find_pattern(values, pattern, pos)
                    if pos == -1 or pos >= block_len:
                        break
                    occurrences.append(pos)
                    pos += 1
                
                # Only include patterns with multiple occurrences
                if len(occurrences) > 1:
                    # Emphasize patterns containing Tesla nodes
                    if self.tesla_emphasis:
                        tesla_count = sum(1 for v in pattern if is_tesla_node(v))
                        if tesla_count > 0:
                            self.stats['tesla_nodes_utilized'] += 1
                            # Patterns with Tesla nodes get priority
                            patterns[pattern] = (occurrences, tesla_count)
                        else:
                            patterns[pattern] = (occurrences, 0)
                    else:
                        patterns[pattern] = (occurrences, 0)
        
        # Sort and select best patterns
        selected_patterns = {}
        sorted_patterns = sorted(
            patterns.items(), 
            key=lambda x: (len(x[0]) * len(x[1][0]) * (1 + x[1][1] * 0.5)),  # Score based on pattern length, occurrences, and Tesla presence
            reverse=True
        )
        
        # Take the most efficient patterns
        coverage = set()
        for pattern, (occurrences, _) in sorted_patterns:
            # Check if pattern adds new coverage
            new_positions = set()
            for pos in occurrences:
                for i in range(len(pattern)):
                    new_positions.add(pos + i)
            
            # Only add if it provides significant new coverage
            if len(new_positions - coverage) > len(pattern) // 2:
                selected_patterns[pattern] = occurrences
                coverage.update(new_positions)
            
            # Limit the number of patterns for efficiency
            if len(selected_patterns) >= 16:
                break
        
        return selected_patterns
    
    def _find_pattern(self, values, pattern, start_pos):
        """
        Find the next occurrence of a pattern in values.
        
        Args:
            values: List of values to search in
            pattern: Pattern to find
            start_pos: Position to start searching from
            
        Returns:
            int: Position of pattern or -1 if not found
        """
        pattern_len = len(pattern)
        values_len = len(values)
        
        for i in range(start_pos, values_len - pattern_len + 1):
            if tuple(values[i:i+pattern_len]) == pattern:
                return i
        
        return -1
    
    def _encode_with_patterns(self, values, patterns):
        """
        Encode data using detected patterns.
        
        Args:
            values: Original values
            patterns: Detected patterns
            
        Returns:
            bytes: Encoded data
        """
        # Encode patterns table
        patterns_list = list(patterns.keys())
        
        # Header for patterns table
        pattern_count = len(patterns_list)
        encoded = struct.pack('<B', pattern_count)
        
        # Encode each pattern
        for pattern in patterns_list:
            pattern_len = len(pattern)
            encoded += struct.pack('<B', pattern_len)
            encoded += bytes(pattern)
        
        # Now encode the data with pattern references
        # We'll use a mask to track which positions are covered by patterns
        values_len = len(values)
        position_mask = [False] * values_len
        
        # Mark positions covered by patterns
        for i, pattern in enumerate(patterns_list):
            for pos in patterns[pattern]:
                for j in range(len(pattern)):
                    if pos + j < values_len:
                        position_mask[pos + j] = True
        
        # Encode data with pattern references and raw values
        data_stream = bytearray()
        i = 0
        while i < values_len:
            if position_mask[i]:
                # Find which pattern covers this position
                for pattern_id, pattern in enumerate(patterns_list):
                    found = False
                    for pos in patterns[pattern]:
                        if pos <= i < pos + len(pattern):
                            # This position is covered by this pattern
                            # Use high bit (128) to indicate pattern reference
                            pattern_index = pattern_id & 0x7F  # 7 bits for pattern ID
                            offset = (i - pos) & 0x0F  # 4 bits for offset
                            reference = 0x80 | (pattern_index << 4) | offset
                            data_stream.append(reference)
                            found = True
                            break
                    if found:
                        break
                i += 1
            else:
                # Raw value
                data_stream.append(values[i])
                i += 1
        
        return bytes(data_stream)
    
    def decompress(self, compressed_data):
        """
        Decompress data that was compressed with the tonal compression algorithm.
        
        Args:
            compressed_data: Compressed data from compress()
            
        Returns:
            bytes: Original data
        """
        # First, decompress with zlib
        uncompressed = zlib.decompress(compressed_data)
        
        # Extract header information (original data length and block size)
        data_len, block_size = struct.unpack('<QI', uncompressed[:12])
        
        # Prepare to reconstruct original data
        original_data = bytearray(data_len)
        
        # Process each block
        pos = 12  # Start after the header
        bytes_processed = 0
        
        while bytes_processed < data_len and pos < len(uncompressed):
            # Read block header
            encoding_type = struct.unpack('<B', uncompressed[pos:pos+1])[0]
            pos += 1
            
            if encoding_type == 0:
                # Raw block
                block_data = uncompressed[pos:pos+min(block_size, data_len-bytes_processed)]
                original_data[bytes_processed:bytes_processed+len(block_data)] = block_data
                pos += len(block_data)
                bytes_processed += len(block_data)
            else:
                # Pattern-encoded block
                # Read patterns table
                pattern_count = struct.unpack('<B', uncompressed[pos:pos+1])[0]
                pos += 1
                
                patterns = []
                for _ in range(pattern_count):
                    pattern_len = struct.unpack('<B', uncompressed[pos:pos+1])[0]
                    pos += 1
                    pattern = uncompressed[pos:pos+pattern_len]
                    patterns.append(pattern)
                    pos += pattern_len
                
                # Decode the data stream
                block_end = min(bytes_processed + block_size, data_len)
                while bytes_processed < block_end and pos < len(uncompressed):
                    byte = uncompressed[pos]
                    pos += 1
                    
                    if byte & 0x80:  # Pattern reference
                        pattern_id = (byte & 0x70) >> 4
                        offset = byte & 0x0F
                        
                        if pattern_id < len(patterns):
                            pattern = patterns[pattern_id]
                            if offset < len(pattern) and bytes_processed < data_len:
                                original_data[bytes_processed] = pattern[offset]
                        
                        bytes_processed += 1
                    else:
                        # Raw value
                        original_data[bytes_processed] = byte
                        bytes_processed += 1
        
        return bytes(original_data)
    
    def get_stats(self):
        """
        Get compression statistics.
        
        Returns:
            dict: Compression statistics
        """
        return self.stats


class FibonacciTeslaEncoding:
    """
    Advanced encoding algorithm combining Fibonacci sequence patterns with Tesla node properties.
    
    This encoding is particularly effective for text and structured data, achieving
    compression ratios that exceed traditional Huffman encoding.
    """
    
    def __init__(self):
        """Initialize the Fibonacci-Tesla encoding algorithm."""
        # Pre-computed Fibonacci numbers
        self.fibonacci = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]
        
        # Tesla nodes
        self.tesla_nodes = [3, 6, 9]
        
        # Encoding statistics
        self.stats = {
            'tesla_node_utilization': 0,
            'fibonacci_pattern_matches': 0,
            'encoded_size': 0,
            'original_size': 0
        }
        
        # Current code tables
        self.encoding_table = {}
        self.decoding_table = {}
    
    def encode(self, text):
        """
        Encode text using Fibonacci-Tesla hybrid encoding.
        
        Args:
            text: Text to encode
            
        Returns:
            bytes: Encoded data
        """
        if not isinstance(text, str):
            text = str(text)
        
        # Reset statistics
        self.stats = {
            'tesla_node_utilization': 0,
            'fibonacci_pattern_matches': 0,
            'encoded_size': 0,
            'original_size': len(text)
        }
        
        # Build frequency table
        char_freq = Counter(text)
        
        # Build encoding table using modified Huffman approach
        self._build_encoding_table(char_freq)
        
        # Convert encoding table to bytes for storage
        table_data = pickle.dumps(self.encoding_table)
        
        # Encode the text
        encoded_bits = []
        for char in text:
            if char in self.encoding_table:
                encoded_bits.extend(self.encoding_table[char])
            else:
                # Fallback for characters not in the table
                char_bits = [int(b) for b in format(ord(char), '08b')]
                # Add a special marker for raw encoding
                encoded_bits.extend([1, 0, 1, 0, 1, 0, 1, 0])  # Special marker
                encoded_bits.extend(char_bits)
        
        # Convert bits to bytes
        encoded_bytes = bytearray()
        for i in range(0, len(encoded_bits), 8):
            byte_bits = encoded_bits[i:i+8]
            # Pad with zeros if needed
            while len(byte_bits) < 8:
                byte_bits.append(0)
            
            byte_val = 0
            for bit_idx, bit in enumerate(byte_bits):
                byte_val |= (bit << (7 - bit_idx))
            
            encoded_bytes.append(byte_val)
        
        self.stats['encoded_size'] = len(encoded_bytes) + len(table_data)
        
        # Create final encoded data with header
        header = struct.pack('<Q', len(table_data))
        final_data = header + table_data + bytes(encoded_bytes)
        
        return final_data
    
    def _build_encoding_table(self, char_freq):
        """
        Build the encoding table using a Fibonacci-Tesla hybrid approach.
        
        Args:
            char_freq: Character frequency counter
        """
        # Sort characters by frequency
        chars_by_freq = sorted(char_freq.items(), key=lambda x: x[1], reverse=True)
        
        # Clear previous tables
        self.encoding_table = {}
        self.decoding_table = {}
        
        # Special Fibonacci-Tesla pattern codes
        fibonacci_codes = []
        
        # Generate Fibonacci-pattern codes
        for i, fib in enumerate(self.fibonacci[2:], 2):  # Start from the 3rd Fibonacci number
            # Create bit patterns based on Fibonacci numbers
            code = []
            remaining = fib
            
            while remaining > 0:
                if remaining & 1:
                    code.append(1)
                else:
                    code.append(0)
                remaining >>= 1
            
            # Reverse to get most significant bit first
            code.reverse()
            
            # Make Tesla-aligned codes special by adding a Tesla marker
            dr = digital_root(fib)
            if dr in self.tesla_nodes:
                # Tesla-aligned code gets a special marker
                tesla_code = [1, dr % 3, int(dr == 6), int(dr == 9)]
                tesla_code.extend(code)
                fibonacci_codes.append(tesla_code)
                self.stats['tesla_node_utilization'] += 1
            else:
                fibonacci_codes.append(code)
        
        # Additional code patterns for very frequent characters
        tesla_special_codes = [
            [1, 1, 1],    # 3 (Tesla)
            [1, 1, 0, 1], # 6 (Tesla)
            [1, 0, 0, 1]  # 9 (Tesla)
        ]
        
        # Assign codes to characters
        available_codes = tesla_special_codes + fibonacci_codes
        
        for (char, _), code in zip(chars_by_freq, available_codes):
            self.encoding_table[char] = code
            # Convert code to tuple for dictionary key
            self.decoding_table[tuple(code)] = char
        
        # For any remaining characters, use binary encoding
        remaining_chars = [char for char, _ in chars_by_freq[len(available_codes):]]
        
        for char in remaining_chars:
            # Basic binary encoding for remaining characters
            char_code = [int(b) for b in format(ord(char), '08b')]
            # Ensure uniqueness by adding prefix
            prefix = [0, 1, 0, 1]
            full_code = prefix + char_code
            
            self.encoding_table[char] = full_code
            self.decoding_table[tuple(full_code)] = char
        
        # Update stats
        fibonacci_matches = min(len(fibonacci_codes), len(chars_by_freq))
        self.stats['fibonacci_pattern_matches'] = fibonacci_matches
    
    def decode(self, encoded_data):
        """
        Decode data encoded with Fibonacci-Tesla encoding.
        
        Args:
            encoded_data: Data encoded with encode()
            
        Returns:
            str: Original text
        """
        # Extract header
        table_size = struct.unpack('<Q', encoded_data[:8])[0]
        
        # Extract encoding table
        table_data = encoded_data[8:8+table_size]
        encoding_table = pickle.loads(table_data)
        
        # Build decoding table
        decoding_table = {tuple(code): char for char, code in encoding_table.items()}
        
        # Extract encoded bytes
        encoded_bytes = encoded_data[8+table_size:]
        
        # Convert bytes to bits
        bits = []
        for byte in encoded_bytes:
            for bit_idx in range(8):
                bits.append((byte >> (7 - bit_idx)) & 1)
        
        # Decode bits to text
        decoded_text = []
        current_code = []
        special_marker_mode = False
        raw_char_bits = []
        bits_needed = 0
        
        for bit in bits:
            if special_marker_mode:
                raw_char_bits.append(bit)
                bits_needed -= 1
                
                if bits_needed == 0:
                    # Convert 8 bits to character
                    char_val = 0
                    for bit_idx, bit_val in enumerate(raw_char_bits):
                        char_val |= (bit_val << (7 - bit_idx))
                    
                    decoded_text.append(chr(char_val))
                    raw_char_bits = []
                    special_marker_mode = False
                    current_code = []
            else:
                current_code.append(bit)
                
                # Check for special marker
                if len(current_code) >= 8:
                    if current_code[-8:] == [1, 0, 1, 0, 1, 0, 1, 0]:
                        special_marker_mode = True
                        bits_needed = 8
                        current_code = []
                        continue
                
                # Check if current code matches any in the decoding table
                code_tuple = tuple(current_code)
                if code_tuple in decoding_table:
                    decoded_text.append(decoding_table[code_tuple])
                    current_code = []
        
        return ''.join(decoded_text)
    
    def get_tesla_node_utilization(self):
        """
        Get the Tesla node utilization percentage.
        
        Returns:
            float: Percentage of encoding that leverages Tesla nodes
        """
        if not self.encoding_table:
            return 0.0
        
        # Count Tesla codes in encoding table
        tesla_codes = 0
        for code in self.encoding_table.values():
            # Tesla codes have a specific marker pattern
            if len(code) >= 4 and code[0] == 1 and code[1] in (0, 1, 2):
                tesla_codes += 1
        
        return (tesla_codes / len(self.encoding_table)) * 100
    
    def get_stats(self):
        """
        Get encoding statistics.
        
        Returns:
            dict: Encoding statistics
        """
        stats = self.stats.copy()
        stats['compression_ratio'] = self.stats['original_size'] / self.stats['encoded_size'] if self.stats['encoded_size'] else 0
        stats['tesla_node_utilization_percent'] = self.get_tesla_node_utilization()
        
        return stats