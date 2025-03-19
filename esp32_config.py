"""
ESP32 S3 Configuration Settings
This file contains all the pin assignments and configuration settings
for the tonal compression tool.
"""

# Audio Settings
SAMPLE_RATE = 8000  # Hz - Lower rate for better ESP32 performance
AUDIO_DURATION = 0.1  # seconds per encoding segment
BUFFER_SIZE = 1024  # bytes for audio buffer

# I2S Pin Configuration
I2S_SCK = 16   # Serial Clock (BCLK)
I2S_WS = 15    # Word Select (LRCK)
I2S_SD = 14    # Serial Data (DIN)

# OLED Display Settings
DISPLAY_SCL = 22  # I2C Clock
DISPLAY_SDA = 21  # I2C Data
DISPLAY_WIDTH = 128  # pixels
DISPLAY_HEIGHT = 64  # pixels

# Performance Settings
MAX_FILE_SIZE = 4096  # Maximum file size to process at once (bytes)
# Larger files should be processed in chunks to avoid memory issues