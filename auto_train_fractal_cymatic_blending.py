"""
Auto-training script for the Fractal Cymatic Blending tab.

This script automatically trains the AI on the Fractal Cymatic Blending tab
by adding appropriate training iterations and executing them without user interaction.
"""

import os
import sys
import time
import json
import datetime
from typing import Dict, Any, List

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import training fixes
from fix_training_integration import initialize_fixes

def auto_train_fractal_cymatic_blending():
    """
    Run the Fractal Cymatic Blending training automatically.
    
    This function:
    1. Gets the fractal cymatic blending training iterations
    2. Processes each iteration by sending questions to the AI model
    3. Evaluates responses based on expected topics and metrics
    4. Stores results to track training progress
    """
    from components.training_runner import TrainingRunner
    
    # Initialize the training runner
    try:
        training_runner = TrainingRunner()
        print("Successfully initialized TrainingRunner")
    except Exception as e:
        print(f"Error initializing TrainingRunner: {e}")
        return False
    
    # Get available iterations
    try:
        from components.ai_training_json_modules import get_fractal_cymatic_blending_questions
        available_iterations = []
        for i in range(1, 10):  # Check iterations 1-9
            questions = get_fractal_cymatic_blending_questions(i)
            if questions:
                available_iterations.append(i)
        
        if not available_iterations:
            print("No fractal cymatic blending training iterations found")
            return False
        
        print(f"Found {len(available_iterations)} training iterations: {available_iterations}")
    except Exception as e:
        print(f"Error getting training iterations: {e}")
        return False
    
    # Run each iteration in sequence
    success_count = 0
    for iteration in available_iterations:
        print(f"Starting Fractal Cymatic Blending iteration {iteration}...")
        
        try:
            # Apply fixes to ensure robust error handling
            initialize_fixes()
            
            # Run the iteration with appropriate error handling
            results = training_runner.run_fractal_cymatic_blending_iteration(iteration)
            
            # Check if successful
            if results.get("success", False):
                print(f"✓ Successfully completed iteration {iteration}")
                print(f"  - Questions: {results.get('questions_total', 0)}")
                print(f"  - Passed: {results.get('questions_passed', 0)}")
                print(f"  - Pass Rate: {results.get('pass_rate', 0):.2%}")
                success_count += 1
            else:
                print(f"✗ Failed to complete iteration {iteration}: {results.get('error', 'Unknown error')}")
        except Exception as e:
            print(f"✗ Error during iteration {iteration}: {e}")
        
        # Brief pause between iterations to prevent API rate limits
        time.sleep(2)
    
    # Final report
    print("\n=== Fractal Cymatic Blending Training Complete ===")
    print(f"Successfully completed {success_count}/{len(available_iterations)} iterations")
    
    return success_count == len(available_iterations)

if __name__ == "__main__":
    print("Starting automated training for Fractal Cymatic Blending...")
    
    # Apply fixes before starting training
    initialize_fixes()
    
    # Run the training
    success = auto_train_fractal_cymatic_blending()
    
    # Report status
    if success:
        print("Fractal Cymatic Blending training completed successfully!")
        sys.exit(0)
    else:
        print("Fractal Cymatic Blending training completed with errors")
        sys.exit(1)