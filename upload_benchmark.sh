#!/bin/bash

# Script to prepare and upload the tonal benchmark to a LilyGo ESP32 S3 device
# This script assumes you have arduino-cli installed and configured

echo "Tonal Compression & Transmission Benchmark Uploader"
echo "===================================================="
echo ""

# Check if arduino-cli is installed
if ! command -v arduino-cli &> /dev/null; then
    echo "Error: arduino-cli is not installed or not in your PATH"
    echo "Please install it from https://arduino.github.io/arduino-cli/latest/installation/"
    exit 1
fi

# Check if the sketch file exists
if [ ! -f "tonal_benchmark.ino" ]; then
    echo "Error: tonal_benchmark.ino not found in the current directory"
    exit 1
fi

# Create a temporary directory for the sketch
SKETCH_DIR="tonal_benchmark"
mkdir -p "$SKETCH_DIR"

# Copy the sketch file
cp tonal_benchmark.ino "$SKETCH_DIR/"
echo "Sketch file prepared in $SKETCH_DIR directory"

# Install ESP32 board package if needed
echo "Checking for ESP32 board package..."
if ! arduino-cli core list | grep -q "esp32"; then
    echo "Installing ESP32 board package..."
    arduino-cli core update-index --additional-urls https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    arduino-cli core install esp32:esp32 --additional-urls https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
fi

# Install required libraries
echo "Checking for required libraries..."
if ! arduino-cli lib list | grep -q "TFT_eSPI"; then
    echo "Installing TFT_eSPI library..."
    arduino-cli lib install "TFT_eSPI"
fi

# List available ports
echo ""
echo "Available serial ports:"
arduino-cli board list

# Ask for the port to use
echo ""
read -p "Enter the port to use (e.g., /dev/ttyUSB0 or COM3): " PORT

# Compile and upload
echo ""
echo "Compiling and uploading to LilyGo ESP32 S3..."
arduino-cli compile --fqbn esp32:esp32:esp32s3 "$SKETCH_DIR" && \
arduino-cli upload -p "$PORT" --fqbn esp32:esp32:esp32s3 "$SKETCH_DIR"

if [ $? -eq 0 ]; then
    echo ""
    echo "Upload successful! The benchmark will start automatically."
    echo "You can view the serial output at 115200 baud for detailed results."
else
    echo ""
    echo "Upload failed. Please check your connections and try again."
    echo "Make sure your LilyGo ESP32 S3 is in bootloader mode (press and hold BOOT button while connecting)."
fi

# Cleanup
echo ""
read -p "Clean up temporary files? (y/n): " CLEANUP
if [ "$CLEANUP" = "y" ] || [ "$CLEANUP" = "Y" ]; then
    rm -rf "$SKETCH_DIR"
    echo "Temporary files removed."
fi

echo ""
echo "Done!"