#!/bin/bash

# Create a directory for the ESP32 files
mkdir -p esp32_tonal_compressor

# Copy the required files
cp tonal_compression.py esp32_tonal_compressor/
cp esp32_config.py esp32_tonal_compressor/
cp install.py esp32_tonal_compressor/

echo "Files have been copied to esp32_tonal_compressor directory."
echo "Please use Thonny IDE to transfer these files to your ESP32 S3."
echo "Follow the instructions in install.py for complete setup steps."
