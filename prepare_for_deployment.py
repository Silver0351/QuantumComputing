#!/usr/bin/env python3
"""
Prepare the project for deployment by creating a minimal version
that includes only the essential components.
"""

import os
import shutil
import sys

def create_directory_structure():
    """Create the deployment directory structure."""
    print("Creating deployment directory structure...")
    os.makedirs('deployment/components', exist_ok=True)
    os.makedirs('deployment/.streamlit', exist_ok=True)

def copy_essential_files():
    """Copy the essential files to the deployment directory."""
    print("Copying essential files...")
    
    # Copy main.py
    shutil.copy('main.py.new', 'deployment/main.py')
    
    # Copy simplified components
    shutil.copy('components/quantum_logarithmic_harmonic_logging_simple.py', 
                'deployment/components/quantum_logarithmic_harmonic_logging_simple.py')
    
    # Create __init__.py in components directory
    with open('deployment/components/__init__.py', 'w') as f:
        f.write('# Initialize components package\n')
    
    # Copy Streamlit configuration
    shutil.copy('.streamlit/config.toml', 'deployment/.streamlit/config.toml')
    
    # Copy requirements.txt
    shutil.copy('requirements.txt.minimal', 'deployment/requirements.txt')

def create_deployment_readme():
    """Create a README.md file for the deployment directory."""
    print("Creating deployment README...")
    
    readme_content = """# Quantum Harmonic Symphony Platform - Deployment Version

This is a minimal deployment version of the Quantum Harmonic Symphony Platform,
featuring only the Quantum Logarithmic Harmonic Logging component.

## Features

- Quantum Logarithmic Harmonic Logging with Morse Binary Coding
- Library of Babel Structural Indexing
- Musical Theory Integration
- Vortex Mathematics (3-6-9)
- Recursive Fractal Mapping
- Gravitational Logarithmic Gradients
- Cymatic Tensor Structures

## Deployment Instructions

1. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   streamlit run main.py
   ```

## Build Information

- Version: 7.2.0
- Build Date: April 20, 2025
"""
    
    with open('deployment/README.md', 'w') as f:
        f.write(readme_content)

def create_gitignore():
    """Create a .gitignore file for the deployment directory."""
    print("Creating .gitignore...")
    
    gitignore_content = """# Python virtual environments
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environment
venv/
ENV/
env/

# Distribution / packaging
.Python
env/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
*.egg-info/
.installed.cfg
*.egg

# Large data and cache files
*.bin
*.model
*.gz
*.tar
*.zip
*.pkl
*.h5
*.npy
*.npz
*.pth
*.pt
*.onnx

# OS specific files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
"""
    
    with open('deployment/.gitignore', 'w') as f:
        f.write(gitignore_content)

def main():
    """Main function."""
    print("Preparing project for deployment...")
    
    # Create directory structure
    create_directory_structure()
    
    # Copy essential files
    copy_essential_files()
    
    # Create deployment README
    create_deployment_readme()
    
    # Create .gitignore
    create_gitignore()
    
    print("\nDeployment preparation complete!")
    print("The deployment version is available in the 'deployment' directory.")
    print("Instructions for deployment are in 'deployment/README.md'.")

if __name__ == "__main__":
    main()