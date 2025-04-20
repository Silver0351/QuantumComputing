#!/bin/bash
# Start script for simplified deployment

echo "Starting Quantum Harmonic Symphony Platform..."
echo "Version: 7.2.0"
echo "Build Date: April 20, 2025"
echo "----------------------------------------"

# Install dependencies if they're not already installed
pip install -r requirements.txt

# Run the application
streamlit run main.py