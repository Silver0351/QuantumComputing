"""Audio processing and unpacking for quantum data analysis"""
import numpy as np
from pydub import AudioSegment
from scipy.signal import find_peaks
import logging

logger = logging.getLogger(__name__)

class AudioUnpacker:
    def __init__(self, sample_rate=192000, num_bands=40):
        """
        Initialize the AudioUnpacker with sample rate and number of frequency bands.

        Args:
            sample_rate: Sample rate of the audio in Hz (default: 192000 Hz).
            num_bands: Number of frequency bands to divide the spectrum into (default: 40).
        """
        self.sample_rate = sample_rate
        self.num_bands = num_bands
        self.band_width = (sample_rate / 2) / num_bands

    def decode(self, audio_segment: AudioSegment) -> str:
        """
        Decode an audio segment into a text instruction.

        Args:
            audio_segment: AudioSegment object to decode.
        Returns:
            str: Decoded text instruction or 'NOOP' if no instruction is found.
        """
        try:
            # Ensure mono audio
            if audio_segment.channels > 1:
                audio_segment = audio_segment.set_channels(1)

            # Convert to numpy array
            samples = np.array(audio_segment.get_array_of_samples(), dtype=np.float32)
            samples /= audio_segment.max_possible_amplitude

            # Compute FFT
            spectrum = np.abs(np.fft.rfft(samples))
            freqs = np.fft.rfftfreq(len(samples), d=1.0 / self.sample_rate)

            # Detect peaks above a threshold
            peaks, _ = find_peaks(spectrum, height=0.1)
            band_indices = (freqs[peaks] / self.band_width).astype(int)

            # Create a bit vector
            bits = np.zeros(self.num_bands, dtype=int)
            for idx in band_indices:
                if idx < self.num_bands:
                    bits[idx] = 1

            # Pack bits into bytes
            byte_data = np.packbits(bits, bitorder='big')
            instruction = byte_data.tobytes().decode('utf-8', errors='ignore').strip()

            return instruction if instruction else "NOOP"

        except Exception as e:
            logger.error(f"Error decoding audio segment: {str(e)}")
            return "NOOP"
