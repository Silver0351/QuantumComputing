"""Data serialization and communication module"""
import json
import logging
from typing import List, Any

logger = logging.getLogger(__name__)

def serialize_data(numbers: List[Any]) -> str:
    """Serialize a list of numbers into a JSON string."""
    try:
        return json.dumps(numbers)
    except Exception as e:
        logger.error(f"Error serializing data: {str(e)}")
        raise

def decode_serialized_data(json_data: str) -> List[Any]:
    """Decode serialized JSON data back to a list."""
    try:
        return json.loads(json_data)
    except Exception as e:
        logger.error(f"Error decoding data: {str(e)}")
        raise
