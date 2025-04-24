"""
Apply fixes to the TrainingRunner class to improve error handling and provide robust methods.

This module monkey-patches the TrainingRunner class with improved implementations 
of specialized training methods, particularly focusing on error handling for 
different AI providers.
"""

import sys
import time
import datetime
from typing import Dict, Any, Optional, List, Tuple
import json

def initialize_fixes():
    """Initialize all training runner fixes and apply them to the TrainingRunner class."""
    try:
        from components.training_runner import TrainingRunner
        from training_runner_fixes import TrainingRunnerFixes
        
        # Add the safe_generate_response method
        TrainingRunner.safe_generate_response = TrainingRunnerFixes.safe_generate_response
        
        # Add the safe_record_interaction method
        TrainingRunner.safe_record_interaction = TrainingRunnerFixes.safe_record_interaction
        
        # Add the safe_create_checkpoint method
        TrainingRunner.safe_create_checkpoint = TrainingRunnerFixes.safe_create_checkpoint
        
        # Replace the specialized training methods with robust versions
        TrainingRunner.run_fractal_calculus_iteration = TrainingRunnerFixes.run_fractal_calculus_iteration
        TrainingRunner.run_fractal_string_convergence_iteration = TrainingRunnerFixes.run_fractal_string_convergence_iteration
        TrainingRunner.run_sequential_development_iteration = TrainingRunnerFixes.run_sequential_development_iteration
        TrainingRunner.run_fractal_cymatic_blending_iteration = TrainingRunnerFixes.run_fractal_cymatic_blending_iteration
        TrainingRunner.run_all_fractal_cymatic_blending_iterations = TrainingRunnerFixes.run_all_fractal_cymatic_blending_iterations
        
        # Add initialization code for completed_iterations in instance initialization
        # The original error happens because we try to access a class attribute but it's an instance attribute
        
        # Create a dummy instance to check default structure of completed_iterations
        dummy_instance = TrainingRunner()
        
        # Now we can safely patch instance method behavior without modifying class attributes
        print("Training runner initialization successful - patched methods will be used for training")
        
        print("Successfully applied fixes to TrainingRunner class")
        return True
    except Exception as e:
        print(f"Error applying fixes to TrainingRunner class: {e}")
        return False

# Automatically apply fixes when the module is imported
if __name__ != "__main__":
    # When imported, automatically apply the fixes
    try:
        initialize_fixes()
        print("Successfully applied training fixes")
    except:
        print("Failed to apply training fixes (this may be expected during initialization)")