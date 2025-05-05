#!/bin/bash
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