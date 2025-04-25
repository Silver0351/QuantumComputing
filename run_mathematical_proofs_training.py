"""
Run the mathematical proofs training system

This script orchestrates the complete training process for the mathematical proofs:
1. Installs required dependencies
2. Extracts mathematical proofs from the system verification component
3. Trains the AI on these proofs using API calls
4. Validates the training results
5. Integrates the trained model with the main system

Usage: python run_mathematical_proofs_training.py
"""

import os
import sys
import subprocess
import time
from datetime import datetime

# ANSI colors for terminal output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header(text):
    """Print a formatted header"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}{'=' * 80}{Colors.END}")
    print(f"{Colors.BLUE}{Colors.BOLD}{text.center(80)}{Colors.END}")
    print(f"{Colors.BLUE}{Colors.BOLD}{'=' * 80}{Colors.END}\n")

def print_status(text, status):
    """Print a status message with color"""
    status_color = {
        "success": Colors.GREEN,
        "warning": Colors.YELLOW,
        "error": Colors.RED,
        "info": Colors.BLUE
    }
    color = status_color.get(status.lower(), "")
    print(f"{color}{text}{Colors.END}")

def run_script(script_path, description):
    """
    Run a Python script and report the result
    
    Args:
        script_path: Path to the script to run
        description: Description of what the script does
        
    Returns:
        True if script ran successfully, False otherwise
    """
    print_status(f"Running: {description}", "info")
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        if result.stderr:
            print_status(f"Warnings/Errors: {result.stderr}", "warning")
        
        print_status(f"✓ {description} completed successfully", "success")
        return True
    except subprocess.CalledProcessError as e:
        print_status(f"✗ Error running {description}:", "error")
        print(e.stderr)
        return False

def check_api_key():
    """
    Check if the ANTHROPIC_API_KEY environment variable is set
    
    Returns:
        True if the API key is set, False otherwise
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print_status("ERROR: ANTHROPIC_API_KEY environment variable is not set", "error")
        print("This key is required for the mathematical proofs training system.")
        print("Please set this environment variable and try again.")
        return False
    
    print_status("ANTHROPIC_API_KEY environment variable is set", "success")
    return True

def install_dependencies():
    """
    Install required dependencies for the training system
    
    Returns:
        True if dependencies were installed successfully, False otherwise
    """
    return run_script(
        "install_training_dependencies.py",
        "Installing dependencies for mathematical proofs training"
    )

def run_mathematical_proofs_training():
    """
    Run the mathematical proofs training process
    
    Returns:
        True if training completed successfully, False otherwise
    """
    return run_script(
        "system_verification_training_coordinator.py",
        "Mathematical proofs training process"
    )

def main():
    """Main function to run the complete training process"""
    # Print welcome header
    print_header("Mathematical Proofs Training System")
    print("This script will train the AI on all mathematical proofs in the system verification component.")
    print("The process may take some time to complete, depending on the number of proofs.")
    print()
    
    # Check if API key is set
    if not check_api_key():
        return
    
    # Install dependencies
    if not install_dependencies():
        print_status("ERROR: Failed to install dependencies", "error")
        print("Please install the required dependencies manually and try again.")
        return
    
    # Run the training process
    if not run_mathematical_proofs_training():
        print_status("ERROR: Mathematical proofs training failed", "error")
        print("Please check the logs for details and try again.")
        return
    
    # Print completion message
    print_header("Training Complete")
    print("The AI has been successfully trained on all mathematical proofs in the system verification component.")
    print("It can now use API calls to validate its responses to mathematical questions.")
    print()
    print("To ask the AI about mathematical concepts, use the AI Expert Assistant tab in the application.")
    print("The AI will automatically validate its mathematical responses using the Anthropic API.")
    
    # Create a record of the training completion
    with open("mathematical_proofs_training_complete.txt", "w") as f:
        f.write(f"Mathematical Proofs Training Completed: {datetime.now().isoformat()}\n")
        f.write("The AI has been successfully trained on all mathematical proofs in the system verification component.\n")
        f.write("It can now use API calls to validate its responses to mathematical questions.\n")

if __name__ == "__main__":
    main()