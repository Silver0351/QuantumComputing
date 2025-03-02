"""Visual data encoding for quantum state representation"""
import numpy as np
from PIL import Image
import logging

logger = logging.getLogger(__name__)

# Define character sets
PYTHON_SYMBOLS = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
ENGLISH_LETTERS = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"
CHARACTER_SET = list(PYTHON_SYMBOLS + ENGLISH_LETTERS + DIGITS)

def _generate_color_palette():
    """Generate a color palette for character encoding"""
    palette = {}
    for idx, char in enumerate(CHARACTER_SET):
        hue = (idx * 360 / 78) % 360
        r = int(255 * abs(np.cos(np.radians(hue))))
        g = int(255 * abs(np.cos(np.radians(hue + 120))))
        b = int(255 * abs(np.cos(np.radians(hue + 240))))
        palette[char] = (r, g, b)
    return palette

COLOR_PALETTE = _generate_color_palette()

def encode_data_into_image(data: str, width: int, height: int, subdivision: int = 1) -> Image.Image:
    """
    Encode data into an image using color coding.
    
    Args:
        data: Data string to encode
        width: Base width of the image
        height: Base height of the image
        subdivision: Number of subpixels per pixel
    
    Returns:
        PIL.Image: Image with encoded data
    """
    try:
        total_width = width * subdivision
        total_height = height * subdivision
        total_pixels = total_width * total_height
        
        if len(data) > total_pixels:
            raise ValueError(f"Data length ({len(data)}) exceeds image capacity ({total_pixels})")
        
        img = Image.new('RGB', (total_width, total_height))
        pixels = img.load()
        data_idx = 0
        
        for i in range(height):
            for j in range(width):
                for si in range(subdivision):
                    for sj in range(subdivision):
                        if data_idx < len(data):
                            char = data[data_idx]
                            pixels[j * subdivision + sj, i * subdivision + si] = COLOR_PALETTE.get(char, (0, 0, 0))
                            data_idx += 1
                        else:
                            pixels[j * subdivision + sj, i * subdivision + si] = (0, 0, 0)
        
        return img
    
    except Exception as e:
        logger.error(f"Error encoding data into image: {str(e)}")
        raise
