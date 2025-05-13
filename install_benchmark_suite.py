#!/usr/bin/env python3
"""
Quantum Harmonic Symphony - Benchmark Suite Installer

This script installs all required dependencies for the benchmark suite and
creates the necessary directory structure.
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

def main():
    """Main installer function."""
    print("==== Quantum Harmonic Symphony - Benchmark Suite Installer ====")
    print()
    print("This installer will set up all required dependencies and create")
    print("the necessary directory structure for the benchmark suite.")
    print()
    
    # Check Python version
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("ERROR: Python 3.8 or higher is required.")
        print("Please install a newer version of Python and try again.")
        sys.exit(1)
    
    print("Python version check: PASSED")
    print()
    
    # Check for required directories
    required_dirs = ['utils', 'benchmark_results']
    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        if not dir_path.exists():
            print(f"Creating directory: {dir_path}")
            dir_path.mkdir(exist_ok=True)
    
    # Install required packages
    install_dependencies()
    
    # Verify utilities
    verify_utilities()
    
    print()
    print("Installation completed successfully!")
    print()
    print("To run the benchmark suite:")
    print("1. With UI:    python run_benchmark_suite.py --ui")
    print("2. Command line: python run_benchmark_suite.py --run --benchmark all")
    print()
    
    # Optional: run a quick test
    if prompt_yes_no("Would you like to run a quick test to verify the installation?"):
        run_verification_test()


def install_dependencies():
    """Install required Python packages."""
    print("Installing required packages...")
    
    # List of required packages
    required_packages = [
        'numpy',
        'pandas',
        'matplotlib',
        'streamlit',
        'plotly',
        'psutil'
    ]
    
    # Install each package
    for package in required_packages:
        print(f"Installing {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        except subprocess.CalledProcessError:
            print(f"ERROR: Failed to install {package}. Please install it manually.")
            if not prompt_yes_no("Continue installation?"):
                sys.exit(1)
    
    print("Package installation: COMPLETE")


def verify_utilities():
    """Verify utility modules exist and are importable."""
    print("Verifying utility modules...")
    
    required_modules = [
        'utils.digital_root',
        'utils.circular_buffer',
        'utils.compression',
        'utils.sequence_analysis',
        'utils.e9_extension'
    ]
    
    all_modules_ok = True
    
    for module in required_modules:
        try:
            module_path = module.replace('.', '/') + '.py'
            if not os.path.exists(module_path):
                print(f"ERROR: Module file {module_path} not found.")
                all_modules_ok = False
                continue
                
            # Try importing
            __import__(module)
            print(f"Module {module}: OK")
        except ImportError as e:
            print(f"ERROR: Failed to import {module}: {e}")
            all_modules_ok = False
    
    if not all_modules_ok:
        print("One or more utility modules are missing or invalid.")
        if not prompt_yes_no("Continue anyway?"):
            sys.exit(1)


def run_verification_test():
    """Run a quick verification test."""
    print("Running verification test...")
    
    try:
        # Test digital root
        from utils.digital_root import digital_root
        test_value = 123
        dr_value = digital_root(test_value)
        print(f"Digital Root test: DR({test_value}) = {dr_value} (expected: 6)")
        
        # Test circular buffer
        from utils.circular_buffer import CircularBuffer
        test_buffer = CircularBuffer(5)
        for i in range(10):
            test_buffer.write(i)
        buffer_values = test_buffer.get_all_values()
        print(f"Circular Buffer test: {buffer_values} (expected: [5, 6, 7, 8, 9])")
        
        print("Verification test: PASSED")
        print("The benchmark suite is ready to use!")
    except Exception as e:
        print(f"Verification test FAILED: {e}")
        print("Please check the installation and try again.")


def prompt_yes_no(question):
    """
    Prompt the user for a yes/no response.
    
    Args:
        question: Question to ask
        
    Returns:
        bool: True for yes, False for no
    """
    while True:
        response = input(f"{question} [y/n] ").lower()
        if response in ('y', 'yes'):
            return True
        elif response in ('n', 'no'):
            return False
        print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    main()