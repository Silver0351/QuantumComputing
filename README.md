# LilyGo ESP32 S3 Tonal Compression System

## Overview
This system implements a module-based tonal compression system for the LilyGo ESP32 S3, featuring:
- Module loading from SD card
- Real-time LCD status display
- Tonal compression with custom key mapping
- Visual progress indicators

## Components

### 1. Initializer Program (TonalCompression.ino)
- Handles module loading and management
- Provides visual feedback via LCD
- Implements tonal decompression
- Manages SD card operations

### 2. Module Generator (module_generator.py)
- Creates compressed module files
- Implements tonal compression algorithm
- Maintains consistent key mapping
- Provides command-line interface

## Getting Started

### Hardware Requirements
- LilyGo ESP32 S3 board
- SD card module (Class 10 recommended)
- USB cable for programming

### Software Setup
1. Install Arduino IDE
2. Install required libraries:
   - TFT_eSPI
   - SD
3. Configure TFT_eSPI for LilyGo display
4. Install Python 3.11 or newer

### Creating Modules
```bash
python module_generator.py module_name input_file --output-dir modules
```

### Loading Modules
1. Copy .tmod files to SD card
2. Insert SD card into ESP32
3. Power up the system
4. Watch initialization progress on LCD

## Module System
- Modules use .tmod extension
- Compressed using tonal parameters
- Auto-loaded during initialization
- Listed on LCD after loading

## LCD Interface
- Splash screen on startup
- Progress bars for operations
- Status messages in color
- Module list display

## Error Handling
- Visual error indicators
- Status messages in red
- Automatic recovery attempts
- Clear error reporting

## Contributing
Feel free to create new modules or enhance the system.
Please maintain consistent key mapping when creating modules.

## License
MIT License
