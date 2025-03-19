import numpy as np
from scipy import signal
import sounddevice as sd
import soundfile as sf

class TonalCompressor:
    def __init__(self):
        self.sample_rate = 8000  # Lower sample rate for ESP32
        self.duration = 0.1  # Short duration for demonstration
        
    def encode_data(self, data):
        """Encode data into audio tones using amplitude and phase."""
        # Convert data to binary
        binary = ''.join(format(ord(c), '08b') for c in str(data))
        
        # Generate base frequencies for 0s and 1s
        freq_0 = 1000  # 1kHz for 0
        freq_1 = 2000  # 2kHz for 1
        
        t = np.linspace(0, self.duration, int(self.sample_rate * self.duration), False)
        encoded = np.zeros_like(t)
        
        # Generate tones for each bit
        for i, bit in enumerate(binary):
            freq = freq_1 if bit == '1' else freq_0
            encoded += np.sin(2 * np.pi * freq * t)
            
        return encoded, self.sample_rate
    
    def decode_data(self, audio_signal):
        """Decode audio tones back to data."""
        # Simple frequency detection using FFT
        freqs = np.fft.fftfreq(len(audio_signal), 1/self.sample_rate)
        fft = np.abs(np.fft.fft(audio_signal))
        
        # Detect dominant frequencies
        peaks = signal.find_peaks(fft, height=100)[0]
        decoded_bits = ''
        
        for peak in peaks:
            freq = abs(freqs[peak])
            bit = '1' if abs(freq - 2000) < 200 else '0'
            decoded_bits += bit
            
        # Convert bits back to ASCII
        decoded_text = ''
        for i in range(0, len(decoded_bits), 8):
            byte = decoded_bits[i:i+8]
            if len(byte) == 8:
                decoded_text += chr(int(byte, 2))
                
        return decoded_text

    def compress_file(self, input_text):
        """Compress text data using tonal encoding."""
        encoded_signal, _ = self.encode_data(input_text)
        
        # Calculate compression metrics
        original_size = len(input_text.encode('utf-8'))
        compressed_size = len(encoded_signal) * 4  # 4 bytes per float32
        
        metrics = {
            'original_size': original_size,
            'compressed_size': compressed_size,
            'compression_ratio': original_size / compressed_size if compressed_size > 0 else 0
        }
        
        return encoded_signal, metrics

    def decompress_file(self, encoded_signal):
        """Decompress tonal-encoded data back to text."""
        return self.decode_data(encoded_signal)

def demo():
    """Demonstration of the tonal compression system."""
    compressor = TonalCompressor()
    
    # Test data
    test_text = "Hello, this is a test of tonal compression!"
    print(f"Original text: {test_text}")
    
    # Compress
    encoded_signal, metrics = compressor.compress_file(test_text)
    print("\nCompression Metrics:")
    print(f"Original size: {metrics['original_size']} bytes")
    print(f"Compressed size: {metrics['compressed_size']} bytes")
    print(f"Compression ratio: {metrics['compression_ratio']:.2f}x")
    
    # Decompress
    decoded_text = compressor.decompress_file(encoded_signal)
    print(f"\nDecoded text: {decoded_text}")

if __name__ == "__main__":
    demo()
