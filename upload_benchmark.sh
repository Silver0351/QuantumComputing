#!/bin/bash
# Upload Script for Tonal Benchmark System
# This script helps upload the benchmark to a LilyGo ESP32 S3 device

# Configuration
BOARD="esp32:esp32:esp32s3"
PORT=""
SKETCH="tonal_benchmark.ino"

# Check if arduino-cli is installed
if ! command -v arduino-cli &> /dev/null; then
    echo "Error: arduino-cli is not installed."
    echo "Please install it from https://arduino.github.io/arduino-cli/installation/"
    exit 1
fi

# Function to find ESP32 port
find_port() {
    # List all serial ports
    PORTS=$(arduino-cli board list | grep "ESP32" | awk '{print $1}')
    
    if [ -z "$PORTS" ]; then
        echo "No ESP32 device found. Please connect your LilyGo device."
        exit 1
    fi
    
    # If multiple ports are found, let the user choose
    PORT_COUNT=$(echo "$PORTS" | wc -l)
    if [ $PORT_COUNT -gt 1 ]; then
        echo "Multiple ESP32 devices found. Please select one:"
        select PORT_CHOICE in $PORTS; do
            if [ -n "$PORT_CHOICE" ]; then
                PORT=$PORT_CHOICE
                break
            fi
        done
    else
        PORT=$PORTS
    fi
    
    echo "Using port: $PORT"
}

# Display header
echo "========================================"
echo "  Tonal Benchmark Upload Script"
echo "========================================"
echo ""

# Check if board package is installed
if ! arduino-cli core list | grep -q "esp32"; then
    echo "Installing ESP32 board package..."
    arduino-cli core update-index
    arduino-cli core install esp32:esp32
fi

# Find ESP32 port
find_port

# Compile the sketch
echo "Compiling sketch..."
arduino-cli compile --fqbn $BOARD $SKETCH
if [ $? -ne 0 ]; then
    echo "Error: Compilation failed."
    exit 1
fi

# Upload the sketch
echo "Uploading to LilyGo device..."
arduino-cli upload -p $PORT --fqbn $BOARD $SKETCH
if [ $? -ne 0 ]; then
    echo "Error: Upload failed."
    exit 1
fi

echo ""
echo "Upload successful!"
echo "The benchmark should now be running on your LilyGo device."
echo "Open Serial Monitor at 115200 baud to see detailed results."
echo ""
echo "To view serial output, run:"
echo "arduino-cli monitor -p $PORT"