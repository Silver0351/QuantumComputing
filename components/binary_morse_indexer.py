"""
Binary/Morse Indexer - System for rapid traversal and pattern recognition in the citation network

This module provides encoding and decoding functions that convert citation structures into
binary and Morse-like representations, enabling rapid pattern matching, efficient caching,
and accelerated traversal of the citation network.
"""

import os
import json
import time
import hashlib
import binascii
import numpy as np
import streamlit as st

# Import citation network
from components.citation_network import get_citation_network

class BinaryMorseIndex:
    """
    System for encoding citation relationships in binary/morse pattern formats
    
    This class creates efficient binary and Morse-like encodings of citation patterns
    that can be rapidly traversed and matched, providing a high-performance indexing
    layer on top of the citation network.
    """
    
    def __init__(self):
        """Initialize a new binary/morse indexer"""
        # Get citation network
        self.network = get_citation_network()
        
        # Initialize index structures
        self.binary_patterns = {}  # component -> binary pattern
        self.morse_patterns = {}   # component -> morse pattern
        self.pattern_index = {}    # pattern -> components
        
        # Pattern cache for rapid lookup
        self.pattern_cache = {}
        
        # Translation dictionaries
        self.citation_type_bits = {
            "mathematical": "00",
            "theoretical": "01",
            "notational": "10",
            "conceptual": "11"
        }
        
        self.citation_type_morse = {
            "mathematical": "..",
            "theoretical": ".-",
            "notational": "-.",
            "conceptual": "--"
        }
        
        # Load or build the index
        self.load_index()
    
    def build_index(self):
        """Build the binary/morse index from the citation network"""
        # Clear existing indices
        self.binary_patterns = {}
        self.morse_patterns = {}
        self.pattern_index = {}
        
        # Get all components
        components = list(self.network.components)
        
        # Build patterns for each component
        for component in components:
            # Get citations for this component (both as source and target)
            citations = self.network.get_citations_for_component(component)
            
            # Skip if no citations
            if not citations:
                continue
            
            # Create binary and morse patterns
            binary_pattern = self._create_binary_pattern(component, citations)
            morse_pattern = self._create_morse_pattern(component, citations)
            
            # Store patterns
            self.binary_patterns[component] = binary_pattern
            self.morse_patterns[component] = morse_pattern
            
            # Add to reverse index
            if binary_pattern not in self.pattern_index:
                self.pattern_index[binary_pattern] = []
            self.pattern_index[binary_pattern].append(component)
        
        # Save index
        self.save_index()
    
    def _create_binary_pattern(self, component, citations):
        """
        Create a binary pattern for a component based on its citations
        
        Args:
            component: Component name
            citations: List of citations involving the component
            
        Returns:
            pattern: Binary pattern string
        """
        # Start with component hash
        component_hash = hashlib.md5(component.encode()).hexdigest()[:8]
        component_bits = bin(int(component_hash, 16))[2:].zfill(32)
        
        # Add citation patterns
        citation_bits = ""
        
        # Process outgoing citations (as source)
        outgoing = [c for c in citations if c.source == component]
        outgoing_bits = ""
        for citation in outgoing:
            # Encode citation type
            type_bits = self.citation_type_bits[citation.citation_type]
            # Encode target hash (first 16 bits)
            target_hash = hashlib.md5(citation.target.encode()).hexdigest()[:4]
            target_bits = bin(int(target_hash, 16))[2:].zfill(16)
            # Combine
            outgoing_bits += type_bits + target_bits
        
        # Process incoming citations (as target)
        incoming = [c for c in citations if c.target == component]
        incoming_bits = ""
        for citation in incoming:
            # Encode citation type
            type_bits = self.citation_type_bits[citation.citation_type]
            # Encode source hash (first 16 bits)
            source_hash = hashlib.md5(citation.source.encode()).hexdigest()[:4]
            source_bits = bin(int(source_hash, 16))[2:].zfill(16)
            # Combine
            incoming_bits += type_bits + source_bits
        
        # Create metadata bits
        metadata_bits = bin(len(outgoing))[2:].zfill(8) + bin(len(incoming))[2:].zfill(8)
        
        # Combine all patterns
        pattern = component_bits + metadata_bits + outgoing_bits + incoming_bits
        
        # Final hash for fixed-length pattern
        final_hash = hashlib.md5(pattern.encode()).hexdigest()[:16]
        
        return final_hash
    
    def _create_morse_pattern(self, component, citations):
        """
        Create a Morse-like pattern for a component based on its citations
        
        Args:
            component: Component name
            citations: List of citations involving the component
            
        Returns:
            pattern: Morse-like pattern string
        """
        # Count citation types
        citation_counts = {
            "mathematical": 0,
            "theoretical": 0,
            "notational": 0,
            "conceptual": 0
        }
        
        for citation in citations:
            citation_counts[citation.citation_type] += 1
        
        # Create morse pattern from citation type counts
        morse_pattern = ""
        for citation_type, count in citation_counts.items():
            if count > 0:
                # Repeat the morse code for the citation type based on count (max 3 times)
                repetitions = min(count, 3)
                morse_pattern += self.citation_type_morse[citation_type] * repetitions
        
        # Add separator
        morse_pattern += "/"
        
        # Add outgoing/incoming ratio pattern
        outgoing = len([c for c in citations if c.source == component])
        incoming = len([c for c in citations if c.target == component])
        
        if outgoing > incoming:
            morse_pattern += ".-.-"  # More outgoing
        elif incoming > outgoing:
            morse_pattern += "-.--"  # More incoming
        else:
            morse_pattern += ".-.."  # Balanced
        
        return morse_pattern
    
    def search_by_pattern(self, pattern_fragment, pattern_type="binary"):
        """
        Search for components matching a pattern fragment
        
        Args:
            pattern_fragment: Fragment of a binary or morse pattern
            pattern_type: Type of pattern ("binary" or "morse")
            
        Returns:
            matches: List of matching components
        """
        # Check cache first
        cache_key = f"{pattern_type}:{pattern_fragment}"
        if cache_key in self.pattern_cache:
            return self.pattern_cache[cache_key]
        
        matches = []
        
        if pattern_type == "binary":
            # Search binary patterns
            for component, pattern in self.binary_patterns.items():
                if pattern_fragment in pattern:
                    matches.append(component)
        else:
            # Search morse patterns
            for component, pattern in self.morse_patterns.items():
                if pattern_fragment in pattern:
                    matches.append(component)
        
        # Cache result
        self.pattern_cache[cache_key] = matches
        
        return matches
    
    def get_pattern_similarities(self, component):
        """
        Find components with similar patterns to the given component
        
        Args:
            component: Component name
            
        Returns:
            similarities: List of similar components with similarity scores
        """
        if component not in self.binary_patterns:
            return []
        
        target_binary = self.binary_patterns[component]
        target_morse = self.morse_patterns[component]
        
        similarities = []
        
        for other_component, binary_pattern in self.binary_patterns.items():
            if other_component == component:
                continue
            
            # Calculate binary similarity (Hamming distance)
            binary_similarity = self._calculate_binary_similarity(target_binary, binary_pattern)
            
            # Calculate morse similarity
            morse_pattern = self.morse_patterns[other_component]
            morse_similarity = self._calculate_morse_similarity(target_morse, morse_pattern)
            
            # Combined similarity score (weighted)
            combined_score = (binary_similarity * 0.7) + (morse_similarity * 0.3)
            
            similarities.append({
                "component": other_component,
                "binary_similarity": binary_similarity,
                "morse_similarity": morse_similarity,
                "combined_score": combined_score
            })
        
        # Sort by combined score (descending)
        similarities.sort(key=lambda x: x["combined_score"], reverse=True)
        
        return similarities
    
    def _calculate_binary_similarity(self, pattern1, pattern2):
        """
        Calculate similarity between two binary patterns
        
        Args:
            pattern1: First binary pattern
            pattern2: Second binary pattern
            
        Returns:
            similarity: Similarity score (0-1)
        """
        # Ensure patterns are same length
        min_len = min(len(pattern1), len(pattern2))
        p1 = pattern1[:min_len]
        p2 = pattern2[:min_len]
        
        # Count matching characters
        matches = sum(c1 == c2 for c1, c2 in zip(p1, p2))
        
        # Return similarity score
        return matches / min_len
    
    def _calculate_morse_similarity(self, pattern1, pattern2):
        """
        Calculate similarity between two morse patterns
        
        Args:
            pattern1: First morse pattern
            pattern2: Second morse pattern
            
        Returns:
            similarity: Similarity score (0-1)
        """
        # If patterns are identical, return 1.0
        if pattern1 == pattern2:
            return 1.0
        
        # Split patterns at separators
        parts1 = pattern1.split("/")
        parts2 = pattern2.split("/")
        
        # Calculate similarity for each part
        total_similarity = 0.0
        
        # Process first part (citation type codes)
        if len(parts1) > 0 and len(parts2) > 0:
            # Count common elements
            common_elements = 0
            for element in self.citation_type_morse.values():
                if element in parts1[0] and element in parts2[0]:
                    common_elements += 1
            
            # Calculate similarity for first part
            max_elements = len(self.citation_type_morse)
            first_part_similarity = common_elements / max_elements
            total_similarity += first_part_similarity * 0.7  # Weight of 70%
        
        # Process second part (directionality)
        if len(parts1) > 1 and len(parts2) > 1:
            if parts1[1] == parts2[1]:
                total_similarity += 0.3  # Weight of 30%
        
        return total_similarity
    
    def find_traversal_path(self, start_component, target_component, max_depth=3):
        """
        Find a traversal path between components using pattern matching
        
        Args:
            start_component: Starting component
            target_component: Target component
            max_depth: Maximum path depth
            
        Returns:
            path: List of components forming a path, or None if no path found
        """
        # Check if components exist
        if start_component not in self.binary_patterns or target_component not in self.binary_patterns:
            return None
        
        # Check if direct citation exists
        direct_citations = self.network.get_citations_for_component(start_component, as_target=False)
        for citation in direct_citations:
            if citation.target == target_component:
                return [start_component, target_component]
        
        # BFS with pattern matching heuristic
        visited = set([start_component])
        queue = [(start_component, [start_component])]
        
        # Target patterns for heuristic
        target_binary = self.binary_patterns[target_component]
        target_morse = self.morse_patterns[target_component]
        
        while queue and len(queue[0][1]) <= max_depth:
            current, path = queue.pop(0)
            
            # Get outgoing citations
            citations = self.network.get_citations_for_component(current, as_target=False)
            
            # Sort next components by pattern similarity to target
            next_components = []
            for citation in citations:
                if citation.target not in visited:
                    next_components.append(citation.target)
            
            # Calculate similarity scores
            scored_components = []
            for next_component in next_components:
                if next_component in self.binary_patterns:
                    binary_similarity = self._calculate_binary_similarity(
                        self.binary_patterns[next_component], target_binary
                    )
                    morse_similarity = self._calculate_morse_similarity(
                        self.morse_patterns[next_component], target_morse
                    )
                    combined_score = (binary_similarity * 0.7) + (morse_similarity * 0.3)
                    scored_components.append((next_component, combined_score))
            
            # Sort by similarity (descending)
            scored_components.sort(key=lambda x: x[1], reverse=True)
            
            # Process sorted components
            for next_component, _ in scored_components:
                if next_component == target_component:
                    # Found target
                    return path + [next_component]
                
                if next_component not in visited:
                    visited.add(next_component)
                    queue.append((next_component, path + [next_component]))
        
        # No path found within max_depth
        return None
    
    def generate_traversal_seeds(self, count=5):
        """
        Generate traversal seeds for AI exploration
        
        Args:
            count: Number of seeds to generate
            
        Returns:
            seeds: List of traversal seeds
        """
        # If no patterns, build index
        if not self.binary_patterns:
            self.build_index()
        
        seeds = []
        components = list(self.binary_patterns.keys())
        
        if len(components) < 2:
            return seeds
        
        # Find component pairs with diverse patterns
        pairs = []
        for i in range(len(components)):
            for j in range(i + 1, len(components)):
                comp1 = components[i]
                comp2 = components[j]
                
                # Skip if components are directly connected
                direct_path = self.find_traversal_path(comp1, comp2, max_depth=1)
                if direct_path and len(direct_path) == 2:
                    continue
                
                # Calculate pattern diversity
                binary_similarity = self._calculate_binary_similarity(
                    self.binary_patterns[comp1], self.binary_patterns[comp2]
                )
                morse_similarity = self._calculate_morse_similarity(
                    self.morse_patterns[comp1], self.morse_patterns[comp2]
                )
                
                # We want diverse patterns (lower similarity)
                diversity_score = 2.0 - (binary_similarity + morse_similarity)
                
                pairs.append((comp1, comp2, diversity_score))
        
        # Sort by diversity score (descending)
        pairs.sort(key=lambda x: x[2], reverse=True)
        
        # Create traversal seeds
        for i, (comp1, comp2, _) in enumerate(pairs[:count]):
            path = self.find_traversal_path(comp1, comp2, max_depth=3)
            
            if path and len(path) > 2:
                # Create traversal seed
                binary_signature = self.binary_patterns[comp1][:8] + "--" + self.binary_patterns[comp2][:8]
                morse_signature = self.morse_patterns[comp1] + "--" + self.morse_patterns[comp2]
                
                seed = {
                    "start": comp1,
                    "end": comp2,
                    "path": path,
                    "binary_signature": binary_signature,
                    "morse_signature": morse_signature,
                    "components": path,
                    "pattern_summary": f"B:{binary_signature[:8]}..M:{morse_signature[:8]}.."
                }
                
                seeds.append(seed)
                
                if len(seeds) >= count:
                    break
        
        return seeds
    
    def save_index(self):
        """Save the binary/morse index to a file"""
        # Ensure data directory exists
        os.makedirs("./data/binary_morse", exist_ok=True)
        
        # Save index
        index_data = {
            "binary_patterns": self.binary_patterns,
            "morse_patterns": self.morse_patterns,
            "timestamp": time.time()
        }
        
        with open("./data/binary_morse/index.json", "w") as f:
            json.dump(index_data, f, indent=2)
    
    def load_index(self):
        """Load the binary/morse index from a file"""
        try:
            # Ensure data directory exists
            os.makedirs("./data/binary_morse", exist_ok=True)
            
            # Try to load existing index
            index_path = "./data/binary_morse/index.json"
            if os.path.exists(index_path):
                with open(index_path, "r") as f:
                    index_data = json.load(f)
                
                self.binary_patterns = index_data.get("binary_patterns", {})
                self.morse_patterns = index_data.get("morse_patterns", {})
                
                # Build pattern index
                for component, pattern in self.binary_patterns.items():
                    if pattern not in self.pattern_index:
                        self.pattern_index[pattern] = []
                    self.pattern_index[pattern].append(component)
                
                return True
            else:
                # No existing index, build it
                self.build_index()
                return True
        except Exception as e:
            print(f"Error loading binary/morse index: {e}")
            
            # Try to build index
            try:
                self.build_index()
                return True
            except:
                return False

# Singleton instance
_binary_morse_index = None

def get_binary_morse_index():
    """
    Get the binary/morse index instance
    
    Returns:
        index: BinaryMorseIndex instance
    """
    global _binary_morse_index
    
    if _binary_morse_index is None:
        _binary_morse_index = BinaryMorseIndex()
    
    return _binary_morse_index


class PatternTraverser:
    """
    System for traversing the citation network using binary/morse patterns
    
    This class provides methods for exploring the citation network based on
    pattern matching and similarity, enabling rapid traversal and discovery.
    """
    
    def __init__(self):
        """Initialize a new pattern traverser"""
        # Get binary/morse index
        self.index = get_binary_morse_index()
        
        # Get citation network
        self.network = get_citation_network()
        
        # Traversal cache
        self.traversal_cache = {}
    
    def find_closest_match(self, binary_fragment=None, morse_fragment=None, limit=5):
        """
        Find components that most closely match the given pattern fragments
        
        Args:
            binary_fragment: Binary pattern fragment (optional)
            morse_fragment: Morse pattern fragment (optional)
            limit: Maximum number of matches to return
            
        Returns:
            matches: List of matching components with scores
        """
        # Check cache
        cache_key = f"b:{binary_fragment or ''}|m:{morse_fragment or ''}"
        if cache_key in self.traversal_cache:
            return self.traversal_cache[cache_key]
        
        # Get all components
        all_components = list(self.index.binary_patterns.keys())
        
        # Calculate match scores
        scores = []
        for component in all_components:
            score = 0.0
            
            # Binary pattern matching
            if binary_fragment and component in self.index.binary_patterns:
                binary_pattern = self.index.binary_patterns[component]
                
                # Check if fragment is in pattern
                if binary_fragment in binary_pattern:
                    score += 1.0
                else:
                    # Calculate similarity
                    common_chars = sum(c1 == c2 for c1, c2 in zip(binary_fragment, binary_pattern[:len(binary_fragment)]))
                    score += common_chars / len(binary_fragment)
            
            # Morse pattern matching
            if morse_fragment and component in self.index.morse_patterns:
                morse_pattern = self.index.morse_patterns[component]
                
                # Check if fragment is in pattern
                if morse_fragment in morse_pattern:
                    score += 1.0
                elif len(morse_fragment) > 0:
                    # Calculate similarity
                    words1 = morse_fragment.split("/")
                    words2 = morse_pattern.split("/")
                    
                    word_matches = 0
                    for w1 in words1:
                        for w2 in words2:
                            if w1 in w2 or w2 in w1:
                                word_matches += 1
                    
                    word_score = word_matches / max(len(words1), 1)
                    score += word_score
            
            # Only include components with non-zero scores
            if score > 0:
                scores.append((component, score))
        
        # Sort by score (descending)
        scores.sort(key=lambda x: x[1], reverse=True)
        
        # Limit results
        matches = scores[:limit]
        
        # Cache result
        self.traversal_cache[cache_key] = matches
        
        return matches
    
    def explore_pattern_neighborhood(self, component, depth=2):
        """
        Explore the neighborhood of components with similar patterns
        
        Args:
            component: Center component
            depth: Exploration depth
            
        Returns:
            neighborhood: Dict of components reachable within depth steps
        """
        # Check if component exists
        if component not in self.index.binary_patterns:
            return {}
        
        # Initialize neighborhood
        neighborhood = {
            component: {
                "distance": 0,
                "path": [component],
                "binary_pattern": self.index.binary_patterns[component],
                "morse_pattern": self.index.morse_patterns[component]
            }
        }
        
        # BFS exploration
        queue = [(component, 0, [component])]
        visited = set([component])
        
        while queue:
            current, distance, path = queue.pop(0)
            
            # Stop if max depth reached
            if distance >= depth:
                continue
            
            # Get related components through citations
            citations = self.network.get_citations_for_component(current)
            related_components = set()
            
            for citation in citations:
                if citation.source == current:
                    related_components.add(citation.target)
                else:
                    related_components.add(citation.source)
            
            # Add similar components by pattern
            if current in self.index.binary_patterns:
                similarities = self.index.get_pattern_similarities(current)
                for sim in similarities[:3]:  # Top 3 similar components
                    related_components.add(sim["component"])
            
            # Process related components
            for related in related_components:
                if related not in visited:
                    visited.add(related)
                    new_path = path + [related]
                    queue.append((related, distance + 1, new_path))
                    
                    # Add to neighborhood if in index
                    if related in self.index.binary_patterns:
                        neighborhood[related] = {
                            "distance": distance + 1,
                            "path": new_path,
                            "binary_pattern": self.index.binary_patterns[related],
                            "morse_pattern": self.index.morse_patterns[related]
                        }
        
        return neighborhood
    
    def find_pattern_chains(self, pattern_fragment, max_length=5, pattern_type="binary"):
        """
        Find chains of components that match a pattern fragment
        
        Args:
            pattern_fragment: Fragment of a binary or morse pattern
            max_length: Maximum chain length
            pattern_type: Type of pattern ("binary" or "morse")
            
        Returns:
            chains: List of component chains
        """
        # Find initial matches
        if pattern_type == "binary":
            matches = self.index.search_by_pattern(pattern_fragment, "binary")
        else:
            matches = self.index.search_by_pattern(pattern_fragment, "morse")
        
        # No matches, return empty list
        if not matches:
            return []
        
        # Find chains starting from matches
        chains = []
        
        for start_component in matches:
            # DFS to find chains
            visited = set()
            stack = [(start_component, [start_component])]
            
            while stack:
                current, path = stack.pop()
                
                # Check if we have a long enough chain
                if len(path) >= 3:
                    chains.append(path)
                
                # Stop if max length reached
                if len(path) >= max_length:
                    continue
                
                # Get outgoing citations
                citations = self.network.get_citations_for_component(current, as_target=False)
                
                for citation in citations:
                    target = citation.target
                    
                    # Check if target matches pattern and is not already in path
                    matches_pattern = False
                    if pattern_type == "binary" and target in self.index.binary_patterns:
                        matches_pattern = pattern_fragment in self.index.binary_patterns[target]
                    elif pattern_type == "morse" and target in self.index.morse_patterns:
                        matches_pattern = pattern_fragment in self.index.morse_patterns[target]
                    
                    if matches_pattern and target not in path:
                        new_path = path + [target]
                        path_key = "->".join(new_path)
                        
                        if path_key not in visited:
                            visited.add(path_key)
                            stack.append((target, new_path))
        
        # Sort chains by length (descending)
        chains.sort(key=len, reverse=True)
        
        return chains
    
    def generate_morse_query(self, citation_types, direction_bias=None):
        """
        Generate a Morse query string from citation types and direction bias
        
        Args:
            citation_types: List of citation types to include
            direction_bias: Direction bias ("outgoing", "incoming", or None)
            
        Returns:
            query: Morse query string
        """
        # Generate first part (citation types)
        query = ""
        for citation_type in citation_types:
            if citation_type in self.index.citation_type_morse:
                query += self.index.citation_type_morse[citation_type]
        
        # Add separator
        query += "/"
        
        # Add direction bias
        if direction_bias == "outgoing":
            query += ".-.-"  # More outgoing
        elif direction_bias == "incoming":
            query += "-.--"  # More incoming
        else:
            query += ".-.."  # Balanced
        
        return query
    
    def generate_binary_query(self, citation_types, component_hint=None):
        """
        Generate a binary query string from citation types and component hint
        
        Args:
            citation_types: List of citation types to include
            component_hint: Optional component name to influence the query
            
        Returns:
            query: Binary query string
        """
        # Start with citation type bits
        query = ""
        for citation_type in citation_types:
            if citation_type in self.index.citation_type_bits:
                query += self.index.citation_type_bits[citation_type]
        
        # Add component hint if provided
        if component_hint and len(component_hint) > 0:
            # Create hash from component hint
            hint_hash = hashlib.md5(component_hint.encode()).hexdigest()[:4]
            hint_bits = bin(int(hint_hash, 16))[2:].zfill(16)
            query += hint_bits
        
        return query

# Singleton instance
_pattern_traverser = None

def get_pattern_traverser():
    """
    Get the pattern traverser instance
    
    Returns:
        traverser: PatternTraverser instance
    """
    global _pattern_traverser
    
    if _pattern_traverser is None:
        _pattern_traverser = PatternTraverser()
    
    return _pattern_traverser


class VisualCitationInterpreter:
    """
    System for interpreting and generating visual analogies for citations
    
    This class provides methods for creating abstract visual representations
    of citation relationships, enabling AI to generate analogous interpretations.
    """
    
    def __init__(self):
        """Initialize a new visual citation interpreter"""
        # Get binary/morse index
        self.index = get_binary_morse_index()
        
        # Visual encoding mappings
        self.citation_type_colors = {
            "mathematical": "#FF9900",  # Orange
            "theoretical": "#3366FF",   # Blue
            "notational": "#33CC33",    # Green
            "conceptual": "#CC66FF"     # Purple
        }
        
        self.citation_type_shapes = {
            "mathematical": "square",
            "theoretical": "circle",
            "notational": "triangle",
            "conceptual": "diamond"
        }
        
        # Abstract pattern templates
        self.abstract_templates = {
            "mathematical": [
                "Interlocking geometric structures with precise angular relationships",
                "Fractal-like recursive patterns exhibiting self-similarity across scales",
                "Vector field visualizations showing directional flows and gradients",
                "Matrix-like grid structures with highlighted numerical patterns"
            ],
            "theoretical": [
                "Conceptual frameworks represented as nested circular systems",
                "Abstract thought bubbles connected through causal relationship lines",
                "Dimensional layers showing theoretical hierarchies and dependencies",
                "Cloud-like knowledge clusters with theoretical bridges connecting them"
            ],
            "notational": [
                "Symbolic language systems with syntax highlighting and grammar structures",
                "N·O·D·V·A·R notation elements arranged in spatial relationships",
                "Musical staff-like structures with harmonic convergence points",
                "Diagrammatic notation flows with transformational junction points"
            ],
            "conceptual": [
                "Metaphorical landscapes with concept landmarks and idea terrain",
                "Abstract concept ecosystems showing interrelations and dependencies",
                "Thought architecture with conceptual pillars and support structures",
                "Meaning maps with conceptual territories and boundary definitions"
            ]
        }
    
    def generate_abstract_representation(self, component, analogical_context=None):
        """
        Generate an abstract visual representation for a component
        
        Args:
            component: Component name
            analogical_context: Optional context for guiding the analogy
            
        Returns:
            representation: Dictionary with abstract representation details
        """
        # Check if component is in the index
        if component not in self.index.binary_patterns:
            return None
        
        # Get binary and morse patterns
        binary_pattern = self.index.binary_patterns[component]
        morse_pattern = self.index.morse_patterns[component]
        
        # Get citations for this component
        citations = self.network.get_citations_for_component(component)
        
        # Count citation types
        citation_counts = {
            "mathematical": 0,
            "theoretical": 0,
            "notational": 0,
            "conceptual": 0
        }
        
        for citation in citations:
            citation_counts[citation.citation_type] += 1
        
        # Determine dominant citation types (top 2)
        dominant_types = sorted(
            citation_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:2]
        
        # Create primary and secondary visual elements based on dominant types
        visual_elements = []
        
        for citation_type, count in dominant_types:
            if count > 0:
                # Select a random abstract template
                import random
                template = random.choice(self.abstract_templates[citation_type])
                
                # Create visual element
                element = {
                    "citation_type": citation_type,
                    "count": count,
                    "color": self.citation_type_colors[citation_type],
                    "shape": self.citation_type_shapes[citation_type],
                    "abstract_description": template,
                    "intensity": min(count / 3, 1.0)  # Normalize intensity (max at 3 citations)
                }
                
                visual_elements.append(element)
        
        # Create binary visual encoding
        binary_visual = self._create_binary_visual(binary_pattern)
        
        # Create morse visual encoding
        morse_visual = self._create_morse_visual(morse_pattern)
        
        # Create analogical interpretation
        analogical_interpretation = self._create_analogical_interpretation(
            component, visual_elements, analogical_context
        )
        
        # Return complete representation
        representation = {
            "component": component,
            "binary_pattern": binary_pattern,
            "morse_pattern": morse_pattern,
            "visual_elements": visual_elements,
            "binary_visual": binary_visual,
            "morse_visual": morse_visual,
            "analogical_interpretation": analogical_interpretation
        }
        
        return representation
    
    def _create_binary_visual(self, binary_pattern):
        """
        Create a visual encoding of a binary pattern
        
        Args:
            binary_pattern: Binary pattern string
            
        Returns:
            visual: Dictionary with visual encoding details
        """
        # Convert pattern to binary grid visualization
        # (This would be translated to actual visualization in the UI)
        
        # For simplicity, we'll create a textual representation
        grid_size = min(4, len(binary_pattern) // 4)
        rows = []
        
        for i in range(grid_size):
            row = binary_pattern[i*4:(i+1)*4]
            visual_row = ""
            for bit in row:
                if bit in "01":
                    visual_row += "■" if bit == "1" else "□"
                else:
                    visual_row += bit
            rows.append(visual_row)
        
        # Color encoding
        colors = []
        for i, char in enumerate(binary_pattern[:8]):
            if char in "0123456789abcdef":
                # Map hex character to color intensity
                intensity = int(char, 16) / 15.0
                colors.append(intensity)
        
        return {
            "grid": rows,
            "colors": colors,
            "pattern_signature": binary_pattern[:8],
            "visual_description": "Binary matrix pattern with varying cell densities and color intensities"
        }
    
    def _create_morse_visual(self, morse_pattern):
        """
        Create a visual encoding of a morse pattern
        
        Args:
            morse_pattern: Morse pattern string
            
        Returns:
            visual: Dictionary with visual encoding details
        """
        # Convert morse pattern to rhythmic visualization
        # (This would be translated to actual visualization in the UI)
        
        # For simplicity, we'll create a textual representation
        rhythm = ""
        for char in morse_pattern:
            if char == ".":
                rhythm += "▪"
            elif char == "-":
                rhythm += "▬"
            elif char == "/":
                rhythm += "|"
            else:
                rhythm += char
        
        # Parse morse segments
        segments = morse_pattern.split("/")
        
        # Calculate rhythm characteristics
        dot_count = morse_pattern.count(".")
        dash_count = morse_pattern.count("-")
        
        # Determine dominant characteristic
        if dot_count > dash_count:
            dominant = "dots"
            tempo = "rapid"
        elif dash_count > dot_count:
            dominant = "dashes"
            tempo = "sustained"
        else:
            dominant = "balanced"
            tempo = "moderate"
        
        return {
            "rhythm": rhythm,
            "segments": segments,
            "dot_count": dot_count,
            "dash_count": dash_count,
            "dominant": dominant,
            "tempo": tempo,
            "visual_description": f"{dominant.capitalize()} morse rhythm with {tempo} temporal patterning"
        }
    
    def _create_analogical_interpretation(self, component, visual_elements, context=None):
        """
        Create an analogical interpretation of a component's visual representation
        
        Args:
            component: Component name
            visual_elements: List of visual elements
            context: Optional analogical context
            
        Returns:
            interpretation: Dictionary with analogical interpretation details
        """
        # Extract dominant characteristics
        citation_types = [element["citation_type"] for element in visual_elements]
        
        # Generate base analogy based on citation types
        base_analogies = {
            "mathematical": [
                "A crystalline structure with precise geometric alignments",
                "A mathematical proof with interconnected logical steps",
                "A computational algorithm with data flow pathways",
                "A fractal pattern exhibiting self-similarity across scales"
            ],
            "theoretical": [
                "A conceptual framework with hierarchical organizing principles",
                "A theoretical model with interconnected hypotheses",
                "A philosophical construct with logical dependencies",
                "A paradigmatic structure with defining boundaries and assumptions"
            ],
            "notational": [
                "A symbolic language with syntax rules and grammar structures",
                "A musical composition with harmonic intervals and rhythmic patterns",
                "A notational system with encoding/decoding specifications",
                "A diagrammatic representation with relationship mappings"
            ],
            "conceptual": [
                "A metaphorical landscape with concept territories and idea landmarks",
                "An abstract ecosystem with concept organisms and meaning relationships",
                "A thought architecture with conceptual pillars and support structures",
                "A meaning map with concept territories and boundary definitions"
            ]
        }
        
        # Select analogies for each citation type
        import random
        selected_analogies = [random.choice(base_analogies[ct]) for ct in citation_types if ct in base_analogies]
        
        # Integrate context if provided
        context_integration = ""
        if context:
            context_terms = [term.strip() for term in context.split(",")]
            if context_terms:
                # Select a random context term
                term = random.choice(context_terms)
                context_integration = f", viewed through the lens of {term}"
        
        # Merge analogies
        if len(selected_analogies) >= 2:
            primary = selected_analogies[0]
            secondary = selected_analogies[1]
            combined = f"A hybrid system combining {primary.lower()} with elements of {secondary.lower()}{context_integration}"
        elif len(selected_analogies) == 1:
            combined = f"{selected_analogies[0]}{context_integration}"
        else:
            combined = f"An abstract representation of component relationships{context_integration}"
        
        # Generate descriptive details
        noun_phrases = [
            "pattern recognition", "structural relationships", "organizational principles",
            "systematic connections", "relational networks", "conceptual frameworks",
            "knowledge structures", "information pathways", "analytical frameworks",
            "concept hierarchies", "theoretical constructs", "logical dependencies"
        ]
        
        verb_phrases = [
            "interconnecting", "flowing between", "transforming across", 
            "resonating through", "bridging between", "translating across",
            "mapping between", "communicating through", "encoding within",
            "revealing patterns in", "structuring around", "organizing within"
        ]
        
        # Generate a random descriptive detail
        noun = random.choice(noun_phrases)
        verb = random.choice(verb_phrases)
        detail = f"{verb} {noun}"
        
        # Create final interpretation
        interpretation = {
            "primary_analogy": combined,
            "descriptive_detail": detail,
            "citation_types": citation_types,
            "context": context
        }
        
        return interpretation
    
    def find_visual_similarities(self, component1, component2):
        """
        Find visual similarities between two components
        
        Args:
            component1: First component name
            component2: Second component name
            
        Returns:
            similarities: Dictionary of similarity details
        """
        # Generate representations for both components
        rep1 = self.generate_abstract_representation(component1)
        rep2 = self.generate_abstract_representation(component2)
        
        if not rep1 or not rep2:
            return None
        
        # Compare binary patterns
        binary_similarity = self.index._calculate_binary_similarity(
            rep1["binary_pattern"], rep2["binary_pattern"]
        )
        
        # Compare morse patterns
        morse_similarity = self.index._calculate_morse_similarity(
            rep1["morse_pattern"], rep2["morse_pattern"]
        )
        
        # Compare visual elements
        elements1 = set(e["citation_type"] for e in rep1["visual_elements"])
        elements2 = set(e["citation_type"] for e in rep2["visual_elements"])
        
        common_elements = elements1.intersection(elements2)
        element_similarity = len(common_elements) / max(len(elements1), len(elements2), 1)
        
        # Generate comparative analogy
        comparative_analogy = self._generate_comparative_analogy(rep1, rep2, common_elements)
        
        return {
            "components": [component1, component2],
            "binary_similarity": binary_similarity,
            "morse_similarity": morse_similarity,
            "element_similarity": element_similarity,
            "common_elements": list(common_elements),
            "combined_similarity": (binary_similarity + morse_similarity + element_similarity) / 3,
            "comparative_analogy": comparative_analogy
        }
    
    def _generate_comparative_analogy(self, rep1, rep2, common_elements):
        """
        Generate a comparative analogy between two component representations
        
        Args:
            rep1: First component representation
            rep2: Second component representation
            common_elements: Set of common citation types
            
        Returns:
            analogy: Comparative analogy string
        """
        # Base phrases for different similarity levels
        high_similarity = [
            "like siblings sharing a common theoretical heritage",
            "like variations on the same conceptual theme",
            "like harmonically related elements in a unified theory",
            "like complementary perspectives on the same underlying structure"
        ]
        
        medium_similarity = [
            "like cousins with shared ancestral concepts",
            "like distinct but compatible theoretical frameworks",
            "like neighboring territories in the same conceptual landscape",
            "like complementary tools in a shared analytical toolkit"
        ]
        
        low_similarity = [
            "like distant relatives with a few common conceptual ancestors",
            "like distinct approaches with occasional points of intersection",
            "like separate systems with narrow interface boundaries",
            "like different paradigms with limited common vocabulary"
        ]
        
        # Similarity bridge phrases based on common elements
        element_bridges = {
            "mathematical": [
                "connected through mathematical formalism",
                "bridged by shared numerical relationships",
                "unified by common algorithmic patterns",
                "linked through computational structures"
            ],
            "theoretical": [
                "connected through theoretical frameworks",
                "bridged by shared conceptual foundations",
                "unified by common philosophical principles",
                "linked through theoretical constructs"
            ],
            "notational": [
                "connected through symbolic representation systems",
                "bridged by shared notational conventions",
                "unified by common encoding structures",
                "linked through representational frameworks"
            ],
            "conceptual": [
                "connected through abstract conceptual relationships",
                "bridged by shared metaphorical structures",
                "unified by common narrative frameworks",
                "linked through conceptual patterns"
            ]
        }
        
        # Calculate overall similarity
        binary_similarity = self.index._calculate_binary_similarity(
            rep1["binary_pattern"], rep2["binary_pattern"]
        )
        morse_similarity = self.index._calculate_morse_similarity(
            rep1["morse_pattern"], rep2["morse_pattern"]
        )
        
        overall_similarity = (binary_similarity + morse_similarity) / 2
        
        # Select appropriate similarity phrase
        import random
        if overall_similarity > 0.7:
            similarity_phrase = random.choice(high_similarity)
        elif overall_similarity > 0.4:
            similarity_phrase = random.choice(medium_similarity)
        else:
            similarity_phrase = random.choice(low_similarity)
        
        # Select bridge phrase if common elements exist
        bridge_phrase = ""
        if common_elements:
            element = random.choice(list(common_elements))
            if element in element_bridges:
                bridge_phrase = f", {random.choice(element_bridges[element])}"
        
        # Component names
        comp1 = rep1["component"]
        comp2 = rep2["component"]
        
        # Generate final analogy
        analogy = f"{comp1} and {comp2} are {similarity_phrase}{bridge_phrase}"
        
        return analogy
    
    def generate_visual_traversal(self, components, title=None):
        """
        Generate a visual traversal through a sequence of components
        
        Args:
            components: List of component names to traverse
            title: Optional title for the traversal
            
        Returns:
            traversal: Dictionary with visual traversal details
        """
        if not components or len(components) < 2:
            return None
        
        # Generate representations for each component
        representations = []
        for component in components:
            rep = self.generate_abstract_representation(component)
            if rep:
                representations.append(rep)
        
        if len(representations) < 2:
            return None
        
        # Create transition descriptions
        transitions = []
        for i in range(len(representations) - 1):
            # Find visual similarities between consecutive components
            similarity = self.find_visual_similarities(
                representations[i]["component"],
                representations[i+1]["component"]
            )
            
            if similarity:
                transitions.append({
                    "from": representations[i]["component"],
                    "to": representations[i+1]["component"],
                    "similarity": similarity["combined_similarity"],
                    "description": similarity["comparative_analogy"]
                })
        
        # Generate traversal title if not provided
        if not title:
            start = representations[0]["component"]
            end = representations[-1]["component"]
            title = f"Visual Journey from {start} to {end}"
        
        # Identify common elements across all representations
        all_citation_types = set()
        for rep in representations:
            for element in rep["visual_elements"]:
                all_citation_types.add(element["citation_type"])
        
        # Create traversal pattern from morse patterns
        traversal_pattern = ""
        for rep in representations:
            # Extract first segment of morse pattern (before separator)
            segments = rep["morse_pattern"].split("/")
            if segments:
                traversal_pattern += segments[0]
            traversal_pattern += "-"
        
        # Create final traversal
        traversal = {
            "title": title,
            "components": [rep["component"] for rep in representations],
            "representations": representations,
            "transitions": transitions,
            "citation_types": list(all_citation_types),
            "traversal_pattern": traversal_pattern
        }
        
        return traversal

# Singleton instance
_visual_interpreter = None

def get_visual_interpreter():
    """
    Get the visual citation interpreter instance
    
    Returns:
        interpreter: VisualCitationInterpreter instance
    """
    global _visual_interpreter
    
    if _visual_interpreter is None:
        _visual_interpreter = VisualCitationInterpreter()
    
    return _visual_interpreter


def render_binary_morse_indexer():
    """Render the Binary/Morse Indexer interface"""
    st.title("🔢 Binary/Morse Indexer")
    
    # Get the binary/morse index
    index = get_binary_morse_index()
    
    # Get the pattern traverser
    traverser = get_pattern_traverser()
    
    # Get the visual interpreter
    interpreter = get_visual_interpreter()
    
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Pattern Explorer", 
        "Traversal Generator", 
        "Visual Interpreter",
        "Index Management"
    ])
    
    # Pattern Explorer tab
    with tab1:
        st.header("Pattern Explorer")
        
        st.markdown("""
        Explore components using binary and Morse-like pattern matching. 
        This interface allows rapid traversal of the citation network through
        pattern recognition and similarity matching.
        """)
        
        # Pattern search
        st.subheader("Pattern Search")
        
        col1, col2 = st.columns(2)
        
        with col1:
            search_type = st.radio("Search Type", ["Binary Pattern", "Morse Pattern"], horizontal=True)
            
            if search_type == "Binary Pattern":
                # Binary pattern search
                binary_fragment = st.text_input("Binary Pattern Fragment", "a1b2c3")
                
                if binary_fragment:
                    # Search for matching components
                    matches = traverser.find_closest_match(binary_fragment=binary_fragment)
                    
                    if matches:
                        st.success(f"Found {len(matches)} matches")
                        
                        # Display matches
                        for component, score in matches:
                            with st.expander(f"{component} (Score: {score:.2f})"):
                                if component in index.binary_patterns:
                                    st.code(f"Binary: {index.binary_patterns[component]}")
                                if component in index.morse_patterns:
                                    st.code(f"Morse: {index.morse_patterns[component]}")
                    else:
                        st.info("No matches found")
            else:
                # Morse pattern search
                morse_fragment = st.text_input("Morse Pattern Fragment", "..-/.-")
                
                if morse_fragment:
                    # Search for matching components
                    matches = traverser.find_closest_match(morse_fragment=morse_fragment)
                    
                    if matches:
                        st.success(f"Found {len(matches)} matches")
                        
                        # Display matches
                        for component, score in matches:
                            with st.expander(f"{component} (Score: {score:.2f})"):
                                if component in index.morse_patterns:
                                    st.code(f"Morse: {index.morse_patterns[component]}")
                                if component in index.binary_patterns:
                                    st.code(f"Binary: {index.binary_patterns[component]}")
                    else:
                        st.info("No matches found")
        
        with col2:
            # Generate query patterns
            st.subheader("Generate Query Pattern")
            
            # Citation type selection
            citation_types = st.multiselect(
                "Citation Types",
                options=list(index.citation_type_bits.keys()),
                default=["mathematical", "theoretical"]
            )
            
            # Direction bias
            direction_bias = st.radio(
                "Direction Bias",
                options=["None", "Outgoing", "Incoming"],
                horizontal=True
            )
            
            # Component hint
            component_hint = st.text_input("Component Hint (optional)")
            
            # Generate button
            if st.button("Generate Query Patterns"):
                if citation_types:
                    # Generate morse query
                    direction = None
                    if direction_bias == "Outgoing":
                        direction = "outgoing"
                    elif direction_bias == "Incoming":
                        direction = "incoming"
                    
                    morse_query = traverser.generate_morse_query(citation_types, direction)
                    binary_query = traverser.generate_binary_query(citation_types, component_hint)
                    
                    st.markdown("**Generated Query Patterns:**")
                    st.code(f"Morse: {morse_query}")
                    st.code(f"Binary: {binary_query}")
                    
                    # Offer to search with generated patterns
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if st.button("Search with Morse Pattern"):
                            # Search with morse pattern
                            matches = traverser.find_closest_match(morse_fragment=morse_query)
                            
                            if matches:
                                st.success(f"Found {len(matches)} matches")
                                
                                # Display matches
                                for component, score in matches:
                                    st.markdown(f"- {component} (Score: {score:.2f})")
                            else:
                                st.info("No matches found")
                    
                    with col2:
                        if st.button("Search with Binary Pattern"):
                            # Search with binary pattern
                            matches = traverser.find_closest_match(binary_fragment=binary_query)
                            
                            if matches:
                                st.success(f"Found {len(matches)} matches")
                                
                                # Display matches
                                for component, score in matches:
                                    st.markdown(f"- {component} (Score: {score:.2f})")
                            else:
                                st.info("No matches found")
                else:
                    st.warning("Please select at least one citation type")
        
        # Pattern neighborhood
        st.subheader("Pattern Neighborhood")
        
        # Component selection
        components = sorted(list(index.binary_patterns.keys()))
        selected_component = st.selectbox("Select Component", [""] + components)
        
        if selected_component:
            # Exploration depth
            depth = st.slider("Exploration Depth", min_value=1, max_value=3, value=2)
            
            # Explore neighborhood
            neighborhood = traverser.explore_pattern_neighborhood(selected_component, depth)
            
            if neighborhood:
                st.success(f"Found {len(neighborhood)} related components")
                
                # Create distance groupings
                distances = {}
                for component, data in neighborhood.items():
                    distance = data["distance"]
                    if distance not in distances:
                        distances[distance] = []
                    distances[distance].append((component, data))
                
                # Display by distance
                for distance in sorted(distances.keys()):
                    st.markdown(f"**Distance {distance}:**")
                    
                    # Display components at this distance
                    for component, data in distances[distance]:
                        with st.expander(component):
                            st.markdown(f"**Path:** {' → '.join(data['path'])}")
                            st.code(f"Binary: {data['binary_pattern']}")
                            st.code(f"Morse: {data['morse_pattern']}")
            else:
                st.info("No neighborhood data available")
    
    # Traversal Generator tab
    with tab2:
        st.header("Traversal Generator")
        
        st.markdown("""
        Generate traversal paths through the citation network using pattern matching.
        These traversal paths can be used for AI exploration and knowledge acquisition.
        """)
        
        # Path finding
        st.subheader("Path Finding")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Start component
            start_component = st.selectbox("Start Component", [""] + sorted(list(index.binary_patterns.keys())), key="start_comp")
        
        with col2:
            # Target component
            target_component = st.selectbox("Target Component", [""] + sorted(list(index.binary_patterns.keys())), key="target_comp")
        
        if start_component and target_component and start_component != target_component:
            # Max depth
            max_depth = st.slider("Maximum Path Depth", min_value=1, max_value=5, value=3)
            
            # Find path
            if st.button("Find Path"):
                path = index.find_traversal_path(start_component, target_component, max_depth)
                
                if path:
                    st.success(f"Found path of length {len(path)}")
                    
                    # Display path
                    st.markdown(f"**Path:** {' → '.join(path)}")
                    
                    # Generate binary/morse signatures
                    signatures = []
                    for component in path:
                        if component in index.binary_patterns:
                            binary = index.binary_patterns[component][:8]
                            morse = index.morse_patterns[component].split("/")[0]
                            signatures.append(f"B:{binary} M:{morse}")
                    
                    # Display signatures
                    st.markdown("**Pattern Signatures:**")
                    st.code("\n".join(signatures))
                    
                    # Option to find similar paths
                    if st.button("Find Similar Paths"):
                        # Generate morse pattern from path
                        morse_pattern = ""
                        for component in path:
                            if component in index.morse_patterns:
                                segments = index.morse_patterns[component].split("/")
                                if segments:
                                    morse_pattern += segments[0]
                                morse_pattern += "-"
                        
                        # Search for similar paths
                        chains = traverser.find_pattern_chains(morse_pattern, max_length=5, pattern_type="morse")
                        
                        if chains:
                            st.success(f"Found {len(chains)} similar paths")
                            
                            # Display chains
                            for i, chain in enumerate(chains[:5]):
                                st.markdown(f"**Similar Path {i+1}:** {' → '.join(chain)}")
                        else:
                            st.info("No similar paths found")
                else:
                    st.warning(f"No path found from {start_component} to {target_component} within depth {max_depth}")
        
        # Generate traversal seeds
        st.subheader("Traversal Seeds")
        
        # Number of seeds
        seed_count = st.slider("Number of Traversal Seeds", min_value=3, max_value=10, value=5)
        
        # Generate seeds
        if st.button("Generate Traversal Seeds"):
            seeds = index.generate_traversal_seeds(count=seed_count)
            
            if seeds:
                st.success(f"Generated {len(seeds)} traversal seeds")
                
                # Display seeds
                for i, seed in enumerate(seeds):
                    with st.expander(f"Seed {i+1}: {seed['start']} → {seed['end']}"):
                        st.markdown(f"**Path:** {' → '.join(seed['path'])}")
                        st.markdown(f"**Binary Signature:** `{seed['binary_signature']}`")
                        st.markdown(f"**Morse Signature:** `{seed['morse_signature']}`")
                        st.markdown(f"**Pattern Summary:** {seed['pattern_summary']}")
            else:
                st.info("Unable to generate traversal seeds. Add more citations to the network.")
        
        # Pattern chains
        st.subheader("Pattern Chains")
        
        # Pattern type selection
        pattern_type = st.radio("Pattern Type", ["Binary", "Morse"], horizontal=True)
        
        # Pattern fragment
        if pattern_type == "Binary":
            fragment = st.text_input("Binary Pattern Fragment", "a1b2")
        else:
            fragment = st.text_input("Morse Pattern Fragment", "..-")
        
        # Max chain length
        max_length = st.slider("Maximum Chain Length", min_value=3, max_value=7, value=5)
        
        # Find chains
        if fragment and st.button("Find Pattern Chains"):
            chains = traverser.find_pattern_chains(
                fragment, 
                max_length=max_length, 
                pattern_type=pattern_type.lower()
            )
            
            if chains:
                st.success(f"Found {len(chains)} pattern chains")
                
                # Display chains
                for i, chain in enumerate(chains[:5]):
                    st.markdown(f"**Chain {i+1}:** {' → '.join(chain)}")
            else:
                st.info("No pattern chains found")
    
    # Visual Interpreter tab
    with tab3:
        st.header("Visual Interpreter")
        
        st.markdown("""
        Generate abstract visual representations of citation relationships. These visualizations
        help the AI generate analogous interpretations and metaphorical understanding of complex
        relationships between components.
        """)
        
        # Visual representation
        st.subheader("Component Visualization")
        
        # Component selection
        visual_component = st.selectbox("Select Component", [""] + sorted(list(index.binary_patterns.keys())), key="visual_comp")
        
        # Analogical context
        analogical_context = st.text_input("Analogical Context (optional)", 
                                          placeholder="e.g., fluid dynamics, neural networks, ecosystem")
        
        if visual_component:
            # Generate representation
            representation = interpreter.generate_abstract_representation(
                visual_component, 
                analogical_context
            )
            
            if representation:
                # Display representation
                st.markdown("### Abstract Representation")
                
                # Primary analogy
                st.markdown(f"**Analogical Interpretation:** {representation['analogical_interpretation']['primary_analogy']}")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Binary visual
                    st.markdown("**Binary Pattern Visualization:**")
                    st.code("\n".join(representation["binary_visual"]["grid"]))
                    st.markdown(f"*{representation['binary_visual']['visual_description']}*")
                
                with col2:
                    # Morse visual
                    st.markdown("**Morse Pattern Visualization:**")
                    st.code(representation["morse_visual"]["rhythm"])
                    st.markdown(f"*{representation['morse_visual']['visual_description']}*")
                
                # Visual elements
                st.markdown("**Visual Elements:**")
                elements_col1, elements_col2 = st.columns(2)
                
                for i, element in enumerate(representation["visual_elements"]):
                    with elements_col1 if i % 2 == 0 else elements_col2:
                        st.markdown(f"**{element['citation_type'].capitalize()}** (Intensity: {element['intensity']:.2f})")
                        st.markdown(f"*{element['abstract_description']}*")
            else:
                st.info("No representation available for this component")
        
        # Visual comparison
        st.subheader("Component Comparison")
        
        # Component selection
        col1, col2 = st.columns(2)
        
        with col1:
            comp1 = st.selectbox("First Component", [""] + sorted(list(index.binary_patterns.keys())), key="comp1")
        
        with col2:
            comp2 = st.selectbox("Second Component", [""] + sorted(list(index.binary_patterns.keys())), key="comp2")
        
        if comp1 and comp2 and comp1 != comp2:
            # Find similarities
            if st.button("Compare Components"):
                similarities = interpreter.find_visual_similarities(comp1, comp2)
                
                if similarities:
                    # Display similarities
                    st.markdown("### Visual Similarities")
                    
                    # Analogy
                    st.markdown(f"**Comparative Analogy:** {similarities['comparative_analogy']}")
                    
                    # Similarity metrics
                    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
                    
                    with metrics_col1:
                        st.metric("Binary Similarity", f"{similarities['binary_similarity']:.2f}")
                    
                    with metrics_col2:
                        st.metric("Morse Similarity", f"{similarities['morse_similarity']:.2f}")
                    
                    with metrics_col3:
                        st.metric("Element Similarity", f"{similarities['element_similarity']:.2f}")
                    
                    # Common elements
                    if similarities["common_elements"]:
                        st.markdown(f"**Common Elements:** {', '.join(similarities['common_elements'])}")
                    else:
                        st.markdown("**Common Elements:** None")
                else:
                    st.info("Unable to compare components")
        
        # Visual traversal
        st.subheader("Visual Traversal")
        
        # Component path
        path_input = st.text_input("Component Path (comma-separated)", 
                                  placeholder="e.g., Component1, Component2, Component3")
        
        # Traversal title
        traversal_title = st.text_input("Traversal Title (optional)")
        
        if path_input:
            # Parse component path
            components = [comp.strip() for comp in path_input.split(",")]
            
            # Generate traversal
            if st.button("Generate Visual Traversal"):
                traversal = interpreter.generate_visual_traversal(components, traversal_title)
                
                if traversal:
                    # Display traversal
                    st.markdown(f"### {traversal['title']}")
                    
                    # Component path
                    st.markdown(f"**Path:** {' → '.join(traversal['components'])}")
                    
                    # Citation types
                    st.markdown(f"**Citation Types:** {', '.join(traversal['citation_types'])}")
                    
                    # Traversal pattern
                    st.markdown("**Traversal Pattern:**")
                    st.code(traversal["traversal_pattern"])
                    
                    # Transitions
                    st.markdown("**Transitions:**")
                    for transition in traversal["transitions"]:
                        st.markdown(f"- **{transition['from']} → {transition['to']}** (Similarity: {transition['similarity']:.2f})")
                        st.markdown(f"  *{transition['description']}*")
                else:
                    st.warning("Unable to generate visual traversal. Check component names.")
    
    # Index Management tab
    with tab4:
        st.header("Index Management")
        
        st.markdown("""
        Manage the binary/morse index used for pattern matching and traversal.
        This interface allows you to rebuild the index and view pattern statistics.
        """)
        
        # Index status
        st.subheader("Index Status")
        
        # Display index statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Components Indexed", len(index.binary_patterns))
        
        with col2:
            st.metric("Binary Patterns", len(index.binary_patterns))
        
        with col3:
            st.metric("Morse Patterns", len(index.morse_patterns))
        
        # Rebuild index
        if st.button("Rebuild Index"):
            # Rebuild index
            index.build_index()
            st.success("Index rebuilt successfully")
            st.rerun()
        
        # Pattern distribution
        st.subheader("Pattern Distribution")
        
        # Count pattern prefixes
        binary_prefixes = {}
        for pattern in index.binary_patterns.values():
            prefix = pattern[:2]
            binary_prefixes[prefix] = binary_prefixes.get(prefix, 0) + 1
        
        morse_segments = {}
        for pattern in index.morse_patterns.values():
            segments = pattern.split("/")
            if segments:
                segment = segments[0][:4]
                morse_segments[segment] = morse_segments.get(segment, 0) + 1
        
        # Display distributions
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Binary Pattern Prefixes:**")
            for prefix, count in sorted(binary_prefixes.items(), key=lambda x: x[1], reverse=True):
                st.markdown(f"- `{prefix}`: {count}")
        
        with col2:
            st.markdown("**Morse Pattern Segments:**")
            for segment, count in sorted(morse_segments.items(), key=lambda x: x[1], reverse=True):
                st.markdown(f"- `{segment}`: {count}")
        
        # Pattern examples
        st.subheader("Pattern Examples")
        
        # Show examples of binary and morse patterns
        examples_col1, examples_col2 = st.columns(2)
        
        with examples_col1:
            st.markdown("**Binary Pattern Examples:**")
            for component, pattern in list(index.binary_patterns.items())[:5]:
                st.markdown(f"- **{component}**: `{pattern[:16]}...`")
        
        with examples_col2:
            st.markdown("**Morse Pattern Examples:**")
            for component, pattern in list(index.morse_patterns.items())[:5]:
                st.markdown(f"- **{component}**: `{pattern}`")