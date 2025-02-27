from typing import Dict, List, Set, Tuple
from utils.babel_library_cache import BabelLibraryCache, ConceptNode
import re
import numpy as np
import json
import hashlib

class ConceptTransformer:
    def __init__(self):
        self.babel_cache = BabelLibraryCache()
        self.content_hash_map = {}  # Track content hashes to avoid duplicates

    def transform_concept(self, concept: Dict) -> ConceptNode:
        """Transform a concept dictionary into a ConceptNode"""
        # Generate content hash
        content_hash = self._generate_content_hash(concept['description'])

        # Check for duplicates
        if content_hash in self.content_hash_map:
            return self.content_hash_map[content_hash]

        # Extract keywords from description
        keywords = self._extract_keywords(concept['description'])

        # Extract mathematical framework
        math_framework = self._extract_math_framework(concept['description'])

        # Determine abstraction level
        abstraction_level = self._determine_abstraction_level(concept['description'])

        # Calculate 4D coordinates
        coords = self._calculate_4d_coordinates(concept['description'])

        # Create concept node
        node = ConceptNode(
            concept_id=f"{concept['name']}_{concept['file_title']}",
            name=concept['name'],
            keywords=keywords,
            related_concepts=set(),  # Will be updated later
            implementation_hash=content_hash,
            mathematical_framework=math_framework,
            abstraction_level=abstraction_level,
            dimensional_coordinates=coords,
            temporal_states=None  # Will be initialized when added to cache
        )

        # Store in hash map
        self.content_hash_map[content_hash] = node
        return node

    def _generate_content_hash(self, content: str) -> str:
        """Generate a unique hash for content"""
        return hashlib.sha256(content.encode()).hexdigest()

    def _extract_keywords(self, description: str) -> Set[str]:
        """Extract relevant keywords from concept description"""
        # Look for bold text as key concepts
        bold_patterns = re.findall(r'\*\*(.*?)\*\*', description)

        # Look for section headers
        headers = re.findall(r'##\s*(.*?)\n', description)

        # Combine and clean keywords
        keywords = set(bold_patterns + headers)
        return {k.strip().lower() for k in keywords if k.strip()}

    def _extract_math_framework(self, description: str) -> str:
        """Extract mathematical framework section"""
        math_section = re.search(r'## Mathematical Framework(.*?)##', description, re.DOTALL)
        return math_section.group(1).strip() if math_section else ""

    def _determine_abstraction_level(self, description: str) -> int:
        """Determine concept abstraction level based on content complexity"""
        # Count mathematical equations
        equation_count = len(re.findall(r'\$(.*?)\$', description))

        # Count code blocks
        code_block_count = len(re.findall(r'```python(.*?)```', description, re.DOTALL))

        # Calculate abstraction level (0-5)
        if equation_count > 10 and code_block_count > 2:
            return 5  # Most abstract/complex
        elif equation_count > 5 or code_block_count > 1:
            return 4
        elif equation_count > 0 or code_block_count > 0:
            return 3
        else:
            return 2  # More concrete concepts

    def _calculate_4d_coordinates(self, description: str) -> Tuple[float, float, float, float]:
        """Calculate 4D coordinates for concept positioning"""
        # Time-like dimension (w): based on complexity
        w = self._determine_abstraction_level(description) / 5.0

        # Spatial dimensions (x,y,z): based on content characteristics
        x = len(self._extract_keywords(description)) / 20.0
        y = len(description) / 5000.0  # Normalized by typical max length
        z = len(self._extract_math_framework(description)) / 1000.0

        return (w, x, y, z)


    def build_concept_relationships(self, concepts: List[Dict]):
        """Build relationships between concepts"""
        # Transform all concepts first
        nodes = [self.transform_concept(c) for c in concepts]

        # Start temporal engine
        self.babel_cache.start_temporal_engine()

        # Add to cache (this will initialize temporal states)
        for node in nodes:
            self.babel_cache.add_concept(node)

        # Update relationships based on keyword similarity
        for node in nodes:
            related = self.babel_cache.get_related_concepts(node.concept_id)
            node.related_concepts = {r[0] for r in related}

        return self.babel_cache

    def integrate_url_content(self, url: str, content: str):
        """Integrate content from URL into the concept network"""
        # Extract concepts from content
        extracted_concepts = self._extract_concepts_from_content(content)

        # Transform and add concepts
        for concept in extracted_concepts:
            transformed = self.transform_concept(concept)
            self.babel_cache.add_concept(transformed)

        # Store compressed content
        self.babel_cache.add_url_data(url, content)

    def _extract_concepts_from_content(self, content: str) -> List[Dict]:
        """Extract concepts from URL content"""
        concepts = []
        # Implement advanced concept extraction
        # This could include NLP processing, pattern matching, etc.
        return concepts

    def optimize_storage(self):
        """Optimize storage in the babel cache"""
        self.babel_cache.optimize_storage()