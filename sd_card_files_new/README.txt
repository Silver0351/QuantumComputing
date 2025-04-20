LILYGO AI AGENT COMPLETE - SD CARD FILES
===========================================

These files are required for the LILYGO ESP32 S3 T-Dongle AI Agent implementation.
Copy all the contents of this folder to the root of your microSD card.

Directory Structure:
-------------------
/                - Root directory containing config.json and README.txt
/data/           - Contains tonal_frequencies.json, vortex_patterns.json, and binary_morse_hash.json
/logs/           - System logs (will be created automatically by the ESP32)

Installation Instructions:
------------------------
1. Format your microSD card as FAT32
2. Copy all files and folders from this package to the root of your SD card
3. Insert the microSD card into your LILYGO ESP32 S3 T-Dongle
4. Upload the LILYGO_AI_Agent_Complete.ino sketch to your device
5. The system will automatically initialize and display the animated status screen

Metrics Displayed:
----------------
The T-Dongle display will show real-time system metrics:
- Current system state (Booting, Initializing, Deploying, Monitoring, Error Recovery)
- P: Tesla Pathway Efficiency (0-100%) - Indicates efficiency of mathematical pathways
- I: Buffer Integrity (0-100%) - Indicates health of the temporal buffer system
- Animated segments with Tesla nodes (3,6,9) highlighted brighter

Serial Commands:
--------------
You can communicate with the AI Agent through the serial port (115200 baud):
- "status" - Displays current system status and metrics
- "reset" - Performs a soft reset of the system

Advanced Usage:
-------------
See LILYGO_AI_Agent_Complete.ino source code for implementation details and
customization options for advanced users.

v2.0.0 - 2025-04-20