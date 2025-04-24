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
from datetime import datetime
import streamlit as st
from components.training_runner import run_training_iteration
from components.ai_core import initialize_ai, get_ai_expert

# Configuration
TRAINING_SETS = [
    {
        "name": "fractal_string_convergence",
        "description": "Training on the Fractal String Convergence tab concepts and mechanisms",
        "file_path": "training_data/fractal_string_convergence_training.json"
    },
    {
        "name": "system_sequential_development",
        "description": "Training on understanding the sequential development timeline of the system",
        "file_path": "training_data/system_sequential_development_training.json"
    }
]

# Ensure directories exist
os.makedirs("training_data", exist_ok=True)
os.makedirs("training_data/iterations", exist_ok=True)
os.makedirs("training_data/responses", exist_ok=True)

def load_training_set(file_path):
    """Load a training set from a JSON file"""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading training set from {file_path}: {str(e)}")
        return None

def save_completed_iteration(set_name, iteration_number):
    """Save a record of completed training iteration"""
    completed_file = os.path.join("training_data", "completed_iterations.json")
    
    # Load existing data if it exists
    if os.path.exists(completed_file):
        try:
            with open(completed_file, 'r') as f:
                completed_data = json.load(f)
        except:
            completed_data = {}
    else:
        completed_data = {}
    
    # Update with new iteration
    if set_name not in completed_data:
        completed_data[set_name] = []
    
    if iteration_number not in completed_data[set_name]:
        completed_data[set_name].append(iteration_number)
        completed_data[set_name].sort()
    
    # Save back to file
    with open(completed_file, 'w') as f:
        json.dump(completed_data, f, indent=2)

def run_training_automatically():
    """Run training automatically for all new components"""
    print("\n=== Starting Automated Training for New Components ===\n")
    
    # Initialize AI if needed
    initialize_ai()
    
    # Train each set
    for training_set in TRAINING_SETS:
        set_name = training_set["name"]
        file_path = training_set["file_path"]
        description = training_set["description"]
        
        print(f"\n--- Training Set: {set_name} ---")
        print(f"Description: {description}")
        
        # Load the training set
        training_data = load_training_set(file_path)
        if not training_data:
            print(f"Skipping {set_name} due to loading error")
            continue
        
        examples = training_data.get("examples", [])
        print(f"Found {len(examples)} training examples")
        
        # Run training for each example
        for i, example in enumerate(examples):
            example_id = example.get("id", f"example_{i+1}")
            print(f"\nTraining example {i+1}/{len(examples)}: {example_id}")
            
            # Start timing
            start_time = time.time()
            
            # Run the training iteration
            result = run_training_iteration(
                set_name=set_name,
                example_id=example_id,
                question=example["question"],
                expected_answer=example["answer"],
                model_type="anthropic" if i % 2 == 0 else "openai",  # Alternate between models
                temperature=0.3,
                max_tokens=2000
            )
            
            # Calculate time taken
            time_taken = time.time() - start_time
            
            # Log result
            if result:
                print(f"✓ Training successful ({time_taken:.2f}s)")
                # Save record of completion
                save_completed_iteration(set_name, example_id)
            else:
                print(f"✗ Training failed ({time_taken:.2f}s)")
            
            # Small delay between iterations to prevent rate limiting
            time.sleep(2)
    
    print("\n=== Automated Training Complete ===\n")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    run_training_automatically()