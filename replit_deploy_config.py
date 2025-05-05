#!/usr/bin/env python3
"""
Replit Deployment Configuration Script

This script configures deployment settings for the quantum computational research platform
on Replit. It generates necessary deployment files based on the platform's requirements.
"""

import os
import json
import sys
from pathlib import Path

def check_environment():
    """Check if environment is properly set up for deployment."""
    print("Checking environment for deployment...")
    
    # Create necessary directories
    directories = [
        "tmp", "results", "simulation_results", "capacitor_metrics", 
        "butterfly_effect_results", "fractal_dimension_results", 
        ".streamlit"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    # Verify build script is executable
    build_script = Path("./build.sh")
    if build_script.exists():
        os.chmod(build_script, 0o755)
        print("✓ Made build script executable")
    else:
        print("✗ build.sh not found, creating it...")
        with open("build.sh", "w") as f:
            f.write("""#!/bin/bash
# This script prepares the quantum computational research platform for deployment

# Echo build information
echo "Building Quantum Computational Research Platform for deployment..."

# Create necessary directories if they don't exist
echo "Creating required directories..."
mkdir -p ./tmp
mkdir -p ./results
mkdir -p ./simulation_results
mkdir -p ./capacitor_metrics
mkdir -p ./butterfly_effect_results
mkdir -p ./fractal_dimension_results
mkdir -p ./test_results
mkdir -p ./training_data

# Ensure data directory structure is complete
echo "Setting up data directories..."
touch ./tmp/.keep
touch ./results/.keep
touch ./simulation_results/.keep

# Verify streamlit config is set up correctly
echo "Configuring Streamlit settings..."
mkdir -p ./.streamlit
cat > ./.streamlit/config.toml << EOL
[server]
headless = true
address = "0.0.0.0"
port = 5000
enableCORS = false
enableXsrfProtection = false
EOL

# Set up environment variables needed for deployment
echo "Setting deployment environment variables..."
export DEPLOYMENT_MODE="production"
export TRAINING_COMPLETED="true"
echo "DEPLOYMENT_MODE=production" > .env
echo "TRAINING_COMPLETED=true" >> .env

echo "Build completed successfully!"
""")
        os.chmod("build.sh", 0o755)
        print("✓ Created and made build script executable")
    
    # Create Streamlit config if it doesn't exist
    streamlit_config = Path(".streamlit/config.toml")
    if not streamlit_config.exists():
        with open(streamlit_config, "w") as f:
            f.write("""[server]
headless = true
address = "0.0.0.0"
port = 5000
enableCORS = false
enableXsrfProtection = false
""")
        print("✓ Created Streamlit config")
    else:
        print("✓ Streamlit config exists")
    
    # Create environment file if it doesn't exist
    env_file = Path(".env")
    if not env_file.exists():
        with open(env_file, "w") as f:
            f.write("""DEPLOYMENT_MODE=production
TRAINING_COMPLETED=true
""")
        print("✓ Created .env file")
    else:
        print("✓ .env file exists")
    
    print("Environment check complete!")

def create_deployment_files():
    """Create necessary deployment configuration files."""
    print("Creating deployment configuration files...")
    
    # Create .replit.deploy if it doesn't exist
    replit_deploy = Path(".replit.deploy")
    if not replit_deploy.exists():
        with open(replit_deploy, "w") as f:
            f.write("""# Deployment configuration for Replit
# This file controls deployment settings for the Replit platform

# Build command to prepare the application for deployment
build = ["bash", "-c", "./build.sh"]

# Run command to start the application after deployment
run = ["bash", "-c", "streamlit run main.py --server.port=5000 --server.address=0.0.0.0 --server.headless true --server.enableCORS=false --server.enableXsrfProtection=false"]

# Deployment environment variables
[env]
DEPLOYMENT_MODE = "production"
TRAINING_COMPLETED = "true"
PORT = "5000"

# Health check settings
[healthChecks]
path = "/"
port = 5000
""")
        print("✓ Created .replit.deploy")
    else:
        print("✓ .replit.deploy exists")
    
    # Create Procfile if it doesn't exist
    procfile = Path("Procfile")
    if not procfile.exists():
        with open(procfile, "w") as f:
            f.write("""web: bash -c 'source ./build.sh && streamlit run main.py --server.port=${PORT:-5000} --server.address=0.0.0.0 --server.headless true --server.enableCORS=false --server.enableXsrfProtection=false'""")
        print("✓ Created Procfile")
    else:
        print("✓ Procfile exists")
    
    # Create runtime.txt if it doesn't exist
    runtime = Path("runtime.txt")
    if not runtime.exists():
        with open(runtime, "w") as f:
            f.write("python-3.11")
        print("✓ Created runtime.txt")
    else:
        print("✓ runtime.txt exists")
    
    # Create deployment_config.json if it doesn't exist
    deploy_config = Path("deployment_config.json")
    if not deploy_config.exists():
        config = {
            "env": {
                "DEPLOYMENT_MODE": "production", 
                "TRAINING_COMPLETED": "true",
                "PORT": "5000"
            },
            "build": {
                "command": "./build.sh",
                "output": "build_output"
            },
            "run": {
                "command": "streamlit run main.py --server.port=5000 --server.address=0.0.0.0 --server.headless true --server.enableCORS=false --server.enableXsrfProtection=false"
            }
        }
        with open(deploy_config, "w") as f:
            json.dump(config, f, indent=2)
        print("✓ Created deployment_config.json")
    else:
        print("✓ deployment_config.json exists")
    
    print("Deployment configuration files created successfully!")

def main():
    """Main function to execute deployment configuration setup."""
    print("Starting deployment configuration for Quantum Computational Research Platform...")
    
    check_environment()
    create_deployment_files()
    
    print("\nDeployment configuration complete! Your application is ready to be deployed.")
    print("Use the Replit deployment interface to deploy your application.")

if __name__ == "__main__":
    main()