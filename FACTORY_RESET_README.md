# LilyGo ESP32 S3 Factory Reset Tool

This tool safely restores your LilyGo ESP32 S3 device to factory defaults.

## ⚠️ WARNING
This tool will:
- Erase all stored settings
- Clear all WiFi configurations
- Reset all system preferences
- Clear all stored data
- Reboot the device

**Make sure to back up any important data before proceeding!**

## Installation Instructions

1. Install Arduino IDE if you haven't already
2. Set up ESP32 board support in Arduino IDE:
   - Go to File > Preferences
   - Add `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json` to Additional Board Manager URLs
   - Go to Tools > Board > Boards Manager
   - Search for "esp32" and install "ESP32 by Espressif Systems"

3. Install Required Libraries:
   - Go to Tools > Manage Libraries
   - Search and install:
     - "TFT_eSPI" library

4. Configure Board Settings:
   - Select Tools > Board > ESP32 Arduino > LILYGO T-Display-S3
   - Set Upload Speed to 921600
   - Set Flash Frequency to 80MHz
   - Set Flash Mode to QIO
   - Set Partition Scheme to "Default 4MB with spiffs"

## Usage Instructions

1. Connect your LilyGo ESP32 S3 to your computer via USB
2. Open `FactoryReset.ino` in Arduino IDE
3. Click Upload to flash the reset tool
4. Watch the display for progress information
5. The device will automatically reboot when complete

## Understanding the Display

The display will show:
- Current operation being performed
- Progress bar indicating completion percentage
- Any error messages if problems occur

## Error Recovery

If you see an error message:
1. Note the error displayed
2. Press the reset button on the device
3. Try the process again
4. If errors persist, try a different USB port

## LED Indicators

- Solid LED: Reset in progress
- LED Off: Reset complete
- Blinking LED: Error occurred

## Support

If you encounter any issues, please:
1. Check all connections
2. Verify Arduino IDE settings
3. Try a different USB cable
4. Create an issue in the project repository

## After Reset

After the reset completes and the device reboots:
1. The device will be in its factory state
2. All settings will be cleared
3. You'll need to reconfigure any custom settings
4. WiFi credentials will need to be re-entered
