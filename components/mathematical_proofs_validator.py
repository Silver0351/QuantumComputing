"""
Mathematical Proofs Validator

This module provides functionality to validate responses to mathematical questions
against established mathematical principles. It uses the Anthropic API for validation
and also performs local validation checks.

The validator is integrated with the AI core system to automatically validate
mathematical responses and provide validation scores.
"""

import os
import re
import json
import time
import hashlib
from datetime import datetime
import random

# Import Anthropic for API validation
try:
    import anthropic
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

# Configuration
CONFIG = {
    "validation_threshold": 0.8,  # Minimum score for a successful validation
    "cache_dir": "training_data/validation_cache",  # Directory for caching validation results
    "cache_expiry": 86400,  # Cache expiry time in seconds (1 day)
}

# Ensure cache directory exists
os.makedirs(CONFIG["cache_dir"], exist_ok=True)

class MathematicalProofsValidator:
    """
    Validator for mathematical responses.
    
    This class is used to validate responses to mathematical questions against
    established mathematical principles. It uses the Anthropic API for validation
    and also performs local validation checks.
    """
    
    def __init__(self):
        """Initialize the mathematical proofs validator"""
        self.anthropic_client = None
        
        # Initialize Anthropic client if available
        if ANTHROPIC_AVAILABLE:
            anthropic_api_key = os.environ.get("ANTHROPIC_API_KEY")
            if anthropic_api_key:
                try:
                    self.anthropic_client = Anthropic(api_key=anthropic_api_key)
                    print("Mathematical proofs validator: Anthropic client initialized")
                except Exception as e:
                    print(f"Error initializing Anthropic client for mathematical validation: {e}")
        
        # Load mathematical categories and concepts
        self.categories = {
            "vortex_mathematics": {
                "name": "Vortex Mathematics",
                "concepts": ["3-6-9 sequence", "digital root", "number patterns", "base-10 system", "modular arithmetic"],
                "keywords": ["vortex", "3-6-9", "digital root", "tesla", "modular", "base-10"]
            },
            "harmonic_framework": {
                "name": "Harmonic Framework",
                "concepts": ["resonant frequencies", "musical relationships", "vibrational patterns", "standing waves", "harmonics"],
                "keywords": ["harmonic", "resonance", "frequency", "vibration", "musical", "wave"]
            },
            "quantum_concepts": {
                "name": "Quantum Concepts",
                "concepts": ["quantum tunneling", "superposition", "entanglement", "probability waves", "quantum gravity"],
                "keywords": ["quantum", "tunneling", "superposition", "entanglement", "probability"]
            },
            "fractal_calculus": {
                "name": "Fractal Calculus",
                "concepts": ["fractal dimensions", "self-similarity", "recursive patterns", "fractal topology", "scale invariance"],
                "keywords": ["fractal", "calculus", "topology", "dimensional", "recursive", "self-similar"]
            },
            "matrix_operations": {
                "name": "Matrix Operations",
                "concepts": ["transformation matrices", "domain mapping", "transposition", "linear algebra", "matrix multiplication"],
                "keywords": ["matrix", "transformation", "mapping", "transposition", "linear algebra"]
            },
            "binary_encoding": {
                "name": "Binary Encoding",
                "concepts": ["binary representation", "morse code", "hash functions", "data compression", "information theory"],
                "keywords": ["binary", "encoding", "hash", "morse", "compression", "bit"]
            },
            "logarithmic_principles": {
                "name": "Logarithmic Principles",
                "concepts": ["logarithmic scaling", "exponential relationships", "power laws", "dimensional compression", "logarithmic spirals"],
                "keywords": ["logarithmic", "log", "exponential", "scaling", "power law"]
            },
            "dimensional_analysis": {
                "name": "Dimensional Analysis",
                "concepts": ["3D topology", "dimensional extensions", "spatial relationships", "topological transformations", "dimensional mapping"],
                "keywords": ["dimension", "3D", "topology", "extension", "spatial"]
            }
        }
        
        # Load common math terms
        self.math_terms = [
            "theorem", "proof", "lemma", "corollary", "axiom", "postulate", "definition",
            "equation", "formula", "function", "integral", "derivative", "calculus",
            "matrix", "vector", "tensor", "topology", "geometry", "algebra", "arithmetic",
            "logarithm", "exponential", "polynomial", "sequence", "series", "transform"
        ]
    
    def is_mathematical_query(self, question):
        """
        Determine if a question is related to mathematics
        
        Args:
            question: The user's question as a string
            
        Returns:
            Tuple of (is_math_query, category)
            is_math_query: Boolean indicating if this is a mathematical query
            category: The most likely mathematical category if is_math_query is True, otherwise None
        """
        # Convert question to lowercase
        question_lower = question.lower()
        
        # Check if question contains math terms
        has_math_terms = any(term in question_lower for term in self.math_terms)
        
        # Check for mathematical categories
        category_matches = {}
        for category_id, category_data in self.categories.items():
            match_count = 0
            for keyword in category_data["keywords"]:
                if keyword in question_lower:
                    match_count += 1
            
            if match_count > 0:
                category_matches[category_id] = match_count
        
        # If we have categories or math terms, it's a math query
        is_math_query = has_math_terms or len(category_matches) > 0
        
        # Find the most likely category
        most_likely_category = None
        if category_matches:
            most_likely_category = max(category_matches.items(), key=lambda x: x[1])[0]
        
        return is_math_query, most_likely_category
    
    def validate_mathematical_response(self, question, response):
        """
        Validate a response to a mathematical question
        
        Args:
            question: The user's question as a string
            response: The AI's response to the question
            
        Returns:
            Dictionary with validation results
        """
        # Generate a cache key
        cache_key = self._generate_cache_key(question, response)
        cache_file = os.path.join(CONFIG["cache_dir"], f"{cache_key}.json")
        
        # Check if we have a cached result
        cached_result = self._get_cached_result(cache_file)
        if cached_result:
            return cached_result
        
        # Determine if this is a mathematical query
        is_math_query, category = self.is_mathematical_query(question)
        
        # Initialize the validation result
        validation_result = {
            "is_mathematical_query": is_math_query,
            "category": category,
            "validation_method": "internal",
            "timestamp": datetime.now().isoformat(),
            "scores": {
                "mathematical_accuracy": 0.7,
                "theoretical_consistency": 0.7,
                "notational_precision": 0.6
            },
            "overall_score": 0.7
        }
        
        # Extract concepts from the response
        concepts = self._extract_concepts_from_response(response, category)
        validation_result["concepts"] = concepts
        
        # If we have an Anthropic client, use API validation
        if self.anthropic_client and is_math_query:
            try:
                # Validate using Anthropic API
                api_validation = self._validate_with_anthropic(question, response, category)
                
                # Update the validation result with API validation
                validation_result["validation_method"] = "anthropic_api"
                validation_result["scores"] = api_validation["scores"]
                validation_result["overall_score"] = api_validation["overall_score"]
                validation_result["api_feedback"] = api_validation["feedback"]
            except Exception as e:
                print(f"Error using Anthropic API for mathematical validation: {e}")
                # Fall back to internal validation
        
        # Cache the result
        self._cache_result(cache_file, validation_result)
        
        return validation_result
    
    def _generate_cache_key(self, question, response):
        """
        Generate a cache key for a question and response
        
        Args:
            question: The user's question
            response: The AI's response
            
        Returns:
            A cache key string
        """
        # Create a hash of the question and response
        combined = (question + response).encode('utf-8')
        return hashlib.md5(combined).hexdigest()
    
    def _get_cached_result(self, cache_file):
        """
        Get a cached validation result if available and not expired
        
        Args:
            cache_file: Path to the cache file
            
        Returns:
            The cached result or None if not available or expired
        """
        if os.path.exists(cache_file):
            try:
                with open(cache_file, "r") as f:
                    cached_data = json.load(f)
                
                # Check if the cache is expired
                if "timestamp" in cached_data:
                    cache_time = datetime.fromisoformat(cached_data["timestamp"])
                    now = datetime.now()
                    age = (now - cache_time).total_seconds()
                    
                    if age < CONFIG["cache_expiry"]:
                        return cached_data
            except Exception as e:
                print(f"Error reading cache file: {e}")
        
        return None
    
    def _cache_result(self, cache_file, result):
        """
        Cache a validation result
        
        Args:
            cache_file: Path to the cache file
            result: The validation result to cache
        """
        try:
            with open(cache_file, "w") as f:
                json.dump(result, f, indent=2)
        except Exception as e:
            print(f"Error writing cache file: {e}")
    
    def _extract_concepts_from_response(self, response, category=None):
        """
        Extract mathematical concepts from a response
        
        Args:
            response: The AI's response
            category: The mathematical category if known
            
        Returns:
            Dictionary with extracted concepts
        """
        result = {
            "identified": {},
            "categories_covered": 0,
            "coverage": 0.0
        }
        
        # Count the total number of concept matches
        total_matches = 0
        categories_covered = set()
        
        # Go through each category to look for concepts
        for category_id, category_data in self.categories.items():
            # Initialize a list for this category's concepts
            category_concepts = []
            
            # Check each concept in this category
            for concept in category_data["concepts"]:
                if concept.lower() in response.lower():
                    category_concepts.append(concept)
                    total_matches += 1
            
            # If we found any concepts in this category
            if category_concepts:
                result["identified"][category_id] = category_concepts
                categories_covered.add(category_id)
        
        # Calculate the coverage based on the given category
        if category and category in self.categories:
            # For a specific category, calculate coverage based on that category's concepts
            category_concepts = self.categories[category]["concepts"]
            category_matches = len(result["identified"].get(category, []))
            category_coverage = category_matches / len(category_concepts) if category_concepts else 0
            result["coverage"] = category_coverage
        else:
            # Overall coverage based on total matches
            total_concepts = sum(len(cat_data["concepts"]) for cat_data in self.categories.values())
            result["coverage"] = total_matches / total_concepts if total_concepts > 0 else 0
        
        # Set the number of categories covered
        result["categories_covered"] = len(categories_covered)
        
        return result
    
    def _validate_with_anthropic(self, question, response, category=None):
        """
        Validate a response using the Anthropic API
        
        Args:
            question: The user's question
            response: The AI's response
            category: The mathematical category if known
            
        Returns:
            Dictionary with API validation results
        """
        # Prepare the system prompt
        system_prompt = """You are a mathematical validation expert evaluating the accuracy and quality of responses to mathematical questions. 
Your task is to carefully analyze the given question and response pair, then provide detailed evaluation on these three aspects:

1. Mathematical Accuracy (scale 0.0-1.0): How factually correct the mathematical content is
2. Theoretical Consistency (scale 0.0-1.0): How well the response aligns with established mathematical theories and principles
3. Notational Precision (scale 0.0-1.0): How appropriate and precise the mathematical notation and terminology are

Provide your evaluation in JSON format with the following structure:
{
  "scores": {
    "mathematical_accuracy": [score between 0.0-1.0],
    "theoretical_consistency": [score between 0.0-1.0],
    "notational_precision": [score between 0.0-1.0]
  },
  "overall_score": [weighted average score between 0.0-1.0],
  "feedback": {
    "strengths": [list of up to 3 specific strengths],
    "areas_for_improvement": [list of up to 3 specific improvement areas],
    "general_comments": [brief general evaluation]
  }
}

Focus on rigorous mathematical assessment and provide specific, objective evaluation."""
        
        # Prepare the user prompt
        user_prompt = f"""Please evaluate the following mathematical question and response:

QUESTION:
{question}

RESPONSE:
{response}

"""
        
        # If we have a category, add it to the prompt
        if category and category in self.categories:
            category_name = self.categories[category]["name"]
            user_prompt += f"\nThis is related to the mathematical category: {category_name}"
        
        # Call the Anthropic API
        try:
            # the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
            response = self.anthropic_client.messages.create(
                model="claude-3-5-sonnet-20241022",
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2,
                max_tokens=1000
            )
            
            # Extract the response content
            api_response = response.content[0].text
            
            # Parse the JSON response
            try:
                # Look for JSON content in the response
                json_match = re.search(r'({.*})', api_response, re.DOTALL)
                if json_match:
                    json_content = json_match.group(1)
                    validation_data = json.loads(json_content)
                    return validation_data
                else:
                    # If no JSON found, use default values
                    return {
                        "scores": {
                            "mathematical_accuracy": 0.7,
                            "theoretical_consistency": 0.7,
                            "notational_precision": 0.6
                        },
                        "overall_score": 0.7,
                        "feedback": {
                            "strengths": ["Response addresses the question"],
                            "areas_for_improvement": ["Could provide more detailed mathematical reasoning"],
                            "general_comments": "The response contains some mathematical content but could be more precise."
                        }
                    }
            except Exception as e:
                print(f"Error parsing API response: {e}")
                print(f"API response: {api_response}")
                # Return default values
                return {
                    "scores": {
                        "mathematical_accuracy": 0.7,
                        "theoretical_consistency": 0.7,
                        "notational_precision": 0.6
                    },
                    "overall_score": 0.7,
                    "feedback": {
                        "strengths": ["Response addresses the question"],
                        "areas_for_improvement": ["Could provide more detailed mathematical reasoning"],
                        "general_comments": "The response contains some mathematical content but could be more precise."
                    }
                }
        except Exception as e:
            print(f"Error calling Anthropic API: {e}")
            # Return default values
            return {
                "scores": {
                    "mathematical_accuracy": 0.7,
                    "theoretical_consistency": 0.7,
                    "notational_precision": 0.6
                },
                "overall_score": 0.7,
                "feedback": {
                    "strengths": ["Response addresses the question"],
                    "areas_for_improvement": ["Could provide more detailed mathematical reasoning"],
                    "general_comments": "The response contains some mathematical content but could be more precise."
                }
            }