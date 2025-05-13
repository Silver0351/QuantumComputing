#!/usr/bin/env python3
"""
Quantum Framework Benchmark Suite - Runner

This script launches the Quantum Framework Benchmark Suite in GUI mode.
"""

import os
import sys
import subprocess
import platform
import webbrowser

# Banner
BANNER = """
╔════════════════════════════════════════════════════════╗
║ Quantum Framework Benchmark Suite v2.0                 ║
║ ---------------------------------------------------- ║
║ 9-dimensional tensor operations with Tesla optimization ║
║ Real-time resource monitoring and visualization        ║
║ Cross-platform compatibility                           ║
╚════════════════════════════════════════════════════════╝
"""

def print_banner():
    """Print the banner."""
    print(BANNER)

def check_dependencies():
    """Check if all required dependencies are installed."""
    required_packages = [
        'numpy',
        'matplotlib',
        'psutil'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    return missing_packages

def install_dependencies(packages):
    """Install missing dependencies."""
    print("Installing missing dependencies...")
    
    for package in packages:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    
    print("All dependencies installed successfully.")

def launch_benchmark_suite():
    """Launch the benchmark suite."""
    print("Launching Quantum Framework Benchmark Suite...")
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the benchmark suite
    benchmark_script = os.path.join(script_dir, "standalone_benchmark_suite.py")
    
    # Launch the benchmark suite
    subprocess.Popen([sys.executable, benchmark_script])

def main():
    """Main function."""
    print_banner()
    
    # Check dependencies
    missing_packages = check_dependencies()
    
    if missing_packages:
        print(f"Missing dependencies: {', '.join(missing_packages)}")
        install_prompt = input("Would you like to install them now? (y/n): ")
        
        if install_prompt.lower() == 'y':
            install_dependencies(missing_packages)
        else:
            print("Cannot continue without installing dependencies.")
            return
    
    # Launch the benchmark suite
    launch_benchmark_suite()
    
    print("\nBenchmark suite launched!")
    print("Please do not close this terminal window while the benchmark is running.")

if __name__ == "__main__":
    main()