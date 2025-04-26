"""
Auto-training script for all 34 Mathematical Proofs.

This script automatically trains the AI on all 34 mathematical proofs from the System Verification tab
by using our comprehensive training module and executing it without user interaction.
"""

import os
import sys
import time
import json
from datetime import datetime

def run_mathematical_proofs_training():
    """
    Run the mathematical proofs training automatically.
    
    This will:
    1. Import the mathematical proofs training module
    2. Run the auto-training function for all 34 proofs
    3. Print training status and results
    """
    print("Starting Mathematical Proofs Training...")
    
    try:
        from components.mathematical_proofs_training import auto_train_mathematical_proofs
        
        # Fix path for imports
        sys.path.append('.')
        
        # Run the auto-training function
        print("Initializing training on all 34 mathematical proofs...")
        results = auto_train_mathematical_proofs()
        
        if results:
            # Calculate overall metrics
            total_proofs = len(results)
            completed_proofs = sum(1 for r in results if r.get("topics_coverage_avg", 0) >= 0.7)
            
            # Count total questions
            total_questions = sum(len(r.get("questions", [])) for r in results)
            passed_questions = sum(sum(1 for q in r.get("questions", []) if q.get("passed", False)) for r in results)
            
            # Calculate average scores
            avg_mathematical = sum(r.get("mathematical_score_avg", 0) for r in results) / total_proofs if total_proofs else 0
            avg_theoretical = sum(r.get("theoretical_score_avg", 0) for r in results) / total_proofs if total_proofs else 0
            avg_notational = sum(r.get("notational_score_avg", 0) for r in results) / total_proofs if total_proofs else 0
            avg_coverage = sum(r.get("topics_coverage_avg", 0) for r in results) / total_proofs if total_proofs else 0
            
            # Print summary
            print("\n=== MATHEMATICAL PROOFS TRAINING SUMMARY ===")
            print(f"Total Proofs Processed: {total_proofs}")
            print(f"Proofs Successfully Validated: {completed_proofs} ({completed_proofs/total_proofs*100:.1f}%)")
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
                "total_proofs": total_proofs,
                "completed_proofs": completed_proofs,
                "total_questions": total_questions,
                "passed_questions": passed_questions,
                "avg_mathematical": avg_mathematical,
                "avg_theoretical": avg_theoretical,
                "avg_notational": avg_notational,
                "avg_coverage": avg_coverage
            }
            
            with open("mathematical_proofs_training_summary.json", "w") as f:
                json.dump(summary, f, indent=2)
            
            print("Training summary saved.")
            return True
        else:
            print("Error: No results returned from training")
            return False
            
    except Exception as e:
        print(f"Error during mathematical proofs training: {e}")
        return False

if __name__ == "__main__":
    run_mathematical_proofs_training()