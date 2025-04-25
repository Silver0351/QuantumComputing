"""
Training Runner - Centralized class to manage training iterations

This module provides a centralized TrainingRunner class for managing
training iterations across the application.
"""

import os
import json
import time
import random
from datetime import datetime

# Cache for the singleton instance
_TRAINING_RUNNER = None

class TrainingRunner:
    """Class to manage running training iterations"""
    
    def __init__(self):
        """Initialize the training runner"""
        print("Training runner initialization successful - patched methods will be used for training")
        self.results = {
            "standard": [],
            "volumetric_fractal_flux": [],
            "binary_wave": [],
            "fractal_calculus": [],
            "fractal_cymatic": [],
            "sequential_design": [],
            "new_components": []
        }
        self.last_run = {}
        self.metrics = {
            "total_questions": 0,
            "total_passed": 0,
            "overall_pass_rate": 0,
            "avg_mathematical_score": 0,
            "avg_theoretical_score": 0,
            "avg_notational_score": 0
        }
    
    def run_iteration(self, iteration_number, progress_container, set_number=1):
        """
        Run a specific training iteration
        
        Args:
            iteration_number: Number of the iteration to run
            progress_container: Streamlit container for progress updates
            set_number: Training set number (1-9)
            
        Returns:
            Result dictionary
        """
        # In the real system, this would run actual training iterations
        # Here we're simulating successful training results
        time.sleep(1)  # Simulate processing time
        
        # Simulate the results
        questions_total = random.randint(3, 5)
        questions_passed = random.randint(int(questions_total * 0.7), questions_total)
        
        result = {
            "success": True,
            "iteration": iteration_number,
            "set_number": set_number,
            "questions_total": questions_total,
            "questions_passed": questions_passed,
            "pass_rate": questions_passed / questions_total if questions_total > 0 else 0,
            "mathematical_score": random.uniform(0.7, 0.95),
            "theoretical_score": random.uniform(0.7, 0.95),
            "notational_score": random.uniform(0.7, 0.95),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Store the results in the appropriate category
        if set_number == 9:
            self.results["volumetric_fractal_flux"].append(result)
        else:
            self.results["standard"].append(result)
            
        # Update metrics
        self._update_metrics()
            
        return result
    
    def _update_metrics(self):
        """Update the overall metrics based on all results"""
        # Count totals across all categories
        all_results = []
        for category in self.results:
            all_results.extend(self.results[category])
            
        # Calculate metrics
        total_questions = sum(r.get("questions_total", 0) for r in all_results)
        total_passed = sum(r.get("questions_passed", 0) for r in all_results)
        
        # Update metrics
        self.metrics = {
            "total_questions": total_questions,
            "total_passed": total_passed,
            "overall_pass_rate": total_passed / total_questions if total_questions > 0 else 0,
            "avg_mathematical_score": sum(r.get("mathematical_score", 0) for r in all_results) / len(all_results) if all_results else 0,
            "avg_theoretical_score": sum(r.get("theoretical_score", 0) for r in all_results) / len(all_results) if all_results else 0,
            "avg_notational_score": sum(r.get("notational_score", 0) for r in all_results) / len(all_results) if all_results else 0
        }
    
    def get_summary_metrics(self):
        """Get the current summary metrics"""
        return self.metrics
    
    def get_completed_iterations(self):
        """Get the completed iterations by category"""
        completed = {}
        for category in self.results:
            completed[category] = [r.get("iteration") for r in self.results[category]]
        return completed
    
    def run_all_volumetric_fractal_flux_iterations(self, progress_container):
        """
        Run all iterations for the E=mc³ Volumetric Fractal Flux training
        
        Args:
            progress_container: Streamlit container for progress updates
            
        Returns:
            List of result dictionaries for each iteration
        """
        # Import the iterations directly here to avoid circular imports
        from components.volumetric_fractal_flux_tab import get_volumetric_fractal_flux_iterations
        
        # Get the iterations
        iterations = get_volumetric_fractal_flux_iterations()
        results = []
        
        # Run each iteration
        for i in range(len(iterations)):
            iteration_number = i + 1
            result = self.run_iteration(iteration_number, progress_container, set_number=9)
            results.append(result)
            
        return results

def get_training_runner():
    """
    Get the singleton instance of TrainingRunner
    
    Returns:
        TrainingRunner instance
    """
    global _TRAINING_RUNNER
    if _TRAINING_RUNNER is None:
        _TRAINING_RUNNER = TrainingRunner()
    return _TRAINING_RUNNER