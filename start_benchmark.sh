#!/bin/bash

echo "Quantum Framework Benchmark Suite v2.0"
echo "======================================"
echo ""
echo "Starting benchmark suite..."
echo "Please do not close this terminal during the benchmark process."
echo ""

# Make the script executable
chmod +x run_benchmark_suite.py

# Run the benchmark suite
python3 run_benchmark_suite.py

echo ""
echo "If the benchmark suite did not start, please ensure Python is installed"
echo "and all required dependencies are available."
echo ""
read -p "Press Enter to continue..." input