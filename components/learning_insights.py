"""
Learning Insights - Interface for viewing AI learning logs and insights

This module provides a user interface for exploring the AI's learning logs,
insights, and evolutionary checkpoints. It allows users to monitor how the
AI's understanding improves over time.
"""

import streamlit as st
import os
import json
import datetime
import time
from typing import Dict, List, Any

# Import the learning log
from components.learning_log import get_learning_log

def render_learning_insights():
    """Render the Learning Insights interface"""
    st.title("🧠 AI Learning Insights")
    
    # Description of the learning system
    st.markdown("""
    This page provides insights into how the AI system learns and improves over time
    through interactions. The learning system:
    
    1. Records all user questions and AI responses
    2. Verifies responses against simulation data
    3. Identifies areas for improvement
    4. Creates periodic learning checkpoints
    5. Generates insights to enhance future responses
    """)
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["💡 Insights", "📚 Learning Logs", "🔄 Checkpoints"])
    
    # Get the learning log instance
    learning_log = get_learning_log()
    
    # Insights tab
    with tab1:
        st.subheader("Evolutionary Insights")
        st.markdown("These insights help improve the AI's responses by identifying areas for enhancement.")
        
        # Filter by topic
        topic_options = ["All Topics", "tesla_patterns", "nodvar_framework", "matrix_concepts", 
                        "quantum_concepts", "mathematical_concepts", "binary_concepts"]
        selected_topic = st.selectbox("Filter by Topic:", topic_options)
        
        # Get insights
        insights = learning_log.get_evolutionary_insights(
            topic=None if selected_topic == "All Topics" else selected_topic
        )
        
        if not insights:
            st.info("No insights available yet. Interact with the AI Expert Assistant to generate insights.")
        else:
            # Display insights
            for i, insight in enumerate(insights):
                with st.expander(f"Insight {i+1}: {insight.get('issue', 'Improvement opportunity')}"):
                    # Format the timestamp
                    timestamp = insight.get("timestamp", 0)
                    date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Display basic info
                    st.caption(f"Recorded on {date_str}")
                    st.markdown(f"**Topics:** {', '.join([t.replace('_', ' ') for t in insight.get('topics', [])])}")
                    st.markdown(f"**Importance:** {insight.get('importance', 0):.2f}")
                    
                    # Display the original question
                    if "question" in insight:
                        st.markdown("**Original Question:**")
                        st.markdown(f"> {insight['question']}")
                    
                    # Display improvement suggestion
                    if "improvement_suggestion" in insight:
                        st.markdown("**Improvement Suggestion:**")
                        st.markdown(f"💡 {insight['improvement_suggestion']}")
    
    # Learning Logs tab
    with tab2:
        st.subheader("Interaction Logs")
        st.markdown("Recent interactions between users and the AI system.")
        
        # Get interaction logs
        interaction_logs = _get_interaction_logs(limit=10)
        
        if not interaction_logs:
            st.info("No interaction logs available yet. Interact with the AI Expert Assistant to generate logs.")
        else:
            # Display interaction logs
            for i, log in enumerate(interaction_logs):
                with st.expander(f"Log {i+1}: {log.get('question', 'Interaction')}"):
                    # Format the timestamp
                    timestamp = log.get("timestamp", 0)
                    date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Display basic info
                    st.caption(f"Recorded on {date_str}")
                    
                    # Display the response
                    if "response" in log:
                        st.markdown("**AI Response:**")
                        st.markdown(log["response"])
                    
                    # Display metadata
                    if "metadata" in log:
                        metadata = log["metadata"]
                        
                        # Topics
                        if "topics" in metadata:
                            st.markdown(f"**Topics:** {', '.join([t.replace('_', ' ') for t in metadata['topics']])}")
                        
                        # Validation scores
                        if "validation_scores" in metadata:
                            scores = metadata["validation_scores"]
                            st.markdown("**Validation Scores:**")
                            
                            # Create columns for the scores
                            cols = st.columns(3)
                            
                            with cols[0]:
                                st.metric("Mathematical", f"{scores.get('mathematical_validation', 0):.2f}")
                            
                            with cols[1]:
                                st.metric("Theoretical", f"{scores.get('theoretical_validation', 0):.2f}")
                            
                            with cols[2]:
                                st.metric("Notational", f"{scores.get('notational_validation', 0):.2f}")
                            
                            st.markdown(f"**Overall Score:** {scores.get('overall_score', 0):.2f}")
    
    # Checkpoints tab
    with tab3:
        st.subheader("Learning Checkpoints")
        st.markdown("Periodic checkpoints capturing the AI's learning state.")
        
        # Get checkpoint logs
        checkpoint_logs = _get_checkpoint_logs()
        
        if not checkpoint_logs:
            st.info("No checkpoints available yet. Checkpoints are created automatically after multiple interactions.")
        else:
            # Display checkpoint logs
            for i, checkpoint in enumerate(checkpoint_logs):
                with st.expander(f"Checkpoint: {checkpoint.get('name', f'Checkpoint {i+1}')}"):
                    # Format the timestamp
                    timestamp = checkpoint.get("timestamp", 0)
                    date_str = datetime.datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Display basic info
                    st.caption(f"Created on {date_str}")
                    st.markdown(f"**Interactions:** {checkpoint.get('interaction_count', 0)}")
                    
                    # Display insights
                    if "insights" in checkpoint and checkpoint["insights"]:
                        st.markdown("**Top Insights:**")
                        
                        for j, insight in enumerate(checkpoint["insights"][:3]):  # Show only top 3
                            st.markdown(f"{j+1}. {insight.get('issue', 'Improvement opportunity')}")
                            
                        if len(checkpoint["insights"]) > 3:
                            st.caption(f"Plus {len(checkpoint['insights']) - 3} more insights")

def _get_interaction_logs(limit=10) -> List[Dict[str, Any]]:
    """Get the most recent interaction logs"""
    logs = []
    log_dir = os.path.join("./data/learning_logs/interactions")
    
    # Create directory if it doesn't exist
    if not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)
        return logs
    
    # Get all log files
    log_files = os.listdir(log_dir)
    
    # Sort by filename (which includes timestamp)
    log_files.sort(reverse=True)
    
    # Load the most recent logs
    for filename in log_files[:limit]:
        if filename.endswith('.json'):
            filepath = os.path.join(log_dir, filename)
            
            try:
                with open(filepath, 'r') as f:
                    log = json.load(f)
                    logs.append(log)
            except Exception as e:
                print(f"Error loading log {filename}: {e}")
    
    return logs

def _get_checkpoint_logs() -> List[Dict[str, Any]]:
    """Get all checkpoint logs"""
    logs = []
    log_dir = os.path.join("./data/learning_logs/checkpoints")
    
    # Create directory if it doesn't exist
    if not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)
        return logs
    
    # Get all log files
    log_files = os.listdir(log_dir)
    
    # Sort by filename (which includes timestamp)
    log_files.sort(reverse=True)
    
    # Load all checkpoint logs
    for filename in log_files:
        if filename.endswith('.json'):
            filepath = os.path.join(log_dir, filename)
            
            try:
                with open(filepath, 'r') as f:
                    log = json.load(f)
                    logs.append(log)
            except Exception as e:
                print(f"Error loading checkpoint {filename}: {e}")
    
    return logs