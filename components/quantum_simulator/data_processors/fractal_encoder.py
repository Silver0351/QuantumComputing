"""Fractal-based pattern encoding system"""
import numpy as np
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class FractalPatternEncoder:
    def __init__(self):
        """Initialize the fractal pattern encoder."""
        self.pattern = None

    def generate_pattern(self) -> np.ndarray:
        """Generate a 2D grid of iteration counts for the Mandelbrot set."""
        try:
            max_iter = 100
            x = np.linspace(-2, 2, 100)
            y = np.linspace(-2, 2, 100)
            fractal = np.zeros((100, 100), dtype=int)
            
            for i in range(100):
                for j in range(100):
                    c = complex(x[j], y[i])
                    z = 0
                    for n in range(max_iter):
                        if abs(z) > 2:
                            fractal[i, j] = n
                            break
                        z = z**2 + c
                    else:
                        fractal[i, j] = max_iter
            
            self.pattern = fractal
            return fractal
        except Exception as e:
            logger.error(f"Error generating fractal pattern: {str(e)}")
            raise

    def encode_data(self, data: bytes) -> Optional[np.ndarray]:
        """Encode binary data into the fractal pattern."""
        try:
            if self.pattern is None:
                self.generate_pattern()

            if not isinstance(self.pattern, np.ndarray):
                raise ValueError("Pattern not properly initialized")

            binary_data = ''.join(format(byte, '08b') for byte in data)
            idx = 0
            encoded = self.pattern.copy()

            for i in range(encoded.shape[0]):
                for j in range(encoded.shape[1]):
                    if idx < len(binary_data):
                        bit = binary_data[idx]
                        count = encoded[i, j]
                        if bit == '1' and count % 2 == 0:
                            encoded[i, j] = min(count + 1, 100)
                        elif bit == '0' and count % 2 == 1:
                            encoded[i, j] = max(count - 1, 0)
                        idx += 1
                    else:
                        break
                if idx >= len(binary_data):
                    break

            return encoded
        except Exception as e:
            logger.error(f"Error encoding data into fractal: {str(e)}")
            raise
