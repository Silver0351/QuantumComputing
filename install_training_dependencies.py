"""
Install dependencies needed for the mathematical proofs training system

This script installs the required packages for our mathematical proofs training system 
to work properly. It handles the installation process and ensures all necessary
dependencies are in place.
"""

import subprocess
import sys
import os
import time

def install_package(package_name):
    """
    Install a Python package using pip
    
    Args:
        package_name: Name of the package to install
        
    Returns:
        True if installation was successful, False otherwise
    """
    print(f"Installing {package_name}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        print(f"Successfully installed {package_name}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing {package_name}: {e}")
        return False

def main():
    """Main function to install all dependencies"""
    print("Installing dependencies for mathematical proofs training system")
    
    # List of required packages
    packages = [
        "anthropic>=0.48.0",  # Anthropic API for Claude 3.5 Sonnet interactions
        "numpy",              # Required for matrix operations in training
        "pandas",             # Required for data handling in training results
        "requests"            # Required for API calls
    ]
    
    # Install each package
    successful_installs = 0
    for package in packages:
        if install_package(package):
            successful_installs += 1
        else:
            print(f"WARNING: Failed to install {package}")
    
    # Report overall results
    if successful_installs == len(packages):
        print("\nAll dependencies successfully installed!")
        print("You can now run the mathematical proofs training system")
    else:
        print(f"\nWarning: Only {successful_installs}/{len(packages)} packages were successfully installed")
        print("The training system may not function properly")
    
    # Install anthropic using packager_tool for better compatibility
    print("\nNOTE: For optimal results in the Replit environment, it's recommended to also")
    print("use the packager_tool to install Anthropic. Run the following command:")
    print("    packager_tool install python3 anthropic")

if __name__ == "__main__":
    main()