"""
Auto-training script for Temporal Energy Circuits.

This script automatically trains the AI on the Temporal Energy Circuits tab
by adding appropriate training iterations and executing them without user interaction.
"""

import os
import sys
import json
import time
from datetime import datetime

def run_temporal_energy_circuits_training():
    """
    Run the temporal energy circuits training automatically.
    
    This will:
    1. Import the temporal energy circuits training module
    2. Run the auto-training function for all temporal energy concepts
    3. Print training status and results
    """
    print("Starting Temporal Energy Circuits Training...")
    
    try:
        from components.temporal_energy_circuits_training import auto_train_temporal_energy_circuits
        
        # Fix path for imports
        sys.path.append('.')
        
        # Run the auto-training function
        print("Initializing training on temporal energy circuits concepts...")
        results = auto_train_temporal_energy_circuits()
        
        if results:
            # Calculate overall metrics
            total_concepts = len(results)
            completed_concepts = sum(1 for r in results if r.get("topics_coverage_avg", 0) >= 0.7)
            
            # Count total questions
            total_questions = sum(len(r.get("questions", [])) for r in results)
            passed_questions = sum(sum(1 for q in r.get("questions", []) if q.get("passed", False)) for r in results)
            
            # Calculate average scores
            avg_mathematical = sum(r.get("mathematical_score_avg", 0) for r in results) / total_concepts if total_concepts else 0
            avg_theoretical = sum(r.get("theoretical_score_avg", 0) for r in results) / total_concepts if total_concepts else 0
            avg_notational = sum(r.get("notational_score_avg", 0) for r in results) / total_concepts if total_concepts else 0
            avg_coverage = sum(r.get("topics_coverage_avg", 0) for r in results) / total_concepts if total_concepts else 0
            
            # Print summary
            print("\n=== TEMPORAL ENERGY CIRCUITS TRAINING SUMMARY ===")
            print(f"Total Concepts Processed: {total_concepts}")
            print(f"Concepts Successfully Validated: {completed_concepts} ({completed_concepts/total_concepts*100:.1f}%)")
            print(f"Questions Passed: {passed_questions}/{total_questions} ({passed_questions/total_questions*100:.1f}%)")
            print("\nAverage Scores:")
            print(f"  Mathematical: {avg_mathematical:.2f}")
            print(f"  Theoretical: {avg_theoretical:.2f}")
            print(f"  Notational: {avg_notational:.2f}")
            print(f"  Topic Coverage: {avg_coverage:.2f}")
            print("=========================================")
            
            # Save summary
            summary = {
                "timestamp": datetime.now().isoformat(),
                "total_concepts": total_concepts,
                "completed_concepts": completed_concepts,
                "total_questions": total_questions,
                "passed_questions": passed_questions,
                "avg_mathematical": avg_mathematical,
                "avg_theoretical": avg_theoretical,
                "avg_notational": avg_notational,
                "avg_coverage": avg_coverage
            }
            
            with open("temporal_energy_circuits_training_summary.json", "w") as f:
                json.dump(summary, f, indent=2)
            
            print("Training summary saved.")
            return True
        else:
            print("Error: No results returned from training")
            return False
            
    except Exception as e:
        print(f"Error during temporal energy circuits training: {e}")
        return False

if __name__ == "__main__":
    run_temporal_energy_circuits_training()