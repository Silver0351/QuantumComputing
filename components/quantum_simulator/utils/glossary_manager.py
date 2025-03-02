"""Manages glossary data retrieval and caching"""
from typing import Dict, Optional
import os
import logging

logger = logging.getLogger(__name__)

class HashCache:
    def __init__(self, video_file):
        """Initialize cache with mock data for testing."""
        self.data = {"key1": "value1", "key2": "value2"}

    def get_data(self, query_hash):
        return self.data.get(query_hash, None)

class GlossaryManager:
    def __init__(self):
        self.glossaries: Dict[str, HashCache] = {}

    def load_glossary(self, version: str) -> 'HashCache':
        """Load a specific version of the glossary."""
        try:
            if version not in self.glossaries:
                video_file = f"glossary_{version}.mp4"
                if not os.path.exists(video_file):
                    logger.warning(f"{video_file} not found. Using mock data.")
                self.glossaries[version] = HashCache(video_file)
            return self.glossaries[version]
        except Exception as e:
            logger.error(f"Failed to load glossary: {str(e)}")
            raise

    def get_data(self, operation_type: str, query_hash: str) -> Optional[str]:
        """Retrieve data for a specific operation type and query."""
        try:
            version = self.select_glossary_for_operation(operation_type)
            glossary = self.load_glossary(version)
            return glossary.get_data(query_hash)
        except Exception as e:
            logger.error(f"Failed to get glossary data: {str(e)}")
            return None

    def select_glossary_for_operation(self, operation_type: str) -> str:
        """Select appropriate glossary version based on operation type."""
        if operation_type == 'probabilistic':
            return "2.1"
        elif operation_type == 'permutation':
            return "3.0"
        return "1.0"
