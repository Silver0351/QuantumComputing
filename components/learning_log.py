"""
Learning Log - Evolutionary learning system that records and analyzes AI interactions

This module provides a learning log system that records user questions, AI responses,
verification metrics, and improvement opportunities. The data is stored for future
analysis and refinement of the AI's understanding of the specialized domain.
"""

import json
import os
import time
import datetime
import streamlit as st
import hashlib
import random

class LearningLog:
    """
    System for recording AI interactions and creating evolutionary learning checkpoints
    """
    
    def __init__(self, log_dir="./data/learning_logs"):
        """
        Initialize the learning log system
        
        Args:
            log_dir: Directory where logs will be stored
        """
        self.log_dir = log_dir
        self.current_session_log = []
        self.insights = []
        
        # Create log directory if it doesn't exist
        os.makedirs(log_dir, exist_ok=True)
        
        # Create subdirectories for different log types
        self.interaction_dir = os.path.join(log_dir, "interactions")
        self.checkpoint_dir = os.path.join(log_dir, "checkpoints")
        self.insight_dir = os.path.join(log_dir, "insights")
        
        os.makedirs(self.interaction_dir, exist_ok=True)
        os.makedirs(self.checkpoint_dir, exist_ok=True)
        os.makedirs(self.insight_dir, exist_ok=True)
        
        # Load existing insights if available
        self._load_insights()
        
    def record_interaction(self, question, response, metadata, verification=None, context=None):
        """
        Record a user-AI interaction
        
        Args:
            question: User's question
            response: AI's response
            metadata: Response metadata (topics, validation scores, etc.)
            verification: Optional verification data
            context: Optional context data for the interaction (learning level, etc.)
            
        Returns:
            interaction_id: Unique ID for the interaction
        """
        # Create interaction record
        timestamp = time.time()
        date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y%m%d_%H%M%S")
        
        # Generate a unique ID for the interaction
        interaction_id = hashlib.md5(f"{question}_{timestamp}".encode()).hexdigest()[:12]
        
        # Create the interaction record
        interaction = {
            "id": interaction_id,
            "timestamp": timestamp,
            "date": date_str,
            "question": question,
            "response": response,
            "metadata": metadata,
            "verification": verification,
            "context": context if context else {}
        }
        
        # Add to the current session log
        self.current_session_log.append(interaction)
        
        # Save the interaction to disk
        self._save_interaction(interaction)
        
        # Update session state
        if 'learning_log_interactions' not in st.session_state:
            st.session_state.learning_log_interactions = []
            
        st.session_state.learning_log_interactions.append(interaction_id)
        
        # Analyze the interaction for insights
        self._analyze_interaction(interaction)
        
        return interaction_id
    
    def create_learning_checkpoint(self, name=None):
        """
        Create a learning checkpoint from recent interactions
        
        Args:
            name: Optional name for the checkpoint
            
        Returns:
            checkpoint_id: Unique ID for the checkpoint
        """
        # Create a timestamp for the checkpoint
        timestamp = time.time()
        date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y%m%d_%H%M%S")
        
        # Generate a default name if none provided
        if name is None:
            name = f"Learning_Checkpoint_{date_str}"
            
        # Generate a unique ID for the checkpoint
        checkpoint_id = hashlib.md5(f"{name}_{timestamp}".encode()).hexdigest()[:12]
        
        # Get the most recent interaction IDs (up to 50)
        if 'learning_log_interactions' in st.session_state:
            recent_interactions = st.session_state.learning_log_interactions[-50:]
        else:
            recent_interactions = []
        
        # Create the checkpoint record
        checkpoint = {
            "id": checkpoint_id,
            "name": name,
            "timestamp": timestamp,
            "date": date_str,
            "interaction_count": len(recent_interactions),
            "interaction_ids": recent_interactions,
            "insights": self.insights
        }
        
        # Save the checkpoint to disk
        self._save_checkpoint(checkpoint)
        
        # Update session state
        if 'learning_checkpoints' not in st.session_state:
            st.session_state.learning_checkpoints = []
            
        st.session_state.learning_checkpoints.append(checkpoint_id)
        
        return checkpoint_id
    
    def get_evolutionary_insights(self, topic=None, limit=10):
        """
        Get evolutionary insights for improving the AI
        
        Args:
            topic: Optional topic to filter insights
            limit: Maximum number of insights to return
            
        Returns:
            insights: List of insights
        """
        if topic:
            # Filter insights by topic
            filtered_insights = [i for i in self.insights if topic in i.get("topics", [])]
        else:
            filtered_insights = self.insights
            
        # Sort by importance and recency
        sorted_insights = sorted(
            filtered_insights, 
            key=lambda x: (x.get("importance", 0), x.get("timestamp", 0)), 
            reverse=True
        )
        
        return sorted_insights[:limit]
    
    def _save_interaction(self, interaction):
        """Save an interaction record to disk"""
        filename = f"{interaction['date']}_{interaction['id']}.json"
        filepath = os.path.join(self.interaction_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(interaction, f, indent=2)
    
    def _save_checkpoint(self, checkpoint):
        """Save a checkpoint record to disk"""
        filename = f"{checkpoint['date']}_{checkpoint['id']}.json"
        filepath = os.path.join(self.checkpoint_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(checkpoint, f, indent=2)
    
    def _save_insight(self, insight):
        """Save an insight record to disk"""
        filename = f"{insight['date']}_{insight['id']}.json"
        filepath = os.path.join(self.insight_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(insight, f, indent=2)
    
    def _load_insights(self):
        """Load existing insights from disk"""
        self.insights = []
        
        # Check if the insight directory exists
        if not os.path.exists(self.insight_dir):
            return
            
        # Load each insight file
        for filename in os.listdir(self.insight_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.insight_dir, filename)
                
                try:
                    with open(filepath, 'r') as f:
                        insight = json.load(f)
                        self.insights.append(insight)
                except Exception as e:
                    print(f"Error loading insight {filename}: {e}")
    
    def _analyze_interaction(self, interaction):
        """Analyze an interaction for insights"""
        # Extract data from the interaction
        question = interaction["question"]
        metadata = interaction["metadata"]
        verification = interaction.get("verification", {})
        
        # Check if we have verification data
        if not verification:
            return
            
        # Look for potential issues in the verification
        issues = verification.get("issues", [])
        if issues:
            # Create an insight for each issue
            for issue in issues:
                self._create_insight_from_issue(interaction, issue)
        
        # Check for low validation scores
        validation_scores = metadata.get("validation_scores", {})
        if validation_scores:
            # Check for low mathematical validation
            math_score = validation_scores.get("mathematical_validation", 1.0)
            if math_score < 0.7:
                self._create_insight_from_low_score(interaction, "mathematical", math_score)
                
            # Check for low theoretical validation
            theory_score = validation_scores.get("theoretical_validation", 1.0)
            if theory_score < 0.7:
                self._create_insight_from_low_score(interaction, "theoretical", theory_score)
                
            # Check for low notational validation
            notation_score = validation_scores.get("notational_validation", 1.0)
            if notation_score < 0.7:
                self._create_insight_from_low_score(interaction, "notational", notation_score)
    
    def _create_insight_from_issue(self, interaction, issue):
        """Create an insight from a verification issue"""
        # Create a timestamp for the insight
        timestamp = time.time()
        date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y%m%d_%H%M%S")
        
        # Generate a unique ID for the insight
        insight_id = hashlib.md5(f"{issue}_{timestamp}".encode()).hexdigest()[:12]
        
        # Determine topics from the interaction
        topics = interaction["metadata"].get("topics", [])
        
        # Determine importance based on the issue
        importance = 0.7  # Default importance
        if "not fully address" in issue:
            importance = 0.8
        elif "mathematical inconsistencies" in issue:
            importance = 0.9
        elif "not accurately reflect" in issue:
            importance = 0.85
            
        # Create the insight record
        insight = {
            "id": insight_id,
            "timestamp": timestamp,
            "date": date_str,
            "type": "verification_issue",
            "topics": topics,
            "importance": importance,
            "issue": issue,
            "interaction_id": interaction["id"],
            "question": interaction["question"],
            "improvement_suggestion": self._generate_improvement_suggestion(issue, topics)
        }
        
        # Add to insights list
        self.insights.append(insight)
        
        # Save the insight to disk
        self._save_insight(insight)
    
    def _create_insight_from_low_score(self, interaction, validation_type, score):
        """Create an insight from a low validation score"""
        # Create a timestamp for the insight
        timestamp = time.time()
        date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y%m%d_%H%M%S")
        
        # Generate a unique ID for the insight
        insight_id = hashlib.md5(f"{validation_type}_{score}_{timestamp}".encode()).hexdigest()[:12]
        
        # Determine topics from the interaction
        topics = interaction["metadata"].get("topics", [])
        
        # Determine importance based on the score
        importance = 0.5 + ((0.7 - score) * 1.5)  # Higher importance for lower scores
        importance = min(0.95, importance)  # Cap at 0.95
        
        # Create issue description
        issue = f"Low {validation_type} validation score ({score:.2f})"
        
        # Create the insight record
        insight = {
            "id": insight_id,
            "timestamp": timestamp,
            "date": date_str,
            "type": "low_validation_score",
            "topics": topics,
            "validation_type": validation_type,
            "score": score,
            "importance": importance,
            "issue": issue,
            "interaction_id": interaction["id"],
            "question": interaction["question"],
            "improvement_suggestion": self._generate_improvement_suggestion(issue, topics)
        }
        
        # Add to insights list
        self.insights.append(insight)
        
        # Save the insight to disk
        self._save_insight(insight)
    
    def _generate_improvement_suggestion(self, issue, topics):
        """Generate a suggestion for improving the AI based on an issue"""
        # Creating suggestions based on issue type and topics
        suggestions = {
            "mathematical": [
                "Review and update mathematical principles related to this topic",
                "Add more precise definitions of mathematical relationships in this domain",
                "Include explicit formulas and equations for key concepts",
                "Ensure consistency in mathematical notation across explanations"
            ],
            "theoretical": [
                "Expand the conceptual framework with more detailed explanations",
                "Add cross-domain validation examples to strengthen theoretical foundations",
                "Resolve theoretical inconsistencies in the explanation model",
                "Include more rigorous definitions of theoretical principles"
            ],
            "notational": [
                "Standardize the N·O·D·V·A·R notation usage across explanations",
                "Clarify the mapping between notation and concepts",
                "Add explicit examples of notational representation for complex concepts",
                "Review notational consistency across different domains"
            ],
            "relevance": [
                "Improve question analysis to better identify core information needs",
                "Enhance topic extraction from questions to ensure relevant responses",
                "Create more direct connections between questions and simulation results",
                "Implement better question-to-domain mapping"
            ]
        }
        
        # Determine which category the issue falls into
        category = None
        if "mathematical" in issue.lower():
            category = "mathematical"
        elif "theoretical" in issue.lower() or "adequately cover" in issue.lower():
            category = "theoretical"
        elif "notational" in issue.lower():
            category = "notational"
        elif "address" in issue.lower() or "question" in issue.lower():
            category = "relevance"
        else:
            # Default to a general suggestion
            return "Review and enhance the response generation system to better address this type of question."
        
        # Select a suggestion from the appropriate category
        if category in suggestions:
            return random.choice(suggestions[category])
        else:
            return "Review and enhance the response generation system to better address this type of question."

# Create a singleton instance
_learning_log = None

def get_learning_log():
    """Get or create the global Learning Log instance"""
    global _learning_log
    if _learning_log is None:
        _learning_log = LearningLog()
    return _learning_log