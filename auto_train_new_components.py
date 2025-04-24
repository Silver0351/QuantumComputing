"""
Auto Train New Components

This script automatically runs the AI training for new system components:
1. Fractal String Convergence
2. System Sequential Development Understanding

It leverages the existing training runner infrastructure to perform specialized
training for these new components.
"""

import os
import json
import time
import logging
import sys
import subprocess
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/new_components_training.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

# Training data files
FRACTAL_STRING_TRAINING_FILE = "training_data/fractal_string_convergence_training.json"
SEQUENTIAL_DEV_TRAINING_FILE = "training_data/system_sequential_development_training.json"

# Completed training record
COMPLETED_TRAINING_FILE = "training_data/completed_training.json"

def load_training_set(file_path):
    """Load a training set from a JSON file"""
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                return data.get("examples", [])
        except Exception as e:
            logging.error(f"Error loading training file {file_path}: {str(e)}")
    else:
        logging.error(f"Training file not found: {file_path}")
    return []

def load_completed_iterations():
    """Load record of completed training iterations"""
    if os.path.exists(COMPLETED_TRAINING_FILE):
        try:
            with open(COMPLETED_TRAINING_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            logging.error(f"Error loading completed training file: {str(e)}")
    return {
        "standard": [],
        "theoretical": [],
        "mathematical": [],
        "tab_exploration": [],
        "specialized": [],
        "linguistic": [],
        "fractal_calculus": [],
        "fractal_string_convergence": [],
        "system_sequential_development": []
    }

def save_completed_iteration(set_name, iteration_id):
    """Save a record of completed training iteration"""
    completed = load_completed_iterations()
    
    if iteration_id not in completed.get(set_name, []):
        completed.setdefault(set_name, []).append(iteration_id)
        
        try:
            with open(COMPLETED_TRAINING_FILE, 'w') as f:
                json.dump(completed, f, indent=2)
            logging.info(f"Saved completion record for {set_name} iteration {iteration_id}")
        except Exception as e:
            logging.error(f"Error saving completion record: {str(e)}")

def check_api_key():
    """Check if either Anthropic or OpenAI API key is available"""
    anthropic_key = os.environ.get('ANTHROPIC_API_KEY')
    openai_key = os.environ.get('OPENAI_API_KEY')
    
    if not anthropic_key and not openai_key:
        logging.error("No API keys found. Set either ANTHROPIC_API_KEY or OPENAI_API_KEY environment variable.")
        return False
    
    if anthropic_key:
        logging.info("Using Anthropic API for training")
    else:
        logging.info("Using OpenAI API for training")
    
    return True

def call_anthropic_api(prompt, max_tokens=1000, temperature=0.5):
    """
    Call the Anthropic Claude API directly.
    
    Args:
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    try:
        import anthropic
        
        client = anthropic.Anthropic(
            api_key=os.environ.get('ANTHROPIC_API_KEY'),
        )
        
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",  # the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return message.content[0].text
    except Exception as e:
        logging.error(f"Error calling Anthropic API: {str(e)}")
        return None

def call_openai_api(prompt, max_tokens=1000, temperature=0.5):
    """
    Call the OpenAI API directly.
    
    Args:
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    try:
        from openai import OpenAI
        
        client = OpenAI(
            api_key=os.environ.get('OPENAI_API_KEY'),
        )
        
        # the newest OpenAI model is "gpt-4o" which was released May 13, 2024
        # do not change this unless explicitly requested by the user
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        return response.choices[0].message.content
    except Exception as e:
        logging.error(f"Error calling OpenAI API: {str(e)}")
        return None

def call_ai_api(prompt, max_tokens=1000, temperature=0.5):
    """Call either Anthropic or OpenAI API based on available keys"""
    if os.environ.get('ANTHROPIC_API_KEY'):
        return call_anthropic_api(prompt, max_tokens, temperature)
    elif os.environ.get('OPENAI_API_KEY'):
        return call_openai_api(prompt, max_tokens, temperature)
    else:
        logging.error("No API keys available")
        return None

def train_fractal_string_convergence():
    """Train the AI on the fractal string convergence framework"""
    logging.info("Starting fractal string convergence training")
    
    examples = load_training_set(FRACTAL_STRING_TRAINING_FILE)
    completed = load_completed_iterations()
    completed_examples = set(completed.get("fractal_string_convergence", []))
    
    if not examples:
        logging.error("No training examples found for fractal string convergence")
        return False
    
    logging.info(f"Found {len(examples)} training examples for fractal string convergence")
    
    success_count = 0
    
    for example in examples:
        example_id = example.get("id")
        
        # Skip if already completed
        if example_id in completed_examples:
            logging.info(f"Skipping already completed example: {example_id}")
            success_count += 1
            continue
        
        question = example.get("question", "")
        expected_answer = example.get("answer", "")
        
        if not question or not expected_answer:
            logging.warning(f"Skipping example {example_id}: missing question or expected answer")
            continue
        
        # Construct the training prompt
        prompt = f"""
        As an AI assistant for a specialized quantum computational research platform,
        you're being trained on the Fractal String Convergence framework. Please provide
        your understanding of the following concept:
        
        QUESTION: {question}
        
        Provide a detailed and technically accurate response while maintaining clarity.
        """
        
        logging.info(f"Processing training example: {example_id}")
        
        # Call the API
        response = call_ai_api(prompt, max_tokens=1000, temperature=0.3)
        
        if response:
            # Simple evaluation - check for key terms and concepts
            # In a real implementation, this would be more sophisticated
            key_terms = [
                "weighted", "boundary conditions", "dimensional", "convergence", 
                "fractal", "proportionality", "dimensional hierarchy", "coherence"
            ]
            
            score = sum(1 for term in key_terms if term.lower() in response.lower()) / len(key_terms)
            
            if score >= 0.5:  # Simple threshold
                logging.info(f"Successfully completed example {example_id} with score: {score:.2f}")
                save_completed_iteration("fractal_string_convergence", example_id)
                success_count += 1
            else:
                logging.warning(f"Example {example_id} failed with low score: {score:.2f}")
                
            # Add a small delay to avoid rate limits
            time.sleep(1)
        else:
            logging.error(f"Failed to get response for example {example_id}")
    
    success_rate = success_count / len(examples) if examples else 0
    logging.info(f"Completed fractal string convergence training with success rate: {success_rate:.2f}")
    
    return success_rate >= 0.8  # Success if 80% of examples passed

def train_system_sequential_development():
    """Train the AI on the system sequential development understanding"""
    logging.info("Starting system sequential development training")
    
    examples = load_training_set(SEQUENTIAL_DEV_TRAINING_FILE)
    completed = load_completed_iterations()
    completed_examples = set(completed.get("system_sequential_development", []))
    
    if not examples:
        logging.error("No training examples found for system sequential development")
        return False
    
    logging.info(f"Found {len(examples)} training examples for system sequential development")
    
    success_count = 0
    
    for example in examples:
        example_id = example.get("id")
        
        # Skip if already completed
        if example_id in completed_examples:
            logging.info(f"Skipping already completed example: {example_id}")
            success_count += 1
            continue
        
        question = example.get("question", "")
        expected_answer = example.get("answer", "")
        
        if not question or not expected_answer:
            logging.warning(f"Skipping example {example_id}: missing question or expected answer")
            continue
        
        # Construct the training prompt
        prompt = f"""
        As an AI assistant for a specialized quantum computational research platform,
        you're being trained on understanding the sequential development of the system.
        Please provide your understanding of the following concept:
        
        QUESTION: {question}
        
        Provide a detailed and technically accurate response that clearly shows how the
        system components build upon each other in chronological order.
        """
        
        logging.info(f"Processing training example: {example_id}")
        
        # Call the API
        response = call_ai_api(prompt, max_tokens=1000, temperature=0.3)
        
        if response:
            # Simple evaluation - check for key terms and concepts
            # In a real implementation, this would be more sophisticated
            key_terms = [
                "sequential", "chronological", "build upon", "foundation", 
                "evolution", "development", "binary standing wave", "multidimensional fractal calculus"
            ]
            
            score = sum(1 for term in key_terms if term.lower() in response.lower()) / len(key_terms)
            
            if score >= 0.5:  # Simple threshold
                logging.info(f"Successfully completed example {example_id} with score: {score:.2f}")
                save_completed_iteration("system_sequential_development", example_id)
                success_count += 1
            else:
                logging.warning(f"Example {example_id} failed with low score: {score:.2f}")
                
            # Add a small delay to avoid rate limits
            time.sleep(1)
        else:
            logging.error(f"Failed to get response for example {example_id}")
    
    success_rate = success_count / len(examples) if examples else 0
    logging.info(f"Completed system sequential development training with success rate: {success_rate:.2f}")
    
    return success_rate >= 0.8  # Success if 80% of examples passed

def run_training_automatically():
    """Run training automatically for all new components"""
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    logging.info("Starting automated training for new components")
    
    # Check for API keys
    if not check_api_key():
        return False
    
    # Run fractal string convergence training
    string_success = train_fractal_string_convergence()
    
    # Run system sequential development training
    seq_success = train_system_sequential_development()
    
    # Log overall results
    if string_success and seq_success:
        logging.info("All training completed successfully")
        return True
    else:
        logging.warning("Training completed with some failures")
        return False

if __name__ == "__main__":
    run_training_automatically()