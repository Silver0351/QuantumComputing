"""
Learning Log - System for tracking AI learning progress and user interactions

This module provides a learning log system that captures interactions between
users and the AI Expert Assistant, along with validation metrics. This data
is used to analyze the AI's performance over time and identify areas for
improvement.
"""

import os
import json
import time
import uuid
import datetime
import hashlib
import streamlit as st

class LearningLog:
    """
    System for tracking AI learning progress and user interactions
    
    This class implements a learning log that:
    - Captures details of user questions and AI responses
    - Records validation metrics for each interaction
    - Tracks learning checkpoints over time
    - Provides insights into the AI's evolutionary learning
    """
    
    def __init__(self):
        """Initialize a new learning log"""
        # Main log storage
        self.interactions = []
        self.checkpoints = []
        self.validation_metrics = []
        
        # Metrics and statistics
        self.metrics = {
            "total_interactions": 0,
            "unique_topics": set(),
            "avg_validation_score": 0.0,
            "evolution_rate": 0.0,
            "last_checkpoint": None
        }
        
        # Try to load existing log
        self.load_logs()
    
    def log_interaction(self, user_query, ai_response, metadata=None):
        """
        Log a user-AI interaction
        
        Args:
            user_query: The user's question or prompt
            ai_response: The AI's response
            metadata: Optional metadata about the interaction
        
        Returns:
            interaction_id: ID of the logged interaction
        """
        # Generate a unique ID for this interaction
        interaction_id = str(uuid.uuid4())
        
        # Create timestamp
        timestamp = time.time()
        
        # Extract basic topics/keywords
        topics = self._extract_topics(user_query)
        
        # Update metrics
        self.metrics["total_interactions"] += 1
        self.metrics["unique_topics"].update(topics)
        
        # Create the interaction record
        interaction = {
            "id": interaction_id,
            "timestamp": timestamp,
            "date": datetime.datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S"),
            "user_query": user_query,
            "ai_response_summary": ai_response[:200] + "..." if len(ai_response) > 200 else ai_response,
            "topics": list(topics),
            "metadata": metadata or {}
        }
        
        # Add to log
        self.interactions.append(interaction)
        
        # Save logs
        self.save_logs()
        
        return interaction_id
    
    def log_validation(self, interaction_id, validation_results):
        """
        Log validation results for an interaction
        
        Args:
            interaction_id: ID of the interaction
            validation_results: Dictionary of validation results
        """
        # Find the interaction
        interaction = None
        for i in self.interactions:
            if i["id"] == interaction_id:
                interaction = i
                break
        
        if not interaction:
            return
        
        # Update interaction with validation results
        interaction["validation"] = {
            "mathematical_score": validation_results.get("mathematical_validation", 0.0),
            "theoretical_score": validation_results.get("theoretical_validation", 0.0),
            "notational_score": validation_results.get("notational_validation", 0.0),
            "overall_score": validation_results.get("overall_score", 0.0),
            "strengths": validation_results.get("strengths", []),
            "issues": validation_results.get("issues", [])
        }
        
        # Add to validation metrics log
        validation_entry = {
            "interaction_id": interaction_id,
            "timestamp": time.time(),
            "scores": {
                "mathematical": validation_results.get("mathematical_validation", 0.0),
                "theoretical": validation_results.get("theoretical_validation", 0.0),
                "notational": validation_results.get("notational_validation", 0.0),
                "overall": validation_results.get("overall_score", 0.0)
            }
        }
        self.validation_metrics.append(validation_entry)
        
        # Update average validation score
        total_score = 0.0
        count = 0
        for v in self.validation_metrics:
            if "scores" in v and "overall" in v["scores"]:
                total_score += v["scores"]["overall"]
                count += 1
        
        if count > 0:
            self.metrics["avg_validation_score"] = total_score / count
        
        # Save logs
        self.save_logs()
    
    def create_checkpoint(self, name=None, metadata=None):
        """
        Create a learning checkpoint
        
        Args:
            name: Optional name for this checkpoint
            metadata: Optional metadata about the checkpoint
        
        Returns:
            checkpoint_id: ID of the created checkpoint
        """
        # Generate checkpoint ID
        checkpoint_id = str(uuid.uuid4())
        
        # Create timestamp
        timestamp = time.time()
        
        # Generate name if not provided
        if not name:
            name = f"Checkpoint {len(self.checkpoints) + 1}"
        
        # Calculate metrics since last checkpoint
        last_checkpoint_time = 0
        if self.checkpoints:
            last_checkpoint_time = self.checkpoints[-1]["timestamp"]
        
        # Get interactions since last checkpoint
        interactions_since_last = [
            i for i in self.interactions
            if i["timestamp"] > last_checkpoint_time
        ]
        
        # Calculate average validation score since last checkpoint
        validation_scores = []
        for i in interactions_since_last:
            if "validation" in i and "overall_score" in i["validation"]:
                validation_scores.append(i["validation"]["overall_score"])
        
        avg_score_since_last = 0.0
        if validation_scores:
            avg_score_since_last = sum(validation_scores) / len(validation_scores)
        
        # Calculate improvement since last checkpoint
        improvement = 0.0
        if self.checkpoints:
            last_score = self.checkpoints[-1]["metrics"]["avg_validation_score"]
            if last_score > 0:
                improvement = (avg_score_since_last - last_score) / last_score
        
        # Create checkpoint metrics
        checkpoint_metrics = {
            "interactions_count": len(interactions_since_last),
            "avg_validation_score": avg_score_since_last,
            "improvement": improvement,
            "top_topics": self._get_top_topics(interactions_since_last, 5),
            "top_strengths": self._get_top_strengths(interactions_since_last, 3),
            "top_issues": self._get_top_issues(interactions_since_last, 3)
        }
        
        # Create checkpoint
        checkpoint = {
            "id": checkpoint_id,
            "name": name,
            "timestamp": timestamp,
            "date": datetime.datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S"),
            "metrics": checkpoint_metrics,
            "metadata": metadata or {}
        }
        
        # Add to checkpoints
        self.checkpoints.append(checkpoint)
        
        # Update last checkpoint in metrics
        self.metrics["last_checkpoint"] = checkpoint["date"]
        
        # Calculate evolution rate (improvement per checkpoint)
        total_improvement = 0.0
        for i, cp in enumerate(self.checkpoints):
            if i > 0:
                total_improvement += cp["metrics"]["improvement"]
        
        if len(self.checkpoints) > 1:
            self.metrics["evolution_rate"] = total_improvement / (len(self.checkpoints) - 1)
        
        # Save logs
        self.save_logs()
        
        return checkpoint_id
    
    def get_learning_insights(self):
        """
        Get insights into the AI's learning progress
        
        Returns:
            insights: Dictionary of learning insights
        """
        insights = {
            "summary": {
                "total_interactions": self.metrics["total_interactions"],
                "unique_topics": len(self.metrics["unique_topics"]),
                "avg_validation_score": self.metrics["avg_validation_score"],
                "evolution_rate": self.metrics["evolution_rate"],
                "checkpoints": len(self.checkpoints),
                "last_checkpoint": self.metrics["last_checkpoint"]
            },
            "validation_trends": self._get_validation_trends(),
            "topic_distribution": self._get_topic_distribution(),
            "strength_weakness_analysis": self._get_strength_weakness_analysis(),
            "improvement_areas": self._get_improvement_areas(),
            "top_performing_topics": self._get_top_performing_topics()
        }
        
        return insights
    
    def save_logs(self):
        """Save the learning logs to files"""
        # Ensure data directory exists
        os.makedirs("./data/learning", exist_ok=True)
        
        # Save interactions
        with open("./data/learning/interactions.json", "w") as f:
            # Convert set to list for serialization
            serializable_metrics = dict(self.metrics)
            serializable_metrics["unique_topics"] = list(self.metrics["unique_topics"])
            
            json.dump({
                "metrics": serializable_metrics,
                "interactions": self.interactions
            }, f, indent=2)
        
        # Save checkpoints
        with open("./data/learning/checkpoints.json", "w") as f:
            json.dump(self.checkpoints, f, indent=2)
        
        # Save validation metrics
        with open("./data/learning/validation_metrics.json", "w") as f:
            json.dump(self.validation_metrics, f, indent=2)
    
    def load_logs(self):
        """Load the learning logs from files"""
        try:
            # Ensure data directory exists
            os.makedirs("./data/learning", exist_ok=True)
            
            # Load interactions
            if os.path.exists("./data/learning/interactions.json"):
                with open("./data/learning/interactions.json", "r") as f:
                    data = json.load(f)
                    self.interactions = data.get("interactions", [])
                    
                    # Load metrics and convert topic list back to set
                    loaded_metrics = data.get("metrics", {})
                    if loaded_metrics:
                        self.metrics["total_interactions"] = loaded_metrics.get("total_interactions", 0)
                        self.metrics["unique_topics"] = set(loaded_metrics.get("unique_topics", []))
                        self.metrics["avg_validation_score"] = loaded_metrics.get("avg_validation_score", 0.0)
                        self.metrics["evolution_rate"] = loaded_metrics.get("evolution_rate", 0.0)
                        self.metrics["last_checkpoint"] = loaded_metrics.get("last_checkpoint")
            
            # Load checkpoints
            if os.path.exists("./data/learning/checkpoints.json"):
                with open("./data/learning/checkpoints.json", "r") as f:
                    self.checkpoints = json.load(f)
            
            # Load validation metrics
            if os.path.exists("./data/learning/validation_metrics.json"):
                with open("./data/learning/validation_metrics.json", "r") as f:
                    self.validation_metrics = json.load(f)
            
            return True
        except Exception as e:
            print(f"Error loading learning logs: {e}")
            return False
    
    def _extract_topics(self, text):
        """
        Extract topics/keywords from text
        
        Args:
            text: Text to extract topics from
            
        Returns:
            topics: Set of topics
        """
        # This is a simple keyword extraction
        # In a real implementation, this would use NLP techniques
        
        # List of domain-specific keywords to look for
        keywords = [
            "N·O·D·V·A·R", "NODVAR", "fractal", "logarithmic", "tesla", 
            "quantum", "holographic", "mathematical", "theoretical",
            "notational", "simulation", "validation", "tensor", "matrix",
            "harmonic", "oscillation", "visualization", "gravitational",
            "gradient", "coherence", "temporal", "compression", "encoding"
        ]
        
        # Convert text to lowercase for case-insensitive matching
        text_lower = text.lower()
        
        # Find matching keywords
        topics = set()
        for keyword in keywords:
            if keyword.lower() in text_lower:
                topics.add(keyword)
        
        return topics
    
    def _get_top_topics(self, interactions, count=5):
        """
        Get the top topics from a list of interactions
        
        Args:
            interactions: List of interaction records
            count: Number of top topics to return
            
        Returns:
            top_topics: List of top topics
        """
        # Count topics
        topic_counts = {}
        for interaction in interactions:
            for topic in interaction.get("topics", []):
                topic_counts[topic] = topic_counts.get(topic, 0) + 1
        
        # Sort by count
        sorted_topics = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return top N
        return [{"topic": topic, "count": count} for topic, count in sorted_topics[:count]]
    
    def _get_top_strengths(self, interactions, count=3):
        """
        Get the top strengths from a list of interactions
        
        Args:
            interactions: List of interaction records
            count: Number of top strengths to return
            
        Returns:
            top_strengths: List of top strengths
        """
        # Count strengths
        strength_counts = {}
        for interaction in interactions:
            if "validation" in interaction and "strengths" in interaction["validation"]:
                for strength in interaction["validation"]["strengths"]:
                    strength_counts[strength] = strength_counts.get(strength, 0) + 1
        
        # Sort by count
        sorted_strengths = sorted(strength_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return top N
        return [{"strength": strength, "count": count} for strength, count in sorted_strengths[:count]]
    
    def _get_top_issues(self, interactions, count=3):
        """
        Get the top issues from a list of interactions
        
        Args:
            interactions: List of interaction records
            count: Number of top issues to return
            
        Returns:
            top_issues: List of top issues
        """
        # Count issues
        issue_counts = {}
        for interaction in interactions:
            if "validation" in interaction and "issues" in interaction["validation"]:
                for issue in interaction["validation"]["issues"]:
                    issue_counts[issue] = issue_counts.get(issue, 0) + 1
        
        # Sort by count
        sorted_issues = sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return top N
        return [{"issue": issue, "count": count} for issue, count in sorted_issues[:count]]
    
    def _get_validation_trends(self):
        """
        Get trends in validation scores over time
        
        Returns:
            trends: Dictionary of validation score trends
        """
        if not self.validation_metrics:
            return {
                "overall_trend": "neutral",
                "mathematical_trend": "neutral",
                "theoretical_trend": "neutral",
                "notational_trend": "neutral",
                "data_points": []
            }
        
        # Convert timestamp to date for grouping
        data_points = []
        for v in self.validation_metrics:
            if "scores" in v and "timestamp" in v:
                date = datetime.datetime.fromtimestamp(v["timestamp"]).strftime("%Y-%m-%d")
                data_points.append({
                    "date": date,
                    "mathematical": v["scores"].get("mathematical", 0.0),
                    "theoretical": v["scores"].get("theoretical", 0.0),
                    "notational": v["scores"].get("notational", 0.0),
                    "overall": v["scores"].get("overall", 0.0)
                })
        
        # Sort data points by date
        data_points.sort(key=lambda x: x["date"])
        
        # Calculate trends
        trends = {
            "overall_trend": "neutral",
            "mathematical_trend": "neutral",
            "theoretical_trend": "neutral",
            "notational_trend": "neutral",
            "data_points": data_points
        }
        
        # If we have enough data points, calculate trends
        if len(data_points) >= 3:
            # Get first and last data points
            first = data_points[0]
            last = data_points[-1]
            
            # Calculate trends
            for field in ["overall", "mathematical", "theoretical", "notational"]:
                trend_field = f"{field}_trend"
                
                if last[field] > first[field] * 1.05:  # 5% improvement
                    trends[trend_field] = "improving"
                elif last[field] < first[field] * 0.95:  # 5% decline
                    trends[trend_field] = "declining"
                else:
                    trends[trend_field] = "stable"
        
        return trends
    
    def _get_topic_distribution(self):
        """
        Get distribution of topics across interactions
        
        Returns:
            distribution: List of topic distribution data
        """
        # Count topics across all interactions
        topic_counts = {}
        for interaction in self.interactions:
            for topic in interaction.get("topics", []):
                topic_counts[topic] = topic_counts.get(topic, 0) + 1
        
        # Sort by count
        sorted_topics = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return distribution
        return [{"topic": topic, "count": count} for topic, count in sorted_topics]
    
    def _get_strength_weakness_analysis(self):
        """
        Get analysis of strengths and weaknesses
        
        Returns:
            analysis: Dictionary of strength/weakness analysis
        """
        # Count strengths and weaknesses
        strength_counts = {}
        issue_counts = {}
        
        for interaction in self.interactions:
            if "validation" in interaction:
                for strength in interaction["validation"].get("strengths", []):
                    strength_counts[strength] = strength_counts.get(strength, 0) + 1
                
                for issue in interaction["validation"].get("issues", []):
                    issue_counts[issue] = issue_counts.get(issue, 0) + 1
        
        # Sort by count
        sorted_strengths = sorted(strength_counts.items(), key=lambda x: x[1], reverse=True)
        sorted_issues = sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return analysis
        return {
            "top_strengths": [{"strength": s, "count": c} for s, c in sorted_strengths[:5]],
            "top_issues": [{"issue": i, "count": c} for i, c in sorted_issues[:5]]
        }
    
    def _get_improvement_areas(self):
        """
        Get suggested areas for improvement
        
        Returns:
            areas: List of improvement areas
        """
        # This would normally use more sophisticated analysis
        # For now, just use the top issues as improvement areas
        
        analysis = self._get_strength_weakness_analysis()
        top_issues = analysis["top_issues"]
        
        # Map issues to improvement suggestions
        improvement_map = {
            "Needs stronger mathematical foundation": {
                "area": "Mathematical Precision",
                "suggestion": "Focus on adding more precise mathematical formulations and equations to responses."
            },
            "Theoretical framework needs refinement": {
                "area": "Theoretical Coherence",
                "suggestion": "Work on improving the integration of theoretical concepts, especially in relation to the N·O·D·V·A·R framework."
            },
            "Inconsistent notation usage": {
                "area": "Notational Consistency",
                "suggestion": "Standardize the use of notation, particularly for N·O·D·V·A·R components and mathematical expressions."
            },
            "Could more directly address the question": {
                "area": "Question Relevance",
                "suggestion": "Improve the direct connection between user questions and provided answers."
            },
            "Overall quality needs improvement": {
                "area": "Response Quality",
                "suggestion": "Focus on overall response quality by combining mathematical, theoretical, and notational improvements."
            }
        }
        
        # Generate improvement areas
        areas = []
        for issue in top_issues:
            issue_text = issue["issue"]
            if issue_text in improvement_map:
                area = improvement_map[issue_text]
                area["priority"] = issue["count"]
                areas.append(area)
            else:
                # Generic improvement area for unknown issues
                areas.append({
                    "area": "Response Enhancement",
                    "suggestion": f"Address the recurring issue: '{issue_text}'",
                    "priority": issue["count"]
                })
        
        return areas
    
    def _get_top_performing_topics(self):
        """
        Get the top performing topics based on validation scores
        
        Returns:
            topics: List of top performing topics
        """
        # Calculate average validation score by topic
        topic_scores = {}
        topic_counts = {}
        
        for interaction in self.interactions:
            if "validation" in interaction and "overall_score" in interaction["validation"]:
                score = interaction["validation"]["overall_score"]
                
                for topic in interaction.get("topics", []):
                    topic_scores[topic] = topic_scores.get(topic, 0.0) + score
                    topic_counts[topic] = topic_counts.get(topic, 0) + 1
        
        # Calculate averages
        topic_averages = {}
        for topic, total in topic_scores.items():
            count = topic_counts.get(topic, 1)
            topic_averages[topic] = total / count
        
        # Sort by average score
        sorted_topics = sorted(topic_averages.items(), key=lambda x: x[1], reverse=True)
        
        # Return top performers
        return [{"topic": topic, "avg_score": score} for topic, score in sorted_topics[:5]]

# Singleton instance
_learning_log = None

def get_learning_log():
    """
    Get the learning log instance
    
    Returns:
        log: LearningLog instance
    """
    global _learning_log
    
    if _learning_log is None:
        _learning_log = LearningLog()
    
    return _learning_log