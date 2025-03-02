"""Steganography system with error detection capabilities"""
import json
import logging
from hashlib import md5
from typing import List

logger = logging.getLogger(__name__)

def encode_data_to_numbers(data: str) -> List[float]:
    """Convert string data to numeric representation."""
    try:
        return [float(ord(c)) for c in data]
    except Exception as e:
        logger.error(f"Error encoding data to numbers: {str(e)}")
        raise

def decode_numbers_to_data(numbers: List[float]) -> str:
    """Convert numeric data back to string."""
    try:
        return ''.join(chr(int(n)) for n in numbers)
    except Exception as e:
        logger.error(f"Error decoding numbers to data: {str(e)}")
        raise

def encode_with_steganography_and_error_detection(data: str) -> str:
    """
    Encode data with steganography and error detection.
    
    Args:
        data: Input string to encode
        
    Returns:
        JSON string containing encoded and embedded data
    """
    try:
        numbers = encode_data_to_numbers(data)
        encoded_with_checksum = []

        # Add checksums for error detection
        for i in range(0, len(numbers), 3):
            chunk = numbers[i:i+3]
            checksum = int(md5(json.dumps(chunk).encode()).hexdigest(), 16) % 1000
            encoded_with_checksum.extend(chunk + [checksum])

        # Embed into cover data
        cover_data = [0.0] * (len(encoded_with_checksum) * 2)
        for i, num in enumerate(encoded_with_checksum):
            cover_data[i * 2] = num

        return json.dumps(cover_data)
    except Exception as e:
        logger.error(f"Error encoding with steganography: {str(e)}")
        raise

def decode_with_error_detection(encoded_data: str) -> str:
    """
    Decode and verify data integrity.
    
    Args:
        encoded_data: JSON string containing encoded data
        
    Returns:
        Decoded original string
    """
    try:
        cover_data = json.loads(encoded_data)
        extracted_numbers = [cover_data[i] for i in range(0, len(cover_data), 2)]
        decoded = []

        # Process and verify chunks
        for i in range(0, len(extracted_numbers), 4):
            if i + 3 < len(extracted_numbers):
                chunk = extracted_numbers[i:i+3]
                checksum = extracted_numbers[i+3]
                expected_checksum = int(md5(json.dumps(chunk).encode()).hexdigest(), 16) % 1000

                if checksum == expected_checksum:
                    decoded.extend(chunk)
                else:
                    logger.warning(f"Checksum mismatch at index {i}")

        return decode_numbers_to_data(decoded)
    except Exception as e:
        logger.error(f"Error decoding data: {str(e)}")
        raise
