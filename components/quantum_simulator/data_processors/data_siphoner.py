"""Data collection and processing system"""
import numpy as np
import logging

logger = logging.getLogger(__name__)

class DataSiphoner:
    def __init__(self):
        """Initialize the data siphoner with an empty data matrix."""
        self.data_matrix = None

    def compile_data(self, system_data):
        """
        Compile system data into a RGB matrix representation.
        
        Args:
            system_data (list): List of dictionaries with 'type', 'size', 'priority'.
        """
        try:
            self.data_matrix = np.zeros((100, 100, 3), dtype=np.float32)
            for idx in range(100 * 100):
                item = system_data[idx % len(system_data)]
                base_color = self._map_to_color(item['type'])
                saturation = min(item['size'] / 1000000, 1.0)
                brightness = min(item['priority'] / 10, 1.0)
                pixel_color = [c * saturation * brightness for c in base_color]
                i, j = idx // 100, idx % 100
                self.data_matrix[i, j] = pixel_color
        except Exception as e:
            logger.error(f"Error compiling data: {str(e)}")
            raise

    def _map_to_color(self, data_type):
        """Map data type to RGB color values."""
        return [1, 0, 0] if data_type == 'text' else [0, 0, 1] if data_type == 'image' else [0, 1, 0]

    def encode_to_audio(self):
        """Encode the data matrix into frequency-modulated audio."""
        try:
            if self.data_matrix is None:
                raise ValueError("No data to encode")
            
            duration = 0.01
            samplerate = 44100
            t = np.linspace(0, duration, int(samplerate * duration), endpoint=False)
            audio_data = []
            
            for i in range(100):
                for j in range(100):
                    pixel = self.data_matrix[i, j]
                    tone = self._generate_tone(pixel, t)
                    audio_data.extend(tone)
                    
            return np.array(audio_data), samplerate
        except Exception as e:
            logger.error(f"Error encoding to audio: {str(e)}")
            raise

    def _generate_tone(self, pixel, t):
        """Generate audio tone from pixel data."""
        freq_r, freq_g, freq_b = 1000, 2000, 3000
        return (pixel[0] * np.sin(2 * np.pi * freq_r * t) +
                pixel[1] * np.sin(2 * np.pi * freq_g * t) +
                pixel[2] * np.sin(2 * np.pi * freq_b * t))

    def decode_from_audio(self, audio_data, samplerate):
        """
        Decode audio data back into RGB matrix.
        
        Args:
            audio_data (np.ndarray): Audio signal data
            samplerate (int): Sample rate of the audio
        """
        try:
            duration = 0.01
            N = int(samplerate * duration)
            decoded_matrix = np.zeros((100, 100, 3), dtype=np.float32)
            
            freqs = np.fft.rfftfreq(N, d=1/samplerate)
            freq_r, freq_g, freq_b = 1000, 2000, 3000
            
            for i in range(100):
                for j in range(100):
                    segment = self._get_segment(audio_data, i, j, N)
                    if segment is not None:
                        decoded_matrix[i, j] = self._decode_segment(segment, N, freqs, [freq_r, freq_g, freq_b])
            
            return decoded_matrix
        except Exception as e:
            logger.error(f"Error decoding from audio: {str(e)}")
            raise

    def _get_segment(self, audio_data, i, j, N):
        """Extract segment from audio data."""
        start = (i * 100 + j) * N
        end = start + N
        return audio_data[start:end] if end <= len(audio_data) else None

    def _decode_segment(self, segment, N, freqs, frequencies):
        """Decode audio segment into RGB values."""
        fft_result = np.fft.rfft(segment)
        decoded = []
        for freq in frequencies:
            idx = np.argmin(np.abs(freqs - freq))
            decoded.append(2 * np.abs(fft_result[idx]) / N)
        return decoded
