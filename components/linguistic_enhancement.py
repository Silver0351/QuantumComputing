"""
Linguistic Enhancement Module - Apply trained linguistic devices to AI responses

This module takes the AI's raw responses and enhances them by applying the
linguistic principles and writing techniques learned during training.
It serves as a bridge between the AI's knowledge and its communication abilities.
"""

import time
import json
import os
import re
from typing import Dict, Any, List, Tuple, Optional

# Enhancement levels
ENHANCEMENT_LEVELS = {
    "minimal": 0.2,  # Light enhancement for technical/factual responses
    "standard": 0.5, # Balanced enhancement for general information
    "expressive": 0.8 # Rich enhancement for creative/explanatory content
}

class LinguisticEnhancer:
    """
    System for applying linguistic techniques to enhance AI responses
    """
    
    def __init__(self):
        """Initialize the linguistic enhancer"""
        self.techniques = {
            "literary_devices": self._apply_literary_devices,
            "contextual_writing": self._apply_contextual_writing,
            "error_correction": self._apply_error_correction,
            "multimodal_elements": self._apply_multimodal_elements,
            "rhetorical_techniques": self._apply_rhetorical_techniques
        }
        
        # Load learned patterns from training if available
        self.learned_patterns = self._load_learned_patterns()
        
        # Track enhancement applications for evaluation
        self.enhancement_history = []
        
    def _load_learned_patterns(self) -> Dict[str, Any]:
        """
        Load learned linguistic patterns from training results
        
        Returns:
            Dictionary of learned patterns by category
        """
        patterns_file = "./data/linguistic_patterns.json"
        
        if os.path.exists(patterns_file):
            try:
                with open(patterns_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading linguistic patterns: {e}")
        
        # Default patterns if file doesn't exist
        return {
            "literary_devices": {
                "metaphor": ["X is Y", "X resembles Y", "X, like Y,"],
                "simile": ["like", "as", "similar to"],
                "alliteration": [],
                "personification": [],
                "allegory": []
            },
            "contextual_writing": {
                "formal": {
                    "sentence_length": "medium_long",
                    "vocabulary_level": "advanced",
                    "transitions": ["furthermore", "consequently", "therefore"]
                },
                "casual": {
                    "sentence_length": "short_medium",
                    "vocabulary_level": "common",
                    "transitions": ["also", "so", "but"]
                },
                "technical": {
                    "sentence_length": "medium",
                    "vocabulary_level": "specialized",
                    "transitions": ["additionally", "thus", "subsequently"]
                }
            },
            "rhetorical_techniques": {
                "anaphora": [],
                "parallelism": [],
                "antithesis": [],
                "rhetorical_question": ["?"]
            }
        }
        
    def enhance_response(self, response: str, context: Dict[str, Any]) -> str:
        """
        Enhance a response using linguistic techniques based on context
        
        Args:
            response: The original AI response
            context: Dictionary with context information:
                     - domain: The subject domain (technical, creative, etc)
                     - audience: Target audience (experts, general, etc)
                     - purpose: The response purpose (inform, persuade, etc)
                     - enhancement_level: How much to enhance (minimal, standard, expressive)
                     
        Returns:
            Enhanced response
        """
        # Make a copy of the original response
        enhanced = response
        
        # Get the enhancement level - default to standard
        level = ENHANCEMENT_LEVELS.get(
            context.get("enhancement_level", "standard"), 
            ENHANCEMENT_LEVELS["standard"]
        )
        
        # Apply techniques based on the enhancement level and context
        if level >= ENHANCEMENT_LEVELS["minimal"]:
            # Always apply error correction
            enhanced = self.techniques["error_correction"](enhanced, context)
            
        if level >= ENHANCEMENT_LEVELS["standard"]:
            # Apply contextual writing and some literary devices
            enhanced = self.techniques["contextual_writing"](enhanced, context)
            
            # Apply light literary devices if appropriate for domain and purpose
            domain = context.get("domain", "general")
            purpose = context.get("purpose", "inform")
            
            if domain not in ["highly_technical", "code_explanation", "mathematical"] and \
               purpose not in ["raw_data", "exact_instructions"]:
                enhanced = self.techniques["literary_devices"](enhanced, context, intensity=0.3)
        
        if level >= ENHANCEMENT_LEVELS["expressive"]:
            # Apply more intensive literary devices and rhetorical techniques
            enhanced = self.techniques["literary_devices"](enhanced, context, intensity=0.7)
            enhanced = self.techniques["rhetorical_techniques"](enhanced, context)
            
            # Consider multimodal elements if appropriate
            if context.get("allow_multimodal", False):
                enhanced = self.techniques["multimodal_elements"](enhanced, context)
        
        # Log this enhancement for evaluation
        self._record_enhancement(response, enhanced, context, level)
        
        return enhanced
    
    def _apply_literary_devices(self, text: str, context: Dict[str, Any], intensity: float = 0.5) -> str:
        """
        Apply literary devices like metaphor, simile, and personification
        
        Args:
            text: Text to enhance
            context: Context information
            intensity: How intense to make the enhancement (0.0-1.0)
            
        Returns:
            Enhanced text
        """
        # This is a simplified version - in reality, this would be much more sophisticated
        # using the learned patterns from training
        
        # For now, we'll just do a basic enhancement based on the domain
        domain = context.get("domain", "general")
        
        # Don't apply literary devices to certain domains
        if domain in ["code", "mathematical_proof", "raw_data"]:
            return text
            
        # For non-technical domains, we could add a contextually appropriate metaphor
        # In a full implementation, this would analyze the text and find appropriate places
        # for such devices, using learned patterns from the training
        
        # For this simplified version, we'll just add a note
        if intensity > 0.7 and "summary" in context.get("purpose", ""):
            # Find a paragraph break to add our enhancement
            paragraphs = text.split("\n\n")
            if len(paragraphs) > 1:
                # Add a metaphor to the end of the first paragraph if it's long enough
                if len(paragraphs[0]) > 100:
                    # This would be replaced with a contextually generated metaphor
                    # based on the actual content and domain
                    paragraphs[0] += " This process is like a winding river, carving its path through the landscape of possibilities."
                    
                return "\n\n".join(paragraphs)
        
        return text
    
    def _apply_contextual_writing(self, text: str, context: Dict[str, Any]) -> str:
        """
        Adapt writing style based on audience, purpose, and domain
        
        Args:
            text: Text to enhance
            context: Context information
            
        Returns:
            Enhanced text
        """
        # Get key context elements
        audience = context.get("audience", "general")
        purpose = context.get("purpose", "inform")
        
        # This would be a sophisticated adaptation in the full implementation
        # For now, we'll just make a simple enhancement
        
        # Add clear section headings for complex explanations to general audiences
        if audience == "general" and purpose == "explain" and len(text) > 500:
            # Check if there are already headings
            if not re.search(r'#{1,3} ', text):
                # Split into paragraphs
                paragraphs = text.split("\n\n")
                
                # Only add headings if we have multiple paragraphs
                if len(paragraphs) >= 3:
                    # Add an introduction heading
                    paragraphs[0] = "### Overview\n\n" + paragraphs[0]
                    
                    # Add another heading in the middle if the text is long enough
                    if len(paragraphs) >= 4:
                        midpoint = len(paragraphs) // 2
                        paragraphs[midpoint] = "### Key Details\n\n" + paragraphs[midpoint]
                    
                    # Add a conclusion heading
                    if len(paragraphs) >= 3:
                        paragraphs[-1] = "### Summary\n\n" + paragraphs[-1]
                    
                    return "\n\n".join(paragraphs)
        
        return text
    
    def _apply_error_correction(self, text: str, context: Dict[str, Any]) -> str:
        """
        Fix grammar, clarity, and technical accuracy issues
        
        Args:
            text: Text to enhance
            context: Context information
            
        Returns:
            Enhanced text
        """
        # In a full implementation, this would use sophisticated grammar checking
        # For this simplified version, we'll just fix a few common issues
        
        # Fix double spaces
        enhanced = re.sub(r'  +', ' ', text)
        
        # Fix capitalization after periods
        enhanced = re.sub(r'(\. [a-z])', lambda m: m.group(0).replace(m.group(0)[2], m.group(0)[2].upper()), enhanced)
        
        return enhanced
    
    def _apply_multimodal_elements(self, text: str, context: Dict[str, Any]) -> str:
        """
        Suggest or enhance with multimodal elements (visual cues, etc.)
        
        Args:
            text: Text to enhance
            context: Context information
            
        Returns:
            Enhanced text
        """
        # This would be used to add suggestions for visual elements,
        # but won't modify the actual text in most cases
        return text
    
    def _apply_rhetorical_techniques(self, text: str, context: Dict[str, Any]) -> str:
        """
        Apply rhetorical techniques like parallelism, anaphora, etc.
        
        Args:
            text: Text to enhance
            context: Context information
            
        Returns:
            Enhanced text
        """
        # In a full implementation, this would analyze the text structure
        # and apply appropriate rhetorical techniques
        # For this simplified version, we'll just make a basic enhancement
        
        purpose = context.get("purpose", "inform")
        
        # Add a rhetorical question for persuasive content if none exists
        if purpose == "persuade" and "?" not in text and len(text) > 300:
            paragraphs = text.split("\n\n")
            
            # Add a thoughtful question near the beginning
            if len(paragraphs) >= 2:
                # This would be contextually generated based on the content
                question = "What if there were a way to approach this challenge differently?"
                paragraphs[1] = question + "\n\n" + paragraphs[1]
                return "\n\n".join(paragraphs)
        
        return text
    
    def _record_enhancement(self, original: str, enhanced: str, context: Dict[str, Any], level: float):
        """
        Record an enhancement for later evaluation
        
        Args:
            original: Original text
            enhanced: Enhanced text
            context: Context information
            level: Enhancement level applied
        """
        # Store the enhancement record
        record = {
            "timestamp": time.time(),
            "context": context,
            "level": level,
            "original_length": len(original),
            "enhanced_length": len(enhanced),
            "difference": len(enhanced) - len(original)
        }
        
        self.enhancement_history.append(record)
        
        # In a full implementation, we would periodically save this history
        # and use it for evaluation and improvement
        
    def evaluate_enhancement(self, original: str, enhanced: str) -> Dict[str, Any]:
        """
        Evaluate the quality of an enhancement
        
        Args:
            original: Original text
            enhanced: Enhanced text
            
        Returns:
            Evaluation metrics
        """
        # Simplified evaluation metrics
        metrics = {
            "length_change": len(enhanced) / max(1, len(original)),
            "complexity_score": self._calculate_complexity(enhanced) / max(1, self._calculate_complexity(original)),
            "readability_score": self._calculate_readability(enhanced)
        }
        
        return metrics
    
    def _calculate_complexity(self, text: str) -> float:
        """Calculate text complexity score"""
        # Simplified complexity calculation
        words = text.split()
        avg_word_length = sum(len(word) for word in words) / max(1, len(words))
        sentences = re.split(r'[.!?]+', text)
        avg_sentence_length = sum(len(sentence.split()) for sentence in sentences) / max(1, len(sentences))
        
        return avg_word_length * avg_sentence_length * 0.1
    
    def _calculate_readability(self, text: str) -> float:
        """Calculate text readability score"""
        # Very simplified readability calculation
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        avg_sentence_length = sum(len(sentence.split()) for sentence in sentences) / max(1, len(sentences))
        
        # Lower values are more readable
        return 100 - min(100, avg_sentence_length * 5)

# Singleton instance
_linguistic_enhancer = None

def get_linguistic_enhancer():
    """Get or create the global linguistic enhancer instance"""
    global _linguistic_enhancer
    if _linguistic_enhancer is None:
        _linguistic_enhancer = LinguisticEnhancer()
    return _linguistic_enhancer