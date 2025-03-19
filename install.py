"""
ESP32 S3 Tonal Compression Tool Installer
This script provides instructions for installing the tonal compression tool
on your LilyGo ESP32 S3 device.
"""

def install_message():
    print("""
    === ESP32 S3 Tonal Compression Tool Installation Guide ===

    Prerequisites:
    1. LilyGo ESP32 S3 board
    2. Thonny IDE (download from https://thonny.org)
    3. USB cable

    Installation Steps:
    1. Connect your ESP32 S3 to your computer via USB

    2. Open Thonny IDE and configure it:
       - Go to Tools > Options > Interpreter
       - Select "MicroPython (ESP32)" as interpreter
       - Click "Install or update MicroPython"
       - Choose "ESP32" and click "Install"

    3. After MicroPython is installed, copy these files to your ESP32:
       Required files:
       - tonal_compression.py
       - esp32_config.py

    4. Install Required Libraries:
       In Thonny's Tools > Manage packages, install:
       - ssd1306 (for OLED display)

    5. Test the Installation:
       - Open tonal_compression.py in Thonny
       - Click the "Run" button
       - You should see output on the OLED display

    Pin Connections:
    OLED Display:
    - SCL -> GPIO 22
    - SDA -> GPIO 21
    - VCC -> 3.3V
    - GND -> GND

    I2S Audio:
    - BCLK -> GPIO 16
    - LRCK -> GPIO 15
    - DIN  -> GPIO 14

    Troubleshooting:
    1. If the display doesn't work:
       - Check the I2C pins in esp32_config.py match your connections
       - Verify OLED is properly powered

    2. If audio doesn't work:
       - Verify I2S pin connections
       - Check audio output device is connected correctly

    For additional help or issues, please refer to the documentation
    or contact support.
    """)

if __name__ == "__main__":
    install_message()