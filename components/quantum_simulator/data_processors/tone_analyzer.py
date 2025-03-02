"""Tone analysis and fractal modification system"""
import logging
import numpy as np
from typing import Tuple, Any, Optional, Dict

logger = logging.getLogger(__name__)

class ToneAnalyzer:
    def __init__(self):
        """Initialize the tone analyzer."""
        self.current_fractal = None

    def analyze_tone(self, tone: np.ndarray) -> Tuple[float, float, float]:
        """Analyze tone parameters."""
        try:
            # Extract frequency using FFT
            fft_result = np.fft.fft(tone)
            freqs = np.fft.fftfreq(len(tone))
            peak_idx = np.argmax(np.abs(fft_result))
            
            frequency = abs(freqs[peak_idx])
            amplitude = np.max(np.abs(tone))
            phase = np.angle(fft_result[peak_idx])
            
            return frequency, amplitude, phase
        except Exception as e:
            logger.error(f"Error analyzing tone: {str(e)}")
            raise

    def modify_fractal(self, freq: float, amp: float, phase: float) -> Dict[str, float]:
        """Modify fractal based on tone parameters."""
        try:
            # Initialize fractal state if none exists
            if self.current_fractal is None:
                self.current_fractal = {
                    'scale': 1.0,
                    'rotation': 0.0,
                    'depth': 2.0
                }

            # Update fractal parameters
            self.current_fractal['scale'] = min(1.0, amp)
            self.current_fractal['rotation'] = phase
            self.current_fractal['depth'] = min(5.0, freq / 100.0)

            return self.current_fractal
        except Exception as e:
            logger.error(f"Error modifying fractal: {str(e)}")
            raise

    def map_sound_to_fractal(self, tone: np.ndarray) -> Optional[Dict[str, float]]:
        """Map sound characteristics to fractal modifications."""
        try:
            frequency, amplitude, phase = self.analyze_tone(tone)
            return self.modify_fractal(frequency, amplitude, phase)
        except Exception as e:
            logger.error(f"Error mapping sound to fractal: {str(e)}")
            raise
