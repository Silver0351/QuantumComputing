#!/bin/bash

# Create a directory for the ESP32 files
mkdir -p esp32_tonal_compressor

# Copy the required files
cp TonalCompression.ino esp32_tonal_compressor/
cp ARDUINO_INSTALL.md esp32_tonal_compressor/

# Create README with quick start info
cat > esp32_tonal_compressor/README.md << 'EOF'
# LilyGo ESP32 S3 Tonal Compression System

## Quick Start
1. Open TonalCompression.ino in Arduino IDE
2. Follow ARDUINO_INSTALL.md for setup instructions
3. Upload to your LilyGo ESP32 S3
4. Watch compression progress on the LCD display!

## Features
- Abstract tonal compression
- Real-time LCD status display
- Progress bar visualization
- SD card data management
- Efficient error handling

## Files Included
- TonalCompression.ino: Main program
- ARDUINO_INSTALL.md: Setup guide
- README.md: This file
EOF

echo "Files have been copied to esp32_tonal_compressor directory."
echo "Please find your Arduino files in the 'esp32_tonal_compressor' folder."
echo "Open TonalCompression.ino in Arduino IDE to begin."