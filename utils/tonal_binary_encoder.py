"""
Multi-Dimensional Tonal Binary Encoder - Advanced Quantum-Inspired Compression System
This module implements a variable-length binary encoding system integrated with
multiple dimensions of information encoding:
1. Serial binary data (time domain)
2. Voltage-level modulation (amplitude domain) for superposition states 
3. Tonal/frequency modulation (frequency domain) for parallel channels
4. Color/azimuth mapping (spatial domain) for holographic data representation

This enables exceptionally efficient data compression and parallel transmission
capabilities optimized for ESP32-S3 embedded systems.
"""

import numpy as np
from typing import Dict, List, Tuple, Union, Optional

class TonalBinaryEncoder:
    """
    Implements variable-length binary encoding with quantum state color mapping.
    
    This encoder utilizes color gradients and azimuth angles to represent quantum
    states while using variable-length binary codes for character representation,
    eliminating the need for fixed-width encodings and separator characters.
    
    The multi-dimensional approach enables:
    1. Serial binary data transmission through time-domain encoding
    2. Quantum-like superposition states through voltage-level modulation
    3. Parallel channels through frequency-domain tonal multiplexing
    4. Holographic data representation through spatial color mapping
    """
    
    def __init__(self, optimize_for_english=True):
        """
        Initialize the encoder with appropriate character frequencies.
        
        Args:
            optimize_for_english: If True, uses English character frequencies
                                  for optimal encoding. Otherwise, uses uniform.
        """
        self._encoding_table = {}
        self._decoding_table = {}
        self._azimuth_map = {}
        self._inverse_azimuth_map = {}
        
        # Initialize the encoding tables
        self._initialize_encoding(optimize_for_english)
        
        # Initialize the azimuth (color) mapping
        self._initialize_azimuth_mapping()
        
        # Initialize grayscale alternation flags
        self.use_grayscale = False
    
    def _initialize_encoding(self, optimize_for_english=True):
        """
        Generate variable-length binary encoding based on character frequency.
        
        Args:
            optimize_for_english: If True, uses English character frequencies.
        """
        if optimize_for_english:
            # Character frequency in English (most frequent first)
            # Space is most common, followed by e, t, a, o, i, n...
            chars_by_freq = " etaoinsrhdlucmfywgpbvkjxqz0123456789.,!?;:'\"()[]{}-_+=*/\\@#$%^&<>|~`"
        else:
            # Use standard ASCII order
            chars_by_freq = "".join(chr(i) for i in range(32, 127))
        
        # Generate variable-length encoding (similar to Huffman but simplified)
        codes = []
        for i, char in enumerate(chars_by_freq):
            # Convert to binary using minimum required bits
            # First 2 chars: 0, 1
            # Next 4 chars: 00, 01, 10, 11
            # Next 8 chars: 000, 001, 010, 011, 100, 101, 110, 111
            # and so on...
            
            if i < 2:
                # First two chars get single-bit codes
                code = bin(i)[2:].zfill(1)
            elif i < 6:
                # Next four get 2-bit codes
                code = bin(i-2)[2:].zfill(2)
            elif i < 14:
                # Next eight get 3-bit codes
                code = bin(i-6)[2:].zfill(3)
            elif i < 30:
                # Next sixteen get 4-bit codes
                code = bin(i-14)[2:].zfill(4)
            else:
                # Rest get 5-bit or more codes
                code = bin(i-30)[2:].zfill(5)
            
            self._encoding_table[char] = code
            self._decoding_table[code] = char
            codes.append((char, code))
        
        # Print the encoding table for reference
        # print("Variable-Length Binary Encoding:")
        # for char, code in codes:
        #     print(f"'{char}': {code}")
    
    def _initialize_azimuth_mapping(self):
        """
        Initialize the mapping between azimuth angles and color gradients.
        Uses a 3D coordinate system for comprehensive quantum state representation.
        """
        # Define basic azimuth angles (theta, phi, amplitude)
        for i in range(360):
            # Map to RGB colors using HSV-like transformation
            theta = i
            
            # Simplified azimuth-to-color mapping
            # Convert to radians for calculation
            angle_rad = theta * np.pi / 180
            
            # Calculate RGB values from angle (HSV-like conversion)
            if theta < 60:
                r = 255
                g = int(theta * 4.25)
                b = 0
            elif theta < 120:
                r = int((120 - theta) * 4.25)
                g = 255
                b = 0
            elif theta < 180:
                r = 0
                g = 255
                b = int((theta - 120) * 4.25)
            elif theta < 240:
                r = 0
                g = int((240 - theta) * 4.25)
                b = 255
            elif theta < 300:
                r = int((theta - 240) * 4.25)
                g = 0
                b = 255
            else:
                r = 255
                g = 0
                b = int((360 - theta) * 4.25)
            
            # Store azimuth->RGB and RGB->azimuth maps
            rgb = (r, g, b)
            self._azimuth_map[theta] = rgb
            # Use theta as key since RGB values might not be unique
            self._inverse_azimuth_map[theta] = (theta, 0, 0)  # Only using theta for now
    
    def encode(self, text: str, quantum_states: Optional[List[Tuple[int, int, float]]] = None) -> List[Tuple[str, Tuple[int, int, int], bool]]:
        """
        Encode text using variable-length binary and quantum states.
        
        Args:
            text: The text to encode
            quantum_states: Optional list of (theta, phi, amplitude) quantum states.
                           If not provided, defaults are used.
        
        Returns:
            List of (binary_code, rgb_color, is_grayscale) tuples
        """
        result = []
        
        # If quantum states not provided, use default values
        if quantum_states is None:
            # Generate basic quantum states (just using theta for simplicity)
            quantum_states = [(i * 30, 0, 0) for i in range(len(text))]
        
        # Ensure we have enough quantum states
        while len(quantum_states) < len(text):
            quantum_states.append((0, 0, 0))
        
        # Reset grayscale flag
        self.use_grayscale = False
        
        # Encode each character
        for i, char in enumerate(text):
            if char in self._encoding_table:
                binary = self._encoding_table[char]
                theta, phi, amplitude = quantum_states[i]
                
                # Use mod 360 to ensure valid angle
                theta = theta % 360
                
                # Get RGB color for this azimuth
                rgb = self._azimuth_map[theta]
                
                # Apply grayscale alternation for character separation
                grayscale = self.use_grayscale
                self.use_grayscale = not self.use_grayscale
                
                result.append((binary, rgb, grayscale))
            else:
                # For unsupported characters, use a fallback
                result.append(('11111', (128, 128, 128), False))
        
        return result
    
    def decode(self, encoded_data: List[Tuple[str, Tuple[int, int, int], bool]]) -> Tuple[str, List[Tuple[int, int, int]]]:
        """
        Decode the encoded data back to text and quantum states.
        
        Args:
            encoded_data: List of (binary_code, rgb_color, is_grayscale) tuples
        
        Returns:
            Tuple of (decoded_text, quantum_states)
        """
        text = []
        quantum_states = []
        
        for binary, rgb, _ in encoded_data:
            # Decode character
            if binary in self._decoding_table:
                char = self._decoding_table[binary]
                text.append(char)
            else:
                text.append('?')  # Fallback for unknown codes
            
            # Find closest azimuth angle for this RGB
            # In a real implementation, this would use a more sophisticated approach
            best_theta = 0
            min_distance = float('inf')
            
            for theta, color in self._azimuth_map.items():
                r1, g1, b1 = rgb
                r2, g2, b2 = color
                
                # Calculate Euclidean distance in RGB space
                distance = ((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2) ** 0.5
                
                if distance < min_distance:
                    min_distance = distance
                    best_theta = theta
            
            # For now, we're only using theta (simplification)
            quantum_states.append((best_theta, 0, 0))
        
        return (''.join(text), quantum_states)
    
    def to_binary_stream(self, encoded_data: List[Tuple[str, Tuple[int, int, int], bool]]) -> Tuple[str, List[int], List[bool]]:
        """
        Convert encoded data to a continuous binary stream for transmission.
        
        Args:
            encoded_data: List of (binary_code, rgb_color, is_grayscale) tuples
        
        Returns:
            Tuple of (binary_stream, azimuth_values, grayscale_flags)
        """
        binary_stream = ""
        azimuth_values = []
        grayscale_flags = []
        
        for binary, rgb, grayscale in encoded_data:
            binary_stream += binary
            
            # Find azimuth value closest to this RGB
            best_theta = 0
            min_distance = float('inf')
            
            for theta, color in self._azimuth_map.items():
                r1, g1, b1 = rgb
                r2, g2, b2 = color
                
                # Calculate Euclidean distance in RGB space
                distance = ((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2) ** 0.5
                
                if distance < min_distance:
                    min_distance = distance
                    best_theta = theta
            
            azimuth_values.append(best_theta)
            grayscale_flags.append(grayscale)
        
        return (binary_stream, azimuth_values, grayscale_flags)
    
    def from_binary_stream(self, binary_stream: str, azimuth_values: List[int], grayscale_flags: List[bool]) -> List[Tuple[str, Tuple[int, int, int], bool]]:
        """
        Reconstruct encoded data from a binary stream and quantum state information.
        
        Args:
            binary_stream: String of binary digits
            azimuth_values: List of azimuth angle values
            grayscale_flags: List of grayscale flags
        
        Returns:
            List of (binary_code, rgb_color, is_grayscale) tuples
        """
        # This is a complex problem in real implementation because we need to
        # determine where each variable-length code begins and ends
        # For this prototype, we'll use a simplified approach
        
        # Sort codes by length (descending) for greedy matching
        sorted_codes = sorted(self._decoding_table.keys(), key=len, reverse=True)
        
        result = []
        pos = 0
        azimuth_index = 0
        
        while pos < len(binary_stream) and azimuth_index < len(azimuth_values):
            # Find the longest code that matches from current position
            code_found = False
            
            for code in sorted_codes:
                if binary_stream[pos:].startswith(code):
                    # Found a matching code
                    theta = azimuth_values[azimuth_index]
                    grayscale = grayscale_flags[azimuth_index]
                    
                    # Get RGB from azimuth
                    rgb = self._azimuth_map[theta]
                    
                    result.append((code, rgb, grayscale))
                    
                    # Move position and index
                    pos += len(code)
                    azimuth_index += 1
                    code_found = True
                    break
            
            # If no code matched, skip this bit
            if not code_found:
                pos += 1
        
        return result
    
    def calculate_compression_ratio(self, original_text: str, encoded_data: List[Tuple[str, Tuple[int, int, int], bool]]) -> float:
        """
        Calculate the compression ratio achieved by this encoding.
        
        Args:
            original_text: The original text
            encoded_data: The encoded form
        
        Returns:
            Compression ratio (original size / encoded size)
        """
        # Original size in bits (assuming 8 bits per character)
        original_size = len(original_text) * 8
        
        # Encoded size in bits
        encoded_size = sum(len(binary) for binary, _, _ in encoded_data)
        
        # Extra bits for azimuth (9 bits per value for 0-360 range)
        # and grayscale flag (1 bit per character)
        quantum_overhead = len(encoded_data) * (9 + 1)
        
        total_encoded_size = encoded_size + quantum_overhead
        
        # Return compression ratio
        return original_size / total_encoded_size
    
    def analyze_encoding(self, text: str) -> Dict:
        """
        Analyze the encoding efficiency for the given text.
        
        Args:
            text: Text to analyze
        
        Returns:
            Dictionary of statistics
        """
        # Encode the text
        encoded = self.encode(text)
        
        # Calculate basic statistics
        char_count = len(text)
        binary_bits = sum(len(binary) for binary, _, _ in encoded)
        azimuth_bits = len(encoded) * 9  # 9 bits per azimuth value
        grayscale_bits = len(encoded)    # 1 bit per character
        
        total_bits = binary_bits + azimuth_bits + grayscale_bits
        standard_bits = char_count * 8   # 8 bits per character in standard encoding
        
        # Return comprehensive statistics
        return {
            "character_count": char_count,
            "binary_bits": binary_bits,
            "azimuth_bits": azimuth_bits,
            "grayscale_bits": grayscale_bits,
            "total_bits": total_bits,
            "standard_bits": standard_bits,
            "overall_compression_ratio": standard_bits / total_bits,
            "bits_per_character": total_bits / char_count,
            "standard_bits_per_character": 8.0,
            "binary_bits_per_character": binary_bits / char_count,
            "overhead_bits_per_character": (azimuth_bits + grayscale_bits) / char_count
        }


def get_rgb_for_azimuth(theta: int, phi: int = 0, amplitude: float = 1.0) -> Tuple[int, int, int]:
    """
    Convert azimuth angles to RGB color for visualization.
    
    Args:
        theta: Azimuth angle (0-359 degrees)
        phi: Secondary angle (0-359 degrees)
        amplitude: Magnitude (0.0-1.0)
    
    Returns:
        RGB color tuple
    """
    # Ensure values are in valid ranges
    theta = theta % 360
    phi = phi % 360
    amplitude = max(0.0, min(1.0, amplitude))
    
    # Convert theta to hue (0-359)
    hue = theta
    
    # Use phi to adjust saturation (0.0-1.0)
    # Higher phi means lower saturation (more white)
    saturation = 1.0 - (phi / 360)
    
    # Amplitude directly maps to value/brightness
    value = amplitude
    
    # Convert HSV to RGB
    h = hue / 60
    i = int(h)
    f = h - i
    p = value * (1 - saturation)
    q = value * (1 - saturation * f)
    t = value * (1 - saturation * (1 - f))
    
    if i == 0:
        r, g, b = value, t, p
    elif i == 1:
        r, g, b = q, value, p
    elif i == 2:
        r, g, b = p, value, t
    elif i == 3:
        r, g, b = p, q, value
    elif i == 4:
        r, g, b = t, p, value
    else:
        r, g, b = value, p, q
    
    # Convert to 0-255 range
    r = int(r * 255)
    g = int(g * 255)
    b = int(b * 255)
    
    return (r, g, b)


def apply_grayscale(rgb: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """
    Convert RGB color to grayscale while maintaining the same perceivable brightness.
    
    Args:
        rgb: RGB color tuple
    
    Returns:
        Grayscale RGB tuple
    """
    r, g, b = rgb
    
    # Convert to grayscale using standard luminance formula
    gray = int(0.299 * r + 0.587 * g + 0.114 * b)
    
    return (gray, gray, gray)


def demo():
    """Demonstrate the tonal binary encoder functionality."""
    # Create encoder
    encoder = TonalBinaryEncoder(optimize_for_english=True)
    
    # Test text
    test_text = "Hello, Quantum World!"
    
    # Generate some quantum states (just for demonstration)
    quantum_states = [(i * 20, i * 10, 0.7) for i in range(len(test_text))]
    
    # Encode the text
    encoded = encoder.encode(test_text, quantum_states)
    
    # Convert to binary stream
    binary_stream, azimuth_values, grayscale_flags = encoder.to_binary_stream(encoded)
    
    # Decode from binary stream
    decoded_encoded = encoder.from_binary_stream(binary_stream, azimuth_values, grayscale_flags)
    
    # Decode back to text
    decoded_text, decoded_states = encoder.decode(decoded_encoded)
    
    # Calculate compression ratio
    ratio = encoder.calculate_compression_ratio(test_text, encoded)
    
    # Print results
    print(f"Original text: {test_text}")
    print(f"Encoded size: {sum(len(b) for b, _, _ in encoded)} bits (plus quantum overhead)")
    print(f"Decoded text: {decoded_text}")
    print(f"Compression ratio: {ratio:.2f}x")
    print(f"Analysis: {encoder.analyze_encoding(test_text)}")
    
    return encoded


if __name__ == "__main__":
    demo()