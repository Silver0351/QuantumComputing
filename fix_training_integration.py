"""
Integration module to apply robust error handling fixes to the TrainingRunner class.
This module uses monkey patching to safely update the training methods without
modifying the original files directly.
"""

import sys
import importlib
from training_runner_fixes import TrainingRunnerFixes

def apply_training_runner_fixes():
    """
    Apply fixes to the TrainingRunner class methods to improve error handling
    and ensure training completion across all specialized training modules.
    
    This function safely monkey patches the necessary methods in the TrainingRunner class
    without requiring modification to the original source files.
    """
    try:
        # Dynamically import the training_runner module
        training_runner_module = importlib.import_module('components.training_runner')
        
        # Get the TrainingRunner class
        training_runner_class = getattr(training_runner_module, 'TrainingRunner')
        
        # Apply the fixes by replacing the methods
        training_runner_class.run_fractal_calculus_iteration = TrainingRunnerFixes.run_fractal_calculus_iteration
        training_runner_class.run_fractal_string_convergence_iteration = TrainingRunnerFixes.run_fractal_string_convergence_iteration
        training_runner_class.run_sequential_development_iteration = TrainingRunnerFixes.run_sequential_development_iteration
        
        print("Successfully applied fixes to TrainingRunner class")
        return True
    except Exception as e:
        print(f"Error applying fixes to TrainingRunner: {e}")
        return False

# This will be imported and called in main.py
def initialize_fixes():
    """
    Initialize all fixes and patches for the application.
    """
    apply_training_runner_fixes()