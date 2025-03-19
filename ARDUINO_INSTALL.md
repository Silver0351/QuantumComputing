# ESP32 S3 Tonal Compression Tool - Installation Guide

## Prerequisites
1. Arduino IDE installed on your computer
2. ESP32 board support installed in Arduino IDE
3. Required Libraries:
   - TFT_eSPI Library (for LCD display)
   - ESP32 Arduino Core
   - SD card library

## Installation Steps

### 1. Install ESP32 Board Support
1. Open Arduino IDE
2. Go to File > Preferences
3. Add this URL to Additional Board Manager URLs:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
4. Go to Tools > Board > Boards Manager
5. Search for "esp32"
6. Install "ESP32 by Espressif Systems"

### 2. Install Required Libraries
1. Go to Tools > Manage Libraries
2. Search and install:
   - "TFT_eSPI"
   - "SD" (usually pre-installed)

### 3. Configure TFT_eSPI Library
1. Locate the TFT_eSPI library folder in your Arduino libraries directory
2. Open User_Setup_Select.h
3. Comment out default setup file
4. Uncomment Setup25_TTGO_T_Display.h
5. Save the file

### 4. Configure Board Settings
1. Select Tools > Board > ESP32 Arduino > LILYGO T-Display-S3
2. Set:
   - Upload Speed: 921600
   - Flash Frequency: 80MHz
   - Flash Mode: QIO
   - Partition Scheme: Default 4MB with spiffs

### 5. Hardware Connections
Connect your ESP32 S3 as follows:

SD Card Module:
- CS  -> GPIO 5
- SCK -> GPIO 18
- MISO -> GPIO 19
- MOSI -> GPIO 23
- VCC -> 3.3V
- GND -> GND

Note: The LCD display is already integrated into the LilyGo T-Display-S3 board.

### 6. Upload the Code
1. Open TonalCompression.ino in Arduino IDE
2. Click Verify to compile
3. Connect ESP32 S3 via USB
4. Select the correct COM port under Tools > Port
5. Click Upload

## Troubleshooting

1. If upload fails:
   - Hold BOOT button while uploading
   - Make sure USB cable supports data transfer
   - Try a different USB port

2. If display doesn't work:
   - Verify TFT_eSPI library configuration
   - Check if board is properly powered
   - Try resetting the board

3. If SD card issues:
   - Verify card is formatted as FAT32
   - Check connections
   - Try a different card

4. If system performance is slow:
   - Use a Class 10 or faster SD card
   - Verify power supply is stable
   - Check CPU frequency settings

For additional help, check the Arduino ESP32 documentation or create an issue in the project repository.