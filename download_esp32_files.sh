#!/bin/bash

# Create a directory for the ESP32 files
mkdir -p esp32_tonal_compressor

# Copy the required files
cp TonalCompression.ino esp32_tonal_compressor/
cp ARDUINO_INSTALL.md esp32_tonal_compressor/


echo "Files have been copied to esp32_tonal_compressor directory."
echo "Please find your Arduino files in the 'esp32_tonal_compressor' folder."
echo "Open TonalCompression.ino in Arduino IDE to begin."