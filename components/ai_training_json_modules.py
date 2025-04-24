"""
AI Training JSON Modules

This module provides functionality to load and process training questions from JSON files
for specialized training modules such as fractal calculus, fractal string convergence,
and system sequential development.
"""

import json
import os
from typing import List, Dict, Any, Optional

# Training data file paths
FRACTAL_CALCULUS_TRAINING_FILE = "training_data/fractal_calculus_training.json"
FRACTAL_STRING_CONVERGENCE_TRAINING_FILE = "training_data/fractal_string_convergence_training.json"
SEQUENTIAL_DEV_TRAINING_FILE = "training_data/system_sequential_development_training.json"

def load_training_json(file_path: str) -> Dict[str, Any]:
    """
    Load a training JSON file
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        The loaded JSON data as a dictionary
    """
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading training file {file_path}: {str(e)}")
    return {}

def get_questions_from_topic(topic_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Extract questions from a topic
    
    Args:
        topic_data: Topic dictionary from the training JSON
        
    Returns:
        List of question dictionaries
    """
    return topic_data.get("questions", [])

def get_fractal_calculus_questions(iteration_number: int) -> List[Dict[str, Any]]:
    """
    Get fractal calculus questions for a specific iteration
    
    Args:
        iteration_number: The iteration number (1-based)
        
    Returns:
        List of question dictionaries for the specified iteration
    """
    data = load_training_json(FRACTAL_CALCULUS_TRAINING_FILE)
    if not data:
        return []
        
    # Get all topics
    topics = data.get("topics", [])
    
    # Check if iteration number is valid
    if iteration_number < 1 or iteration_number > len(topics):
        return []
    
    # Get the topic for this iteration (1-based)
    topic = topics[iteration_number - 1]
    
    # Return the questions for this topic
    return get_questions_from_topic(topic)

def get_fractal_calculus_total_iterations() -> int:
    """
    Get the total number of fractal calculus iterations available
    
    Returns:
        Total number of available iterations
    """
    data = load_training_json(FRACTAL_CALCULUS_TRAINING_FILE)
    return len(data.get("topics", []))

def get_fractal_string_convergence_questions(iteration_number: int) -> List[Dict[str, Any]]:
    """
    Get fractal string convergence questions for a specific iteration
    
    Args:
        iteration_number: The iteration number (1-based)
        
    Returns:
        List of question dictionaries for the specified iteration
    """
    data = load_training_json(FRACTAL_STRING_CONVERGENCE_TRAINING_FILE)
    if not data:
        return []
        
    # Get all topics
    topics = data.get("topics", [])
    
    # Check if iteration number is valid
    if iteration_number < 1 or iteration_number > len(topics):
        return []
    
    # Get the topic for this iteration (1-based)
    topic = topics[iteration_number - 1]
    
    # Return the questions for this topic
    return get_questions_from_topic(topic)

def get_fractal_string_convergence_total_iterations() -> int:
    """
    Get the total number of fractal string convergence iterations available
    
    Returns:
        Total number of available iterations
    """
    data = load_training_json(FRACTAL_STRING_CONVERGENCE_TRAINING_FILE)
    return len(data.get("topics", []))

def get_sequential_development_questions(iteration_number: int) -> List[Dict[str, Any]]:
    """
    Get system sequential development questions for a specific iteration
    
    Args:
        iteration_number: The iteration number (1-based)
        
    Returns:
        List of question dictionaries for the specified iteration
    """
    data = load_training_json(SEQUENTIAL_DEV_TRAINING_FILE)
    if not data:
        return []
        
    # Get all topics
    topics = data.get("topics", [])
    
    # Check if iteration number is valid
    if iteration_number < 1 or iteration_number > len(topics):
        return []
    
    # Get the topic for this iteration (1-based)
    topic = topics[iteration_number - 1]
    
    # Return the questions for this topic
    return get_questions_from_topic(topic)

def get_sequential_development_total_iterations() -> int:
    """
    Get the total number of system sequential development iterations available
    
    Returns:
        Total number of available iterations
    """
    data = load_training_json(SEQUENTIAL_DEV_TRAINING_FILE)
    return len(data.get("topics", []))