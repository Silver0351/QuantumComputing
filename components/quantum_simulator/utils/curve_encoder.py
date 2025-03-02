"""Lissajous curve-based data encoding system"""
from typing import List, Union
import logging

logger = logging.getLogger(__name__)

def encode_instructions(data: str) -> List[Union[float, int]]:
    """
    Encode instructions into parameters for a Lissajous curve.

    Args:
        data (str): The instructions to encode.

    Returns:
        List[Union[float, int]]: A list containing [freq_ratio, phase, amplitude].

    Raises:
        ValueError: If the input data is empty.
    """
    try:
        if not data:
            raise ValueError("Input data cannot be empty.")

        # Calculate parameters based on data characteristics
        freq_ratio = len(data) / 1000.0
        ascii_sum = sum(ord(c) for c in data)
        phase = ascii_sum % 360
        amplitude = 1.0

        return [freq_ratio, phase, amplitude]
    except Exception as e:
        logger.error(f"Error encoding instructions: {str(e)}")
        raise
