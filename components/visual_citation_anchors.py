"""
Visual Citation Anchors - System for linking abstract qualities and analogies to visual elements

This module provides a framework for associating abstract qualities, analogies, and keywords
with visual elements in the application, enabling the AI to generate rich explanations using
analogous reasoning and abstract correlations.
"""

import os
import json
import time
import hashlib
import random
import streamlit as st
import numpy as np
import base64
from PIL import Image
from io import BytesIO

# Import binary morse system
from components.binary_morse_indexer import get_visual_interpreter

class VisualAnchor:
    """
    Represents a visual anchor that links abstract qualities and analogies to a visual element
    
    Visual anchors associate visual elements (images, charts, diagrams) with abstract qualities,
    analogous concepts, and keywords to enable rich explanation generation.
    """
    
    def __init__(self, visual_id, visual_type, title, source_component=None, image_path=None):
        """
        Initialize a new visual anchor
        
        Args:
            visual_id: Unique identifier for the visual
            visual_type: Type of visual (image, chart, diagram, simulation)
            title: Title or brief description of the visual
            source_component: Component that contains the visual
            image_path: Path to the visual image file (if applicable)
        """
        self.id = visual_id
        self.visual_type = visual_type
        self.title = title
        self.source_component = source_component
        self.image_path = image_path
        self.creation_time = time.time()
        
        # Anchor data
        self.abstract_qualities = []  # Abstract qualities associated with the visual
        self.analogies = []           # Analogies that explain the visual
        self.keywords = []            # Keywords for searching and indexing
        self.mathematical_proofs = [] # Associated mathematical proofs
        self.simulation_results = []  # Associated simulation results
        
        # Visual pattern signature (for pattern matching)
        self.binary_signature = self._generate_binary_signature()
        self.morse_signature = self._generate_morse_signature()
        
        # Usage metrics
        self.usage_count = 0
        self.usefulness_rating = 0.0
    
    def _generate_binary_signature(self):
        """Generate a binary signature for pattern matching"""
        signature_seed = f"{self.id}:{self.visual_type}:{self.title}"
        signature_hash = hashlib.md5(signature_seed.encode()).hexdigest()[:16]
        return signature_hash
    
    def _generate_morse_signature(self):
        """Generate a morse signature for pattern matching"""
        # Convert visual type to morse pattern segment
        type_mapping = {
            "image": "..",
            "chart": ".-",
            "diagram": "-.",
            "simulation": "--"
        }
        
        # Get morse segment for type
        type_morse = type_mapping.get(self.visual_type.lower(), "..")
        
        # Generate morse pattern from title words
        words = self.title.split()
        word_patterns = []
        
        for word in words[:3]:  # Use first 3 words
            # Simple hash-based encoding
            word_hash = sum(ord(c) for c in word) % 4
            if word_hash == 0:
                word_patterns.append("..")
            elif word_hash == 1:
                word_patterns.append(".-")
            elif word_hash == 2:
                word_patterns.append("-.")
            else:
                word_patterns.append("--")
        
        # Combine patterns
        morse_signature = type_morse + "/" + "".join(word_patterns)
        
        return morse_signature
    
    def add_abstract_quality(self, quality, confidence=1.0):
        """
        Add an abstract quality to the visual anchor
        
        Args:
            quality: Abstract quality descriptor
            confidence: Confidence level (0-1)
        """
        self.abstract_qualities.append({
            "quality": quality,
            "confidence": confidence,
            "timestamp": time.time()
        })
    
    def add_analogy(self, analogy, context=None, confidence=1.0):
        """
        Add an analogy to the visual anchor
        
        Args:
            analogy: Analogous description or explanation
            context: Optional context for the analogy
            confidence: Confidence level (0-1)
        """
        self.analogies.append({
            "analogy": analogy,
            "context": context,
            "confidence": confidence,
            "timestamp": time.time()
        })
    
    def add_keyword(self, keyword, weight=1.0):
        """
        Add a keyword to the visual anchor
        
        Args:
            keyword: Keyword for searching and indexing
            weight: Relative importance weight (0-1)
        """
        self.keywords.append({
            "keyword": keyword,
            "weight": weight,
            "timestamp": time.time()
        })
    
    def add_mathematical_proof(self, proof_title, proof_content, reference=None):
        """
        Add a mathematical proof to the visual anchor
        
        Args:
            proof_title: Title of the proof
            proof_content: Content of the proof
            reference: Optional reference to source
        """
        self.mathematical_proofs.append({
            "title": proof_title,
            "content": proof_content,
            "reference": reference,
            "timestamp": time.time()
        })
    
    def add_simulation_result(self, result_title, result_data, parameters=None):
        """
        Add a simulation result to the visual anchor
        
        Args:
            result_title: Title of the simulation result
            result_data: Simulation result data
            parameters: Simulation parameters
        """
        self.simulation_results.append({
            "title": result_title,
            "data": result_data,
            "parameters": parameters,
            "timestamp": time.time()
        })
    
    def record_usage(self, usefulness_rating=None):
        """
        Record usage of this visual anchor
        
        Args:
            usefulness_rating: Optional rating of usefulness (0-1)
        """
        self.usage_count += 1
        
        if usefulness_rating is not None:
            # Update rolling average of usefulness rating
            self.usefulness_rating = (self.usefulness_rating * (self.usage_count - 1) + usefulness_rating) / self.usage_count
    
    def get_abstract_qualities(self, top_n=None, min_confidence=0.0):
        """
        Get abstract qualities, optionally filtered by confidence
        
        Args:
            top_n: Return only top N qualities
            min_confidence: Minimum confidence threshold
            
        Returns:
            qualities: List of quality dictionaries
        """
        # Filter by confidence
        filtered = [q for q in self.abstract_qualities if q["confidence"] >= min_confidence]
        
        # Sort by confidence (descending)
        sorted_qualities = sorted(filtered, key=lambda x: x["confidence"], reverse=True)
        
        # Return top N if specified
        if top_n is not None:
            return sorted_qualities[:top_n]
        
        return sorted_qualities
    
    def get_analogies(self, top_n=None, min_confidence=0.0, context=None):
        """
        Get analogies, optionally filtered by confidence or context
        
        Args:
            top_n: Return only top N analogies
            min_confidence: Minimum confidence threshold
            context: Optional context filter
            
        Returns:
            analogies: List of analogy dictionaries
        """
        # Filter by confidence and context
        filtered = [a for a in self.analogies if a["confidence"] >= min_confidence]
        
        if context is not None:
            filtered = [a for a in filtered if a["context"] == context]
        
        # Sort by confidence (descending)
        sorted_analogies = sorted(filtered, key=lambda x: x["confidence"], reverse=True)
        
        # Return top N if specified
        if top_n is not None:
            return sorted_analogies[:top_n]
        
        return sorted_analogies
    
    def get_keywords(self, min_weight=0.0):
        """
        Get keywords, optionally filtered by weight
        
        Args:
            min_weight: Minimum weight threshold
            
        Returns:
            keywords: List of keyword dictionaries
        """
        # Filter by weight
        filtered = [k for k in self.keywords if k["weight"] >= min_weight]
        
        # Sort by weight (descending)
        sorted_keywords = sorted(filtered, key=lambda x: x["weight"], reverse=True)
        
        return sorted_keywords
    
    def search_keywords(self, search_terms):
        """
        Search keywords for matching terms
        
        Args:
            search_terms: List of search terms
            
        Returns:
            match_score: Keyword match score (0-1)
        """
        if not search_terms or not self.keywords:
            return 0.0
        
        # Calculate match score
        match_count = 0
        total_weight = 0.0
        
        for keyword in self.keywords:
            keyword_text = keyword["keyword"].lower()
            keyword_weight = keyword["weight"]
            
            for term in search_terms:
                if term.lower() in keyword_text:
                    match_count += 1
                    total_weight += keyword_weight
                    break
        
        # Normalize match score
        match_score = (match_count / len(search_terms)) * (total_weight / len(self.keywords))
        
        return match_score
    
    def to_dict(self):
        """Convert the visual anchor to a dictionary for storage"""
        return {
            "id": self.id,
            "visual_type": self.visual_type,
            "title": self.title,
            "source_component": self.source_component,
            "image_path": self.image_path,
            "creation_time": self.creation_time,
            "abstract_qualities": self.abstract_qualities,
            "analogies": self.analogies,
            "keywords": self.keywords,
            "mathematical_proofs": self.mathematical_proofs,
            "simulation_results": self.simulation_results,
            "binary_signature": self.binary_signature,
            "morse_signature": self.morse_signature,
            "usage_count": self.usage_count,
            "usefulness_rating": self.usefulness_rating
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a visual anchor from a dictionary"""
        anchor = cls(
            visual_id=data["id"],
            visual_type=data["visual_type"],
            title=data["title"],
            source_component=data["source_component"],
            image_path=data["image_path"]
        )
        
        # Restore fields
        anchor.creation_time = data["creation_time"]
        anchor.abstract_qualities = data["abstract_qualities"]
        anchor.analogies = data["analogies"]
        anchor.keywords = data["keywords"]
        anchor.mathematical_proofs = data["mathematical_proofs"]
        anchor.simulation_results = data["simulation_results"]
        anchor.binary_signature = data["binary_signature"]
        anchor.morse_signature = data["morse_signature"]
        anchor.usage_count = data["usage_count"]
        anchor.usefulness_rating = data["usefulness_rating"]
        
        return anchor

class VisualAnchorLibrary:
    """
    Library for managing and searching visual anchors
    
    This class provides methods for creating, retrieving, and searching
    visual anchors, as well as generating analogies and explanations.
    """
    
    def __init__(self):
        """Initialize a new visual anchor library"""
        # Visual anchors
        self.anchors = {}
        
        # Indices for efficient searching
        self.keyword_index = {}
        self.component_index = {}
        self.type_index = {}
        self.binary_pattern_index = {}
        self.morse_pattern_index = {}
        
        # Abstract quality clusters
        self.quality_clusters = {}
        
        # Analogy templates
        self.analogy_templates = [
            "This is similar to {analogy}, where {quality} plays a crucial role.",
            "Think of this as {analogy}, which demonstrates how {quality} operates.",
            "A helpful analogy is {analogy}, which illustrates the concept of {quality}.",
            "This can be understood through the lens of {analogy}, highlighting {quality}.",
            "Like {analogy}, this shows how {quality} manifests in different contexts.",
            "This bears remarkable similarity to {analogy}, particularly in terms of {quality}.",
            "Comparable to {analogy}, this demonstrates the principle of {quality} in action.",
            "Akin to {analogy}, this reveals how {quality} functions across different domains."
        ]
        
        # Load existing anchors
        self.load_anchors()
    
    def create_anchor(self, visual_type, title, source_component=None, image_path=None):
        """
        Create a new visual anchor
        
        Args:
            visual_type: Type of visual (image, chart, diagram, simulation)
            title: Title or brief description of the visual
            source_component: Component that contains the visual
            image_path: Path to the visual image file (if applicable)
            
        Returns:
            anchor: Created VisualAnchor instance
        """
        # Generate unique ID
        visual_id = hashlib.md5(f"{visual_type}:{title}:{source_component}:{time.time()}".encode()).hexdigest()[:16]
        
        # Create anchor
        anchor = VisualAnchor(
            visual_id=visual_id,
            visual_type=visual_type,
            title=title,
            source_component=source_component,
            image_path=image_path
        )
        
        # Add to library
        self.anchors[visual_id] = anchor
        
        # Update indices
        self._update_indices(anchor)
        
        # Save anchors
        self.save_anchors()
        
        return anchor
    
    def get_anchor(self, visual_id):
        """
        Get a visual anchor by ID
        
        Args:
            visual_id: ID of the visual anchor
            
        Returns:
            anchor: VisualAnchor instance, or None if not found
        """
        return self.anchors.get(visual_id)
    
    def update_anchor(self, anchor):
        """
        Update a visual anchor in the library
        
        Args:
            anchor: VisualAnchor instance to update
            
        Returns:
            success: Whether the update was successful
        """
        if anchor.id not in self.anchors:
            return False
        
        # Update anchor
        self.anchors[anchor.id] = anchor
        
        # Update indices
        self._update_indices(anchor)
        
        # Save anchors
        self.save_anchors()
        
        return True
    
    def delete_anchor(self, visual_id):
        """
        Delete a visual anchor from the library
        
        Args:
            visual_id: ID of the visual anchor to delete
            
        Returns:
            success: Whether the deletion was successful
        """
        if visual_id not in self.anchors:
            return False
        
        # Get anchor for index removal
        anchor = self.anchors[visual_id]
        
        # Remove from indices
        self._remove_from_indices(anchor)
        
        # Remove anchor
        del self.anchors[visual_id]
        
        # Save anchors
        self.save_anchors()
        
        return True
    
    def _update_indices(self, anchor):
        """
        Update indices for a visual anchor
        
        Args:
            anchor: VisualAnchor instance
        """
        # Remove from indices first (if already present)
        self._remove_from_indices(anchor)
        
        # Add to component index
        if anchor.source_component:
            if anchor.source_component not in self.component_index:
                self.component_index[anchor.source_component] = []
            self.component_index[anchor.source_component].append(anchor.id)
        
        # Add to type index
        if anchor.visual_type not in self.type_index:
            self.type_index[anchor.visual_type] = []
        self.type_index[anchor.visual_type].append(anchor.id)
        
        # Add to keyword index
        for keyword_data in anchor.keywords:
            keyword = keyword_data["keyword"].lower()
            if keyword not in self.keyword_index:
                self.keyword_index[keyword] = []
            self.keyword_index[keyword].append((anchor.id, keyword_data["weight"]))
        
        # Add to binary pattern index
        prefix = anchor.binary_signature[:4]
        if prefix not in self.binary_pattern_index:
            self.binary_pattern_index[prefix] = []
        self.binary_pattern_index[prefix].append(anchor.id)
        
        # Add to morse pattern index
        if "/" in anchor.morse_signature:
            prefix = anchor.morse_signature.split("/")[0]
            if prefix not in self.morse_pattern_index:
                self.morse_pattern_index[prefix] = []
            self.morse_pattern_index[prefix].append(anchor.id)
    
    def _remove_from_indices(self, anchor):
        """
        Remove a visual anchor from indices
        
        Args:
            anchor: VisualAnchor instance
        """
        # Remove from component index
        if anchor.source_component and anchor.source_component in self.component_index:
            if anchor.id in self.component_index[anchor.source_component]:
                self.component_index[anchor.source_component].remove(anchor.id)
        
        # Remove from type index
        if anchor.visual_type in self.type_index:
            if anchor.id in self.type_index[anchor.visual_type]:
                self.type_index[anchor.visual_type].remove(anchor.id)
        
        # Remove from keyword index
        for keyword_data in anchor.keywords:
            keyword = keyword_data["keyword"].lower()
            if keyword in self.keyword_index:
                self.keyword_index[keyword] = [
                    (aid, weight) for aid, weight in self.keyword_index[keyword]
                    if aid != anchor.id
                ]
        
        # Remove from binary pattern index
        prefix = anchor.binary_signature[:4]
        if prefix in self.binary_pattern_index:
            if anchor.id in self.binary_pattern_index[prefix]:
                self.binary_pattern_index[prefix].remove(anchor.id)
        
        # Remove from morse pattern index
        if "/" in anchor.morse_signature:
            prefix = anchor.morse_signature.split("/")[0]
            if prefix in self.morse_pattern_index:
                if anchor.id in self.morse_pattern_index[prefix]:
                    self.morse_pattern_index[prefix].remove(anchor.id)
    
    def search_by_keywords(self, keywords, limit=10):
        """
        Search for visual anchors by keywords
        
        Args:
            keywords: List of keywords to search for
            limit: Maximum number of results to return
            
        Returns:
            results: List of (anchor_id, score) tuples
        """
        if not keywords:
            return []
        
        # Score each anchor
        scores = {}
        
        for keyword in keywords:
            keyword = keyword.lower()
            if keyword in self.keyword_index:
                for anchor_id, weight in self.keyword_index[keyword]:
                    if anchor_id not in scores:
                        scores[anchor_id] = 0.0
                    scores[anchor_id] += weight
        
        # Sort by score (descending)
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        # Limit results
        return sorted_scores[:limit]
    
    def search_by_component(self, component_name):
        """
        Search for visual anchors by component
        
        Args:
            component_name: Name of the component
            
        Returns:
            results: List of anchor IDs
        """
        return self.component_index.get(component_name, [])
    
    def search_by_visual_type(self, visual_type):
        """
        Search for visual anchors by visual type
        
        Args:
            visual_type: Type of visual
            
        Returns:
            results: List of anchor IDs
        """
        return self.type_index.get(visual_type, [])
    
    def search_by_binary_pattern(self, pattern_fragment):
        """
        Search for visual anchors by binary pattern
        
        Args:
            pattern_fragment: Binary pattern fragment
            
        Returns:
            results: List of anchor IDs
        """
        results = []
        
        # Check prefix matches
        if len(pattern_fragment) >= 4:
            prefix = pattern_fragment[:4]
            if prefix in self.binary_pattern_index:
                results.extend(self.binary_pattern_index[prefix])
        
        # Check pattern matches for all anchors
        for anchor_id, anchor in self.anchors.items():
            if pattern_fragment in anchor.binary_signature and anchor_id not in results:
                results.append(anchor_id)
        
        return results
    
    def search_by_morse_pattern(self, pattern_fragment):
        """
        Search for visual anchors by morse pattern
        
        Args:
            pattern_fragment: Morse pattern fragment
            
        Returns:
            results: List of anchor IDs
        """
        results = []
        
        # Check prefix matches
        if "/" in pattern_fragment:
            prefix = pattern_fragment.split("/")[0]
            if prefix in self.morse_pattern_index:
                results.extend(self.morse_pattern_index[prefix])
        
        # Check pattern matches for all anchors
        for anchor_id, anchor in self.anchors.items():
            if pattern_fragment in anchor.morse_signature and anchor_id not in results:
                results.append(anchor_id)
        
        return results
    
    def find_analogies_for_concept(self, concept, context=None, limit=5):
        """
        Find analogies for a concept
        
        Args:
            concept: Concept to find analogies for
            context: Optional context for the analogies
            limit: Maximum number of analogies to return
            
        Returns:
            analogies: List of (anchor_id, analogy) tuples
        """
        # Search for relevant anchors by keywords
        search_terms = concept.split() + [concept]
        relevant_anchors = self.search_by_keywords(search_terms)
        
        analogies = []
        
        # Extract analogies from anchors
        for anchor_id, _ in relevant_anchors:
            anchor = self.get_anchor(anchor_id)
            if anchor:
                # Get analogies from anchor
                anchor_analogies = anchor.get_analogies(context=context)
                
                # Add to results
                for analogy_data in anchor_analogies:
                    analogies.append((
                        anchor_id,
                        analogy_data["analogy"],
                        analogy_data["confidence"]
                    ))
        
        # Sort by confidence
        analogies.sort(key=lambda x: x[2], reverse=True)
        
        # Limit results
        return analogies[:limit]
    
    def generate_analogical_explanation(self, concept, context=None):
        """
        Generate an analogical explanation for a concept
        
        Args:
            concept: Concept to explain
            context: Optional context for the explanation
            
        Returns:
            explanation: Analogical explanation
        """
        # Find analogies for the concept
        analogies = self.find_analogies_for_concept(concept, context)
        
        if not analogies:
            return f"No analogies found for the concept: {concept}"
        
        # Select an analogy
        anchor_id, analogy_text, _ = random.choice(analogies)
        anchor = self.get_anchor(anchor_id)
        
        # Get abstract qualities
        qualities = anchor.get_abstract_qualities(top_n=3)
        
        if not qualities:
            return f"The concept {concept} is like {analogy_text}."
        
        # Select a quality
        quality = random.choice(qualities)["quality"]
        
        # Select an analogy template
        template = random.choice(self.analogy_templates)
        
        # Fill in the template
        explanation = template.format(analogy=analogy_text, quality=quality)
        
        return explanation
    
    def find_mathematical_proofs(self, concept, limit=5):
        """
        Find mathematical proofs related to a concept
        
        Args:
            concept: Concept to find proofs for
            limit: Maximum number of proofs to return
            
        Returns:
            proofs: List of (anchor_id, proof) tuples
        """
        # Search for relevant anchors by keywords
        search_terms = concept.split() + [concept]
        relevant_anchors = self.search_by_keywords(search_terms)
        
        proofs = []
        
        # Extract proofs from anchors
        for anchor_id, _ in relevant_anchors:
            anchor = self.get_anchor(anchor_id)
            if anchor and anchor.mathematical_proofs:
                # Add to results
                for proof in anchor.mathematical_proofs:
                    proofs.append((
                        anchor_id,
                        proof
                    ))
        
        # Sort by timestamp (newest first)
        proofs.sort(key=lambda x: x[1]["timestamp"], reverse=True)
        
        # Limit results
        return proofs[:limit]
    
    def find_simulation_results(self, concept, limit=5):
        """
        Find simulation results related to a concept
        
        Args:
            concept: Concept to find simulation results for
            limit: Maximum number of results to return
            
        Returns:
            results: List of (anchor_id, result) tuples
        """
        # Search for relevant anchors by keywords
        search_terms = concept.split() + [concept]
        relevant_anchors = self.search_by_keywords(search_terms)
        
        results = []
        
        # Extract simulation results from anchors
        for anchor_id, _ in relevant_anchors:
            anchor = self.get_anchor(anchor_id)
            if anchor and anchor.simulation_results:
                # Add to results
                for result in anchor.simulation_results:
                    results.append((
                        anchor_id,
                        result
                    ))
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x[1]["timestamp"], reverse=True)
        
        # Limit results
        return results[:limit]
    
    def suggest_visual_anchors(self, query, limit=5):
        """
        Suggest visual anchors for a query
        
        Args:
            query: Query text
            limit: Maximum number of suggestions to return
            
        Returns:
            suggestions: List of (anchor_id, score) tuples
        """
        # Extract keywords from query
        words = query.split()
        keywords = [word for word in words if len(word) > 3 and word.lower() not in [
            "what", "when", "where", "which", "how", "does", "about", "with", "from"
        ]]
        
        # Search by keywords
        keyword_matches = self.search_by_keywords(keywords)
        
        # Convert query to binary and morse patterns
        visual_interpreter = get_visual_interpreter()
        binary_query = hashlib.md5(query.encode()).hexdigest()[:8]
        
        # Generate morse pattern
        words = query.split()
        word_patterns = []
        
        for word in words[:3]:  # Use first 3 words
            # Simple hash-based encoding
            word_hash = sum(ord(c) for c in word) % 4
            if word_hash == 0:
                word_patterns.append("..")
            elif word_hash == 1:
                word_patterns.append(".-")
            elif word_hash == 2:
                word_patterns.append("-.")
            else:
                word_patterns.append("--")
        
        morse_query = "".join(word_patterns)
        
        # Search by patterns
        binary_matches = self.search_by_binary_pattern(binary_query)
        morse_matches = self.search_by_morse_pattern(morse_query)
        
        # Combine results with scores
        combined_scores = {}
        
        # Add keyword matches
        for anchor_id, score in keyword_matches:
            combined_scores[anchor_id] = score * 0.6  # 60% weight
        
        # Add binary matches
        for anchor_id in binary_matches:
            if anchor_id in combined_scores:
                combined_scores[anchor_id] += 0.2  # 20% weight
            else:
                combined_scores[anchor_id] = 0.2
        
        # Add morse matches
        for anchor_id in morse_matches:
            if anchor_id in combined_scores:
                combined_scores[anchor_id] += 0.2  # 20% weight
            else:
                combined_scores[anchor_id] = 0.2
        
        # Sort by score (descending)
        sorted_scores = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
        
        # Limit results
        return sorted_scores[:limit]
    
    def save_anchors(self):
        """Save visual anchors to file"""
        try:
            # Ensure data directory exists
            os.makedirs("./data/visual_anchors", exist_ok=True)
            
            # Save anchors
            anchor_data = {
                anchor_id: anchor.to_dict()
                for anchor_id, anchor in self.anchors.items()
            }
            
            with open("./data/visual_anchors/anchors.json", "w") as f:
                json.dump(anchor_data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving visual anchors: {e}")
            return False
    
    def load_anchors(self):
        """Load visual anchors from file"""
        try:
            # Ensure data directory exists
            os.makedirs("./data/visual_anchors", exist_ok=True)
            
            # Check if file exists
            if not os.path.exists("./data/visual_anchors/anchors.json"):
                return False
            
            # Load anchors
            with open("./data/visual_anchors/anchors.json", "r") as f:
                anchor_data = json.load(f)
            
            # Create anchors
            self.anchors = {}
            for anchor_id, data in anchor_data.items():
                self.anchors[anchor_id] = VisualAnchor.from_dict(data)
            
            # Rebuild indices
            for anchor in self.anchors.values():
                self._update_indices(anchor)
            
            return True
        except Exception as e:
            print(f"Error loading visual anchors: {e}")
            return False
    
    def get_anchor_count(self):
        """Get the number of anchors in the library"""
        return len(self.anchors)
    
    def get_all_anchor_ids(self):
        """Get all anchor IDs in the library"""
        return list(self.anchors.keys())
    
    def get_anchor_types(self):
        """Get all visual types in the library"""
        return list(self.type_index.keys())
    
    def get_anchor_components(self):
        """Get all source components in the library"""
        return list(self.component_index.keys())

# Singleton instance
_anchor_library = None

def get_anchor_library():
    """
    Get the visual anchor library instance
    
    Returns:
        library: VisualAnchorLibrary instance
    """
    global _anchor_library
    
    if _anchor_library is None:
        _anchor_library = VisualAnchorLibrary()
    
    return _anchor_library


class ValidationComparer:
    """
    System for comparing local deterministic simulation results with API responses
    
    This class provides methods for validating AI responses by comparing local
    simulation results with API-generated responses, calculating similarity scores,
    and identifying areas of agreement and discrepancy.
    """
    
    def __init__(self):
        """Initialize a new validation comparer"""
        # Local validation scores
        self.local_scores = {}
        
        # API validation scores
        self.api_scores = {}
        
        # Comparison history
        self.comparisons = []
        
        # Default comparison weights
        self.comparison_weights = {
            "mathematical_validation": 0.4,
            "theoretical_validation": 0.3,
            "notational_validation": 0.2,
            "factual_accuracy": 0.1
        }
    
    def add_local_validation(self, response_id, validation_scores):
        """
        Add local validation scores for a response
        
        Args:
            response_id: ID of the response
            validation_scores: Validation scores dictionary
        """
        self.local_scores[response_id] = validation_scores
    
    def add_api_validation(self, response_id, validation_scores):
        """
        Add API validation scores for a response
        
        Args:
            response_id: ID of the response
            validation_scores: Validation scores dictionary
        """
        self.api_scores[response_id] = validation_scores
    
    def compare_validations(self, response_id, weights=None):
        """
        Compare local and API validations for a response
        
        Args:
            response_id: ID of the response
            weights: Optional custom comparison weights
            
        Returns:
            comparison: Comparison results dictionary
        """
        # Check if validations exist
        if response_id not in self.local_scores or response_id not in self.api_scores:
            return None
        
        # Get validation scores
        local = self.local_scores[response_id]
        api = self.api_scores[response_id]
        
        # Use default weights if not specified
        if weights is None:
            weights = self.comparison_weights
        
        # Calculate weighted scores
        local_weighted = 0.0
        api_weighted = 0.0
        
        for metric, weight in weights.items():
            if metric in local and metric in api:
                local_weighted += local[metric] * weight
                api_weighted += api[metric] * weight
        
        # Calculate similarity score
        similarity = 1.0 - abs(local_weighted - api_weighted)
        
        # Identify areas of agreement and discrepancy
        agreements = []
        discrepancies = []
        
        for metric in set(local.keys()).intersection(api.keys()):
            difference = abs(local[metric] - api[metric])
            
            if difference < 0.1:
                agreements.append({
                    "metric": metric,
                    "local_score": local[metric],
                    "api_score": api[metric],
                    "difference": difference
                })
            elif difference > 0.3:
                discrepancies.append({
                    "metric": metric,
                    "local_score": local[metric],
                    "api_score": api[metric],
                    "difference": difference
                })
        
        # Create comparison result
        comparison = {
            "response_id": response_id,
            "timestamp": time.time(),
            "local_weighted": local_weighted,
            "api_weighted": api_weighted,
            "similarity": similarity,
            "agreements": agreements,
            "discrepancies": discrepancies,
            "weights": weights
        }
        
        # Add to history
        self.comparisons.append(comparison)
        
        return comparison
    
    def get_comparison_history(self, limit=None):
        """
        Get comparison history
        
        Args:
            limit: Optional limit on number of comparisons to return
            
        Returns:
            history: List of comparison dictionaries
        """
        # Sort by timestamp (newest first)
        sorted_history = sorted(self.comparisons, key=lambda x: x["timestamp"], reverse=True)
        
        # Apply limit if specified
        if limit is not None:
            return sorted_history[:limit]
        
        return sorted_history

# Singleton instance
_validation_comparer = None

def get_validation_comparer():
    """
    Get the validation comparer instance
    
    Returns:
        comparer: ValidationComparer instance
    """
    global _validation_comparer
    
    if _validation_comparer is None:
        _validation_comparer = ValidationComparer()
    
    return _validation_comparer


def render_visual_anchor_manager():
    """Render the Visual Anchor Manager interface"""
    st.title("🖼️ Visual Anchor Manager")
    
    # Get the visual anchor library
    library = get_anchor_library()
    
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Create Anchors", 
        "Explore Anchors", 
        "Analogical Reasoner",
        "Validation Comparer"
    ])
    
    # Create Anchors tab
    with tab1:
        st.header("Create Visual Anchors")
        
        st.markdown("""
        Create visual anchors by associating abstract qualities, analogies, and keywords
        with visual elements in the application. These anchors enable the AI to generate
        rich explanations using analogous reasoning and abstract correlations.
        """)
        
        # Visual type selection
        visual_type = st.selectbox(
            "Visual Type",
            options=["Image", "Chart", "Diagram", "Simulation"],
            key="create_type"
        )
        
        # Title
        title = st.text_input("Title", placeholder="A descriptive title for the visual")
        
        # Source component
        source_component = st.text_input("Source Component (optional)", placeholder="Component name where the visual appears")
        
        # Image upload (for image type)
        image_path = None
        if visual_type.lower() == "image":
            uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])
            
            if uploaded_file is not None:
                # Display the uploaded image
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image", use_column_width=True)
                
                # Save the image
                os.makedirs("./data/visual_anchors/images", exist_ok=True)
                image_path = f"./data/visual_anchors/images/{uploaded_file.name}"
                image.save(image_path)
        
        # Create anchor button
        if st.button("Create Anchor"):
            if title:
                # Create anchor
                anchor = library.create_anchor(
                    visual_type=visual_type.lower(),
                    title=title,
                    source_component=source_component,
                    image_path=image_path
                )
                
                st.success(f"Visual anchor created with ID: {anchor.id}")
                
                # Show anchor details
                st.markdown("### Anchor Details")
                st.markdown(f"**ID:** {anchor.id}")
                st.markdown(f"**Type:** {anchor.visual_type}")
                st.markdown(f"**Title:** {anchor.title}")
                if anchor.source_component:
                    st.markdown(f"**Source Component:** {anchor.source_component}")
                
                # Show pattern signatures
                st.markdown("### Pattern Signatures")
                st.code(f"Binary: {anchor.binary_signature}")
                st.code(f"Morse: {anchor.morse_signature}")
                
                # Continue to add properties
                st.markdown("### Add Properties")
                st.info("Use the 'Explore Anchors' tab to add abstract qualities, analogies, and keywords to this anchor.")
            else:
                st.error("Please provide a title for the visual anchor.")
        
        # Existing anchors
        st.markdown("---")
        st.subheader("Existing Anchors")
        
        anchor_count = library.get_anchor_count()
        st.markdown(f"There are currently **{anchor_count}** visual anchors in the library.")
        
        # Show latest anchors
        if anchor_count > 0:
            latest_anchors = []
            for anchor_id in library.get_all_anchor_ids():
                anchor = library.get_anchor(anchor_id)
                latest_anchors.append((anchor_id, anchor.title, anchor.creation_time))
            
            # Sort by creation time (newest first)
            latest_anchors.sort(key=lambda x: x[2], reverse=True)
            
            # Display latest 5 anchors
            for anchor_id, title, _ in latest_anchors[:5]:
                st.markdown(f"- **{title}** (ID: `{anchor_id}`)")
    
    # Explore Anchors tab
    with tab2:
        st.header("Explore Visual Anchors")
        
        # Search box
        search_query = st.text_input("Search for anchors", placeholder="Enter keywords or anchor ID")
        
        if search_query:
            # Check if it's an anchor ID
            anchor = library.get_anchor(search_query)
            
            if anchor:
                # Display anchor details
                display_anchor(anchor, library)
            else:
                # Search by keywords
                search_terms = search_query.split()
                matches = library.search_by_keywords(search_terms)
                
                if matches:
                    st.success(f"Found {len(matches)} matching anchors")
                    
                    # Display matches
                    for anchor_id, score in matches:
                        anchor = library.get_anchor(anchor_id)
                        if anchor:
                            with st.expander(f"{anchor.title} (Score: {score:.2f})"):
                                display_anchor(anchor, library)
                else:
                    st.info("No matching anchors found")
        else:
            # Browse by type
            st.subheader("Browse by Type")
            
            # Get all visual types
            types = library.get_anchor_types()
            
            if types:
                selected_type = st.selectbox("Select Visual Type", [""] + types)
                
                if selected_type:
                    # Get anchors of selected type
                    anchor_ids = library.search_by_visual_type(selected_type)
                    
                    if anchor_ids:
                        st.success(f"Found {len(anchor_ids)} anchors of type '{selected_type}'")
                        
                        # Display anchors
                        for anchor_id in anchor_ids:
                            anchor = library.get_anchor(anchor_id)
                            if anchor:
                                with st.expander(anchor.title):
                                    display_anchor(anchor, library)
                    else:
                        st.info(f"No anchors of type '{selected_type}' found")
            else:
                st.info("No visual anchors have been created yet")
    
    # Analogical Reasoner tab
    with tab3:
        st.header("Analogical Reasoner")
        
        st.markdown("""
        This tool uses the visual anchor library to generate analogical explanations
        for concepts. Enter a concept to find analogies and generate explanations.
        """)
        
        # Concept input
        concept = st.text_input("Concept", placeholder="Enter a concept to find analogies for")
        
        # Context input
        context = st.text_input("Context (optional)", placeholder="Enter a context for the analogies")
        
        if concept:
            # Find analogies
            analogies = library.find_analogies_for_concept(concept, context)
            
            if analogies:
                st.success(f"Found {len(analogies)} analogies for '{concept}'")
                
                # Generate explanation
                explanation = library.generate_analogical_explanation(concept, context)
                
                st.markdown("### Analogical Explanation")
                st.markdown(f"**{explanation}**")
                
                # Display analogies
                st.markdown("### Found Analogies")
                for i, (anchor_id, analogy, confidence) in enumerate(analogies):
                    anchor = library.get_anchor(anchor_id)
                    if anchor:
                        st.markdown(f"{i+1}. **{analogy}** (from '{anchor.title}', confidence: {confidence:.2f})")
            else:
                st.info(f"No analogies found for '{concept}'")
                
                # Suggest adding analogies
                st.markdown("### Add New Analogies")
                st.markdown("You can create visual anchors with analogies related to this concept.")
                
                # Visual type selection for quick creation
                with st.expander("Create Anchor with Analogy"):
                    # Visual type selection
                    quick_type = st.selectbox(
                        "Visual Type",
                        options=["Image", "Chart", "Diagram", "Simulation"],
                        key="quick_type"
                    )
                    
                    # Title
                    quick_title = st.text_input("Title", placeholder="A descriptive title for the visual", key="quick_title")
                    
                    # Analogy
                    quick_analogy = st.text_input("Analogy", placeholder="An analogy that explains the concept", key="quick_analogy")
                    
                    # Create button
                    if st.button("Create with Analogy"):
                        if quick_title and quick_analogy:
                            # Create anchor
                            anchor = library.create_anchor(
                                visual_type=quick_type.lower(),
                                title=quick_title,
                                source_component=None
                            )
                            
                            # Add analogy
                            anchor.add_analogy(quick_analogy, context=context)
                            
                            # Add concept as keyword
                            anchor.add_keyword(concept, weight=1.0)
                            
                            # Update anchor
                            library.update_anchor(anchor)
                            
                            st.success(f"Created anchor '{quick_title}' with analogy for '{concept}'")
                        else:
                            st.error("Please provide a title and analogy")
            
            # Find mathematical proofs
            proofs = library.find_mathematical_proofs(concept)
            
            if proofs:
                st.markdown("### Mathematical Proofs")
                
                for i, (anchor_id, proof) in enumerate(proofs):
                    anchor = library.get_anchor(anchor_id)
                    if anchor:
                        with st.expander(f"{i+1}. {proof['title']} (from '{anchor.title}')"):
                            st.markdown(f"**Content:** {proof['content']}")
                            if proof['reference']:
                                st.markdown(f"**Reference:** {proof['reference']}")
            
            # Find simulation results
            results = library.find_simulation_results(concept)
            
            if results:
                st.markdown("### Simulation Results")
                
                for i, (anchor_id, result) in enumerate(results):
                    anchor = library.get_anchor(anchor_id)
                    if anchor:
                        with st.expander(f"{i+1}. {result['title']} (from '{anchor.title}')"):
                            st.markdown(f"**Data:** {result['data']}")
                            if result['parameters']:
                                st.markdown(f"**Parameters:** {result['parameters']}")
    
    # Validation Comparer tab
    with tab4:
        st.header("Validation Comparer")
        
        st.markdown("""
        This tool compares local deterministic simulation results with API responses,
        calculating similarity scores and identifying areas of agreement and discrepancy.
        """)
        
        # Get validation comparer
        comparer = get_validation_comparer()
        
        # Input form
        st.subheader("Add Validation Scores")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Local validation scores
            st.markdown("### Local Validation")
            
            response_id = st.text_input("Response ID", placeholder="A unique identifier for the response")
            mathematical_local = st.slider("Mathematical Validation (Local)", 0.0, 1.0, 0.5, 0.01)
            theoretical_local = st.slider("Theoretical Validation (Local)", 0.0, 1.0, 0.5, 0.01)
            notational_local = st.slider("Notational Validation (Local)", 0.0, 1.0, 0.5, 0.01)
            factual_local = st.slider("Factual Accuracy (Local)", 0.0, 1.0, 0.5, 0.01)
            
            # Add local button
            if st.button("Add Local Validation"):
                if response_id:
                    # Create validation scores
                    local_scores = {
                        "mathematical_validation": mathematical_local,
                        "theoretical_validation": theoretical_local,
                        "notational_validation": notational_local,
                        "factual_accuracy": factual_local
                    }
                    
                    # Add to comparer
                    comparer.add_local_validation(response_id, local_scores)
                    
                    st.success(f"Added local validation scores for '{response_id}'")
                else:
                    st.error("Please provide a response ID")
        
        with col2:
            # API validation scores
            st.markdown("### API Validation")
            
            mathematical_api = st.slider("Mathematical Validation (API)", 0.0, 1.0, 0.5, 0.01)
            theoretical_api = st.slider("Theoretical Validation (API)", 0.0, 1.0, 0.5, 0.01)
            notational_api = st.slider("Notational Validation (API)", 0.0, 1.0, 0.5, 0.01)
            factual_api = st.slider("Factual Accuracy (API)", 0.0, 1.0, 0.5, 0.01)
            
            # Add API button
            if st.button("Add API Validation"):
                if response_id:
                    # Create validation scores
                    api_scores = {
                        "mathematical_validation": mathematical_api,
                        "theoretical_validation": theoretical_api,
                        "notational_validation": notational_api,
                        "factual_accuracy": factual_api
                    }
                    
                    # Add to comparer
                    comparer.add_api_validation(response_id, api_scores)
                    
                    st.success(f"Added API validation scores for '{response_id}'")
                else:
                    st.error("Please provide a response ID")
        
        # Compare button
        if st.button("Compare Validations"):
            if response_id:
                # Compare validations
                comparison = comparer.compare_validations(response_id)
                
                if comparison:
                    st.markdown("### Comparison Results")
                    
                    # Display similarity score
                    similarity = comparison["similarity"]
                    color = "green" if similarity > 0.8 else "orange" if similarity > 0.6 else "red"
                    st.markdown(f"**Similarity Score:** <span style='color:{color};'>{similarity:.2f}</span>", unsafe_allow_html=True)
                    
                    # Display weighted scores
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric("Local Weighted Score", f"{comparison['local_weighted']:.2f}")
                    
                    with col2:
                        st.metric("API Weighted Score", f"{comparison['api_weighted']:.2f}")
                    
                    # Display agreements
                    if comparison["agreements"]:
                        st.markdown("#### Areas of Agreement")
                        for agreement in comparison["agreements"]:
                            st.markdown(f"- **{agreement['metric']}**: Local: {agreement['local_score']:.2f}, API: {agreement['api_score']:.2f}")
                    
                    # Display discrepancies
                    if comparison["discrepancies"]:
                        st.markdown("#### Areas of Discrepancy")
                        for discrepancy in comparison["discrepancies"]:
                            st.markdown(f"- **{discrepancy['metric']}**: Local: {discrepancy['local_score']:.2f}, API: {discrepancy['api_score']:.2f} (Difference: {discrepancy['difference']:.2f})")
                else:
                    st.error("Validation scores for both local and API must be added first")
            else:
                st.error("Please provide a response ID")
        
        # Comparison history
        st.markdown("---")
        st.subheader("Comparison History")
        
        history = comparer.get_comparison_history()
        
        if history:
            for i, comparison in enumerate(history[:5]):  # Show last 5 comparisons
                with st.expander(f"Comparison {i+1} for '{comparison['response_id']}'"):
                    # Display similarity score
                    similarity = comparison["similarity"]
                    color = "green" if similarity > 0.8 else "orange" if similarity > 0.6 else "red"
                    st.markdown(f"**Similarity Score:** <span style='color:{color};'>{similarity:.2f}</span>", unsafe_allow_html=True)
                    
                    # Display weighted scores
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric("Local Weighted Score", f"{comparison['local_weighted']:.2f}")
                    
                    with col2:
                        st.metric("API Weighted Score", f"{comparison['api_weighted']:.2f}")
        else:
            st.info("No comparison history yet")

def display_anchor(anchor, library):
    """
    Display a visual anchor
    
    Args:
        anchor: VisualAnchor instance
        library: VisualAnchorLibrary instance
    """
    # Display basic information
    st.markdown(f"**ID:** `{anchor.id}`")
    st.markdown(f"**Type:** {anchor.visual_type}")
    st.markdown(f"**Title:** {anchor.title}")
    
    if anchor.source_component:
        st.markdown(f"**Source Component:** {anchor.source_component}")
    
    # Display image if available
    if anchor.image_path and os.path.exists(anchor.image_path):
        try:
            image = Image.open(anchor.image_path)
            st.image(image, caption=anchor.title, use_column_width=True)
        except Exception as e:
            st.error(f"Error loading image: {e}")
    
    # Metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Usage Count", anchor.usage_count)
    
    with col2:
        st.metric("Usefulness Rating", f"{anchor.usefulness_rating:.2f}")
    
    with col3:
        abstract_count = len(anchor.abstract_qualities)
        analogy_count = len(anchor.analogies)
        keyword_count = len(anchor.keywords)
        st.metric("Properties", f"{abstract_count + analogy_count + keyword_count}")
    
    # Properties
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Abstract Qualities", 
        "Analogies", 
        "Keywords",
        "Mathematical Proofs",
        "Simulation Results"
    ])
    
    # Abstract Qualities tab
    with tab1:
        st.markdown("### Abstract Qualities")
        
        # Display existing qualities
        if anchor.abstract_qualities:
            for i, quality in enumerate(anchor.abstract_qualities):
                st.markdown(f"{i+1}. **{quality['quality']}** (Confidence: {quality['confidence']:.2f})")
        else:
            st.info("No abstract qualities yet")
        
        # Add quality form
        with st.expander("Add Abstract Quality"):
            quality_text = st.text_input("Quality", placeholder="An abstract quality of the visual", key=f"quality_{anchor.id}")
            quality_confidence = st.slider("Confidence", 0.0, 1.0, 1.0, 0.01, key=f"quality_conf_{anchor.id}")
            
            if st.button("Add Quality", key=f"add_quality_{anchor.id}"):
                if quality_text:
                    # Add quality
                    anchor.add_abstract_quality(quality_text, quality_confidence)
                    
                    # Update anchor
                    library.update_anchor(anchor)
                    
                    st.success(f"Added abstract quality: {quality_text}")
                    st.rerun()
                else:
                    st.error("Please enter a quality")
    
    # Analogies tab
    with tab2:
        st.markdown("### Analogies")
        
        # Display existing analogies
        if anchor.analogies:
            for i, analogy in enumerate(anchor.analogies):
                context_text = f" (Context: {analogy['context']})" if analogy['context'] else ""
                st.markdown(f"{i+1}. **{analogy['analogy']}**{context_text} (Confidence: {analogy['confidence']:.2f})")
        else:
            st.info("No analogies yet")
        
        # Add analogy form
        with st.expander("Add Analogy"):
            analogy_text = st.text_input("Analogy", placeholder="An analogous description or explanation", key=f"analogy_{anchor.id}")
            analogy_context = st.text_input("Context (optional)", placeholder="Context for the analogy", key=f"analogy_ctx_{anchor.id}")
            analogy_confidence = st.slider("Confidence", 0.0, 1.0, 1.0, 0.01, key=f"analogy_conf_{anchor.id}")
            
            if st.button("Add Analogy", key=f"add_analogy_{anchor.id}"):
                if analogy_text:
                    # Add analogy
                    anchor.add_analogy(analogy_text, analogy_context, analogy_confidence)
                    
                    # Update anchor
                    library.update_anchor(anchor)
                    
                    st.success(f"Added analogy: {analogy_text}")
                    st.rerun()
                else:
                    st.error("Please enter an analogy")
    
    # Keywords tab
    with tab3:
        st.markdown("### Keywords")
        
        # Display existing keywords
        if anchor.keywords:
            for i, keyword in enumerate(anchor.keywords):
                st.markdown(f"{i+1}. **{keyword['keyword']}** (Weight: {keyword['weight']:.2f})")
        else:
            st.info("No keywords yet")
        
        # Add keyword form
        with st.expander("Add Keyword"):
            keyword_text = st.text_input("Keyword", placeholder="A keyword for searching and indexing", key=f"keyword_{anchor.id}")
            keyword_weight = st.slider("Weight", 0.0, 1.0, 1.0, 0.01, key=f"keyword_weight_{anchor.id}")
            
            if st.button("Add Keyword", key=f"add_keyword_{anchor.id}"):
                if keyword_text:
                    # Add keyword
                    anchor.add_keyword(keyword_text, keyword_weight)
                    
                    # Update anchor
                    library.update_anchor(anchor)
                    
                    st.success(f"Added keyword: {keyword_text}")
                    st.rerun()
                else:
                    st.error("Please enter a keyword")
    
    # Mathematical Proofs tab
    with tab4:
        st.markdown("### Mathematical Proofs")
        
        # Display existing proofs
        if anchor.mathematical_proofs:
            for i, proof in enumerate(anchor.mathematical_proofs):
                with st.expander(f"{i+1}. {proof['title']}"):
                    st.markdown(f"**Content:** {proof['content']}")
                    if proof['reference']:
                        st.markdown(f"**Reference:** {proof['reference']}")
        else:
            st.info("No mathematical proofs yet")
        
        # Add proof form
        with st.expander("Add Mathematical Proof"):
            proof_title = st.text_input("Title", placeholder="Title of the proof", key=f"proof_title_{anchor.id}")
            proof_content = st.text_area("Content", placeholder="Content of the proof", key=f"proof_content_{anchor.id}")
            proof_reference = st.text_input("Reference (optional)", placeholder="Reference to source", key=f"proof_ref_{anchor.id}")
            
            if st.button("Add Proof", key=f"add_proof_{anchor.id}"):
                if proof_title and proof_content:
                    # Add proof
                    anchor.add_mathematical_proof(proof_title, proof_content, proof_reference)
                    
                    # Update anchor
                    library.update_anchor(anchor)
                    
                    st.success(f"Added mathematical proof: {proof_title}")
                    st.rerun()
                else:
                    st.error("Please enter a title and content")
    
    # Simulation Results tab
    with tab5:
        st.markdown("### Simulation Results")
        
        # Display existing results
        if anchor.simulation_results:
            for i, result in enumerate(anchor.simulation_results):
                with st.expander(f"{i+1}. {result['title']}"):
                    st.markdown(f"**Data:** {result['data']}")
                    if result['parameters']:
                        st.markdown(f"**Parameters:** {result['parameters']}")
        else:
            st.info("No simulation results yet")
        
        # Add result form
        with st.expander("Add Simulation Result"):
            result_title = st.text_input("Title", placeholder="Title of the simulation result", key=f"result_title_{anchor.id}")
            result_data = st.text_area("Data", placeholder="Simulation result data", key=f"result_data_{anchor.id}")
            result_parameters = st.text_area("Parameters (optional)", placeholder="Simulation parameters", key=f"result_params_{anchor.id}")
            
            if st.button("Add Result", key=f"add_result_{anchor.id}"):
                if result_title and result_data:
                    # Add result
                    anchor.add_simulation_result(result_title, result_data, result_parameters)
                    
                    # Update anchor
                    library.update_anchor(anchor)
                    
                    st.success(f"Added simulation result: {result_title}")
                    st.rerun()
                else:
                    st.error("Please enter a title and data")
    
    # Delete anchor
    st.markdown("---")
    if st.button("Delete Anchor", key=f"delete_{anchor.id}"):
        # Confirm deletion
        if st.checkbox("Confirm deletion", key=f"confirm_{anchor.id}"):
            # Delete anchor
            success = library.delete_anchor(anchor.id)
            
            if success:
                st.success(f"Deleted anchor: {anchor.title}")
                st.rerun()
            else:
                st.error(f"Failed to delete anchor: {anchor.title}")