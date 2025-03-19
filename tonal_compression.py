from machine import I2S, Pin, I2C
from ssd1306 import SSD1306_I2C
import array
import math
from esp32_config import *

class TonalCompressor:
    def __init__(self):
        # Initialize I2S for audio
        self.i2s = I2S(
            I2S.NUM0,
            bck=Pin(I2S_SCK),
            ws=Pin(I2S_WS),
            sdin=Pin(I2S_SD),
            standard=I2S.PHILIPS,
            mode=I2S.MASTER_TX,
            dataformat=I2S.B16,
            samplerate=SAMPLE_RATE,
            channelformat=I2S.ONLY_LEFT
        )

        # Initialize display
        i2c = I2C(0, scl=Pin(DISPLAY_SCL), sda=Pin(DISPLAY_SDA))
        self.display = SSD1306_I2C(DISPLAY_WIDTH, DISPLAY_HEIGHT, i2c)
        self.display.fill(0)
        self.display.text("Tonal Compressor", 0, 0)
        self.display.show()

    def encode_data(self, data):
        """Encode data into audio tones using amplitude and phase."""
        # Convert data to binary
        binary = ''.join(format(ord(c), '08b') for c in str(data))

        # Create audio buffer
        samples = array.array('h')  # signed short array
        t = 0
        sample_count = int(SAMPLE_RATE * AUDIO_DURATION)

        # Generate samples
        for _ in range(sample_count):
            sample = 0
            for i, bit in enumerate(binary):
                freq = 2000 if bit == '1' else 1000  # 2kHz for 1, 1kHz for 0
                sample += int(32000 * math.sin(2 * math.pi * freq * t))
            t += 1.0 / SAMPLE_RATE
            samples.append(sample // len(binary))  # Normalize amplitude

        return samples

    def decode_data(self, audio_signal):
        """Basic decoding of audio tones back to data."""
        decoded_bits = ''
        chunk_size = int(SAMPLE_RATE * 0.01)  # 10ms chunks

        for i in range(0, len(audio_signal), chunk_size):
            chunk = audio_signal[i:i + chunk_size]
            # Basic zero-crossing rate for frequency detection
            crossings = sum(1 for j in range(1, len(chunk)) if chunk[j-1] * chunk[j] <= 0)
            freq = (crossings * SAMPLE_RATE) / (2 * len(chunk))

            # Classify as 0 or 1 based on frequency
            bit = '1' if abs(freq - 2000) < abs(freq - 1000) else '0'
            decoded_bits += bit

        # Convert bits back to text
        text = ''
        for i in range(0, len(decoded_bits), 8):
            byte = decoded_bits[i:i+8]
            if len(byte) == 8:
                text += chr(int(byte, 2))
        return text

    def compress_data(self, input_text):
        """Compress text data using tonal encoding."""
        self.display.fill(0)
        self.display.text("Compressing...", 0, 0)
        self.display.show()

        encoded_signal = self.encode_data(input_text)

        # Calculate metrics
        original_size = len(input_text.encode('utf-8'))
        compressed_size = len(encoded_signal) * 2  # 2 bytes per sample
        ratio = original_size / compressed_size if compressed_size > 0 else 0

        # Display metrics
        self.display.fill(0)
        self.display.text("Original: {}B".format(original_size), 0, 0)
        self.display.text("Compressed: {}B".format(compressed_size), 0, 16)
        self.display.text("Ratio: {:.2f}x".format(ratio), 0, 32)
        self.display.show()

        # Play the encoded signal
        self.i2s.write(encoded_signal)

        return encoded_signal

    def decompress_data(self, encoded_signal):
        """Decompress tonal-encoded data back to text."""
        self.display.fill(0)
        self.display.text("Decompressing...", 0, 0)
        self.display.show()

        text = self.decode_data(encoded_signal)

        self.display.fill(0)
        self.display.text("Decoded:", 0, 0)
        self.display.text(text[:16], 0, 16)  # Show first 16 chars
        self.display.show()

        return text

def demo():
    """Basic demonstration of the tonal compression system."""
    compressor = TonalCompressor()

    # Test data
    test_text = "Hello ESP32!"

    # Compress and decompress
    encoded = compressor.compress_data(test_text)
    decoded = compressor.decompress_data(encoded)

    print("Original:", test_text)
    print("Decoded:", decoded)

if __name__ == "__main__":
    demo()