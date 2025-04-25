"""
Automated startup script for all specialized training modules.

This script will:
1. Apply the fixes to the training runner
2. Run all the auto-training scripts for each specialized training module
3. Disable training once all modules are complete

Usage: python auto_start_training.py
"""

import os
import sys
import time
import subprocess

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import our training fixes
from fix_training_integration import initialize_fixes

def run_training_module(module_name, file_path):
    """
    Run a specific training module script.
    
    Args:
        module_name: Name of the module for display
        file_path: Path to the Python script to run
    """
    print(f"\n===== Starting {module_name} training =====")
    
    try:
        # Execute the training script as a subprocess
        result = subprocess.run(
            [sys.executable, file_path],
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        if result.stderr:
            print(f"Warnings/Errors: {result.stderr}")
        print(f"✓ {module_name} training completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error in {module_name} training:")
        print(e.stderr)
        return False

def main():
    """Main function to run all training modules in sequence."""
    print("Starting automated training for all specialized modules")
    
    # First, apply fixes to the training runner
    try:
        initialize_fixes()
        print("Successfully applied training runner fixes")
    except Exception as e:
        print(f"Error applying training runner fixes: {e}")
        print("Will continue with training despite fix errors")
    
    # Keep track of successful modules
    success_count = 0
    total_modules = 6  # Updated to include Mathematical Proofs
    
    # Run Mathematical Proofs training first (covers all 32 proofs)
    if run_training_module(
        "32 Mathematical Proofs",
        "auto_train_mathematical_proofs.py"
    ):
        success_count += 1
    
    # Run Fractal Calculus training
    if run_training_module(
        "Convergent Multidimensional Fractal Calculus",
        "auto_train_fractal_calculus.py"
    ):
        success_count += 1
    
    # Run Binary Standing Wave training
    if run_training_module(
        "Binary Standing Wave Optimization",
        "auto_train_binary_wave.py"
    ):
        success_count += 1
    
    # Run System Sequential Design training
    if run_training_module(
        "System Sequential Design",
        "auto_train_sequential_design.py"
    ):
        success_count += 1
    
    # Run Fractal Cymatic Blending training
    if run_training_module(
        "Fractal Cymatic Blending",
        "auto_train_fractal_cymatic_blending.py"
    ):
        success_count += 1
    
    # Run Volumetric Fractal Flux training
    if run_training_module(
        "E=mc³ Volumetric Fractal Flux",
        "auto_train_volumetric_fractal_flux.py"
    ):
        success_count += 1
    
    # Final status report
    print("\n===== Training Complete =====")
    print(f"Successfully trained {success_count}/{total_modules} modules")
    
    if success_count == total_modules:
        print("All specialized training modules completed successfully!")
    else:
        print(f"Warning: {total_modules - success_count} modules had errors during training")
    
    print("\nThe training fixes remain in place to ensure robust error handling")
    print("For ongoing training, you can manually run any of the auto-training scripts")

if __name__ == "__main__":
    main()