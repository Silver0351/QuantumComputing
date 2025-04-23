"""
Session Learning Module

This module enhances the AI Expert Assistant with the ability to learn from the current session's 
conversation history, track user understanding, identify misconceptions, and adapt explanations 
accordingly.

Since external memory constraints prevent persistent learning across sessions, this module
implements deterministic in-session learning that resets with each new session but allows
for continuous improvement within a single user interaction.
"""

import json
import re
from typing import Dict, List, Any, Tuple
import numpy as np
import streamlit as st
from datetime import datetime

# Import AI core components if available
try:
    from components.ai_core import get_ai_response
    has_ai_core = True
except ImportError:
    has_ai_core = False

class SessionLearning:
    """
    Manages in-session learning for the AI Expert Assistant.
    Tracks conversation history, analyzes user understanding,
    and adapts responses to address misconceptions.
    """
    
    def __init__(self):
        """Initialize the session learning system"""
        # Initialize session state for conversation tracking if not already present
        if "conversation_history" not in st.session_state:
            st.session_state.conversation_history = []
            
        if "topic_understanding" not in st.session_state:
            st.session_state.topic_understanding = {}
            
        if "detected_misconceptions" not in st.session_state:
            st.session_state.detected_misconceptions = {}
            
        if "learning_cycles" not in st.session_state:
            st.session_state.learning_cycles = 0
            
        # Define key topics from our framework
        self.key_topics = [
            "musical_calculus_system",
            "logarithmic_fractal_gradient",
            "tesla_pattern",
            "harmonic_gravitational_symphony",
            "flux_tunneling_calculus",
            "noise_canceled_tandem_tunneling", 
            "harmonic_flux_tunneling",
            "apollonian_gasket_pattern",
            "fractal_calculus"
        ]
        
        # Initialize understanding for each key topic
        for topic in self.key_topics:
            if topic not in st.session_state.topic_understanding:
                st.session_state.topic_understanding[topic] = {
                    "level": 0.0,  # 0.0-1.0 scale of understanding
                    "mentions": 0,  # How many times the topic was discussed
                    "questions": 0,  # How many direct questions about this topic
                    "misconceptions": []  # List of detected misconceptions
                }
    
    def add_interaction(self, user_query: str, ai_response: str) -> None:
        """
        Add a user-AI interaction to the conversation history and analyze it.
        
        Args:
            user_query: The user's question or comment
            ai_response: The AI's response
        """
        # Add to conversation history
        timestamp = datetime.now().isoformat()
        interaction = {
            "timestamp": timestamp,
            "user_query": user_query,
            "ai_response": ai_response,
            "analyzed": False
        }
        st.session_state.conversation_history.append(interaction)
        
        # Analyze the new interaction
        self._analyze_interaction(interaction)
        
        # Update the interaction as analyzed
        interaction["analyzed"] = True
    
    def _analyze_interaction(self, interaction: Dict[str, Any]) -> None:
        """
        Analyze a single interaction to update understanding metrics.
        
        Args:
            interaction: The interaction to analyze
        """
        user_query = interaction["user_query"]
        ai_response = interaction["ai_response"]
        
        # Update topic mentions and questions
        for topic in self.key_topics:
            # Convert topic from snake_case to readable form for detection
            topic_readable = topic.replace("_", " ")
            
            # Check if topic is mentioned in user query
            if re.search(r'\b' + re.escape(topic_readable) + r'\b', user_query, re.IGNORECASE):
                st.session_state.topic_understanding[topic]["mentions"] += 1
                
                # Check if it's a question about this topic
                if re.search(r'\?|how|what|why|when|explain|describe|define', user_query, re.IGNORECASE):
                    st.session_state.topic_understanding[topic]["questions"] += 1
        
        # Detect potential misconceptions
        self._detect_misconceptions(user_query, ai_response)
    
    def _detect_misconceptions(self, user_query: str, ai_response: str) -> None:
        """
        Detect potential misconceptions in user queries.
        
        Args:
            user_query: The user's question or comment
            ai_response: The AI's response
        """
        # Look for correction patterns in AI responses
        correction_patterns = [
            r"actually,",
            r"not exactly",
            r"common misconception",
            r"to clarify",
            r"that's not correct",
            r"that's incorrect",
            r"that's a misunderstanding",
            r"I should clarify",
            r"to be precise",
            r"more accurately"
        ]
        
        # Check if AI response contains correction patterns
        for pattern in correction_patterns:
            if re.search(pattern, ai_response, re.IGNORECASE):
                # Extract the topic being corrected
                for topic in self.key_topics:
                    topic_readable = topic.replace("_", " ")
                    if re.search(r'\b' + re.escape(topic_readable) + r'\b', user_query, re.IGNORECASE):
                        # Add misconception to the list for this topic
                        misconception = {
                            "user_query": user_query,
                            "ai_correction": ai_response,
                            "timestamp": datetime.now().isoformat()
                        }
                        st.session_state.topic_understanding[topic]["misconceptions"].append(misconception)
                        
                        # Adjust understanding level (slight decrease when misconception detected)
                        current_level = st.session_state.topic_understanding[topic]["level"]
                        # Don't go below 0.0
                        st.session_state.topic_understanding[topic]["level"] = max(0.0, current_level - 0.1)
                        
                        # Store in general misconceptions list with topic reference
                        if topic not in st.session_state.detected_misconceptions:
                            st.session_state.detected_misconceptions[topic] = []
                        st.session_state.detected_misconceptions[topic].append(misconception)
                        
                        # Once we've found a misconception for this topic, no need to check other topics
                        break
    
    def run_self_training_cycle(self) -> Dict[str, Any]:
        """
        Run a self-training cycle based on conversation history.
        This trains the AI on the current session's conversation to improve
        its responses to the user's specific interests and misconceptions.
        
        Returns:
            Results of the training cycle including topics, misconceptions, and improvement metrics
        """
        # Increment learning cycle counter
        st.session_state.learning_cycles += 1
        
        # Extract learning materials from conversation history
        learning_materials = self._extract_learning_materials()
        
        # Generate training examples from misconceptions
        training_examples = self._generate_training_examples()
        
        # Update understanding levels based on successful interactions
        self._update_understanding_levels()
        
        # Create training summary
        training_summary = {
            "cycle_number": st.session_state.learning_cycles,
            "timestamp": datetime.now().isoformat(),
            "conversation_length": len(st.session_state.conversation_history),
            "topics_discussed": self._get_discussed_topics(),
            "misconceptions_addressed": len(training_examples),
            "understanding_levels": {topic: info["level"] for topic, info in st.session_state.topic_understanding.items() 
                                     if info["mentions"] > 0},
            "training_examples": training_examples
        }
        
        return training_summary
    
    def _extract_learning_materials(self) -> Dict[str, Any]:
        """
        Extract learning materials from conversation history.
        
        Returns:
            Dictionary of learning materials by topic
        """
        learning_materials = {}
        
        for topic in self.key_topics:
            topic_readable = topic.replace("_", " ")
            relevant_interactions = []
            
            # Find interactions relevant to this topic
            for interaction in st.session_state.conversation_history:
                user_query = interaction["user_query"]
                ai_response = interaction["ai_response"]
                
                if re.search(r'\b' + re.escape(topic_readable) + r'\b', user_query + ai_response, re.IGNORECASE):
                    relevant_interactions.append(interaction)
            
            if relevant_interactions:
                learning_materials[topic] = {
                    "interactions": relevant_interactions,
                    "count": len(relevant_interactions)
                }
        
        return learning_materials
    
    def _generate_training_examples(self) -> List[Dict[str, Any]]:
        """
        Generate training examples from detected misconceptions.
        
        Returns:
            List of training examples based on misconceptions
        """
        training_examples = []
        
        # Process all detected misconceptions
        for topic, misconceptions in st.session_state.detected_misconceptions.items():
            for misconception in misconceptions:
                # Create a training example that teaches the AI how to address this misconception
                training_example = {
                    "topic": topic,
                    "user_query": misconception["user_query"],
                    "corrective_response": misconception["ai_correction"],
                    "learning_objective": f"Address misconception about {topic}"
                }
                training_examples.append(training_example)
        
        return training_examples
    
    def _update_understanding_levels(self) -> None:
        """
        Update understanding levels based on conversation patterns.
        """
        for topic, understanding in st.session_state.topic_understanding.items():
            if understanding["mentions"] > 0:
                # Calculate basic understanding improvement
                question_ratio = understanding["questions"] / max(1, understanding["mentions"])
                misconception_count = len(understanding["misconceptions"])
                
                # More questions without misconceptions indicates improving understanding
                if understanding["questions"] > 0 and misconception_count == 0:
                    # Increase understanding (with diminishing returns as understanding grows)
                    current_level = understanding["level"]
                    improvement = 0.1 * (1 - current_level/2)  # Diminishing returns
                    understanding["level"] = min(1.0, current_level + improvement)
                elif misconception_count > 0:
                    # Understanding already decreased when misconception was detected
                    pass
    
    def _get_discussed_topics(self) -> Dict[str, int]:
        """
        Get list of topics discussed in the conversation with mention counts.
        
        Returns:
            Dictionary of topics with mention counts
        """
        discussed_topics = {}
        
        for topic, understanding in st.session_state.topic_understanding.items():
            if understanding["mentions"] > 0:
                discussed_topics[topic] = understanding["mentions"]
        
        return discussed_topics
    
    def get_adaptation_guidance(self, user_query: str) -> Dict[str, Any]:
        """
        Generate guidance for adapting AI response based on user understanding.
        
        Args:
            user_query: The user's latest question or comment
            
        Returns:
            Guidance for adapting the AI response
        """
        guidance = {
            "simplify_explanation": False,
            "address_misconceptions": [],
            "relevant_topics": [],
            "suggested_complexity": "intermediate"  # default complexity
        }
        
        # Find topics mentioned in the query
        relevant_topics = []
        for topic in self.key_topics:
            topic_readable = topic.replace("_", " ")
            if re.search(r'\b' + re.escape(topic_readable) + r'\b', user_query, re.IGNORECASE):
                relevant_topics.append(topic)
                understanding_level = st.session_state.topic_understanding[topic]["level"]
                
                # Check for misconceptions to address
                if topic in st.session_state.detected_misconceptions:
                    for misconception in st.session_state.detected_misconceptions[topic]:
                        guidance["address_misconceptions"].append({
                            "topic": topic,
                            "misconception_context": misconception["user_query"]
                        })
                
                # Determine appropriate complexity based on understanding level
                if understanding_level < 0.3:
                    guidance["simplify_explanation"] = True
                    guidance["suggested_complexity"] = "beginner"
                elif understanding_level > 0.7:
                    guidance["suggested_complexity"] = "advanced"
        
        guidance["relevant_topics"] = relevant_topics
        
        return guidance
    
    def get_understanding_summary(self) -> Dict[str, Any]:
        """
        Generate a summary of user understanding across topics.
        
        Returns:
            Summary of user understanding by topic
        """
        summary = {
            "topics_discussed": self._get_discussed_topics(),
            "misconception_count": sum(len(miscon) for miscon in st.session_state.detected_misconceptions.values()),
            "learning_cycles": st.session_state.learning_cycles,
            "topic_understanding": {},
            "suggested_focus_areas": []
        }
        
        # Add detailed understanding for each discussed topic
        for topic, count in summary["topics_discussed"].items():
            understanding = st.session_state.topic_understanding[topic]
            summary["topic_understanding"][topic] = {
                "level": understanding["level"],
                "level_description": self._get_level_description(understanding["level"]),
                "questions_asked": understanding["questions"],
                "misconceptions": len(understanding["misconceptions"])
            }
            
            # Suggest topics with low understanding as focus areas
            if understanding["level"] < 0.5 and understanding["mentions"] > 1:
                summary["suggested_focus_areas"].append(topic)
        
        return summary
    
    def _get_level_description(self, level: float) -> str:
        """
        Convert numerical understanding level to descriptive text.
        
        Args:
            level: Numerical understanding level (0.0-1.0)
            
        Returns:
            Descriptive text of understanding level
        """
        if level < 0.2:
            return "Minimal understanding - basic introduction needed"
        elif level < 0.4:
            return "Basic understanding - core concepts still need reinforcement"
        elif level < 0.6:
            return "Moderate understanding - grasps main concepts but details unclear"
        elif level < 0.8:
            return "Good understanding - familiar with most aspects"
        else:
            return "Excellent understanding - ready for advanced applications"
    
    def reset_session(self) -> None:
        """
        Reset the session learning state.
        """
        st.session_state.conversation_history = []
        st.session_state.topic_understanding = {}
        st.session_state.detected_misconceptions = {}
        st.session_state.learning_cycles = 0
        
        # Re-initialize understanding for each key topic
        for topic in self.key_topics:
            st.session_state.topic_understanding[topic] = {
                "level": 0.0,
                "mentions": 0,
                "questions": 0,
                "misconceptions": []
            }

# Singleton pattern to ensure consistent session learning state
_session_learning_instance = None

def get_session_learning():
    """
    Get the session learning singleton instance.
    
    Returns:
        SessionLearning: The session learning instance
    """
    global _session_learning_instance
    if _session_learning_instance is None:
        _session_learning_instance = SessionLearning()
    return _session_learning_instance