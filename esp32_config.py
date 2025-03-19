# ESP32 S3 Configuration

# Audio settings
SAMPLE_RATE = 8000  # Hz
AUDIO_DURATION = 0.1  # seconds
BUFFER_SIZE = 1024  # bytes

# Pin configuration for ESP32 S3
I2S_SCK = 16   # Serial Clock
I2S_WS = 15    # Word Select
I2S_SD = 14    # Serial Data

# Display settings (for showing metrics)
DISPLAY_SCL = 22  # I2C SCL
DISPLAY_SDA = 21  # I2C SDA
DISPLAY_WIDTH = 128
DISPLAY_HEIGHT = 64

# Performance settings
MAX_FILE_SIZE = 4096  # Maximum file size to process at once
