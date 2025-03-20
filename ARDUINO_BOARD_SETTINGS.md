# Arduino IDE Board Settings for LilyGo ESP32 S3

This guide provides the exact settings to use in the Arduino IDE Tools menu for both board options that work with the LilyGo T-Dongle-S3 device.

> **Important Note about USB Mode and Upload Mode**: When DFU on Boot is enabled, both USB Mode should be set to "USB-OTG (TinyUSB)" and Upload Mode should be set to "USB-OTG" as these are required for proper functionality with DFU. These settings have been corrected in the tables below.

## Option 1: ESP32S3 Dev Module (Recommended)

This is the generic ESP32-S3 board option that works well with the LilyGo T-Dongle-S3.

### Tools Settings

| Setting | Value |
|---------|-------|
| Board | "ESP32S3 Dev Module" |
| USB CDC On Boot | "Enabled" |
| CPU Frequency | "240MHz (WiFi)" |
| Core Debug Level | "None" |
| USB DFU On Boot | "Enabled" |
| USB Firmware MSC On Boot | "Disabled" |
| USB Mode | "USB-OTG (TinyUSB)" |
| Upload Mode | "USB-OTG" |
| Partition Scheme | "16MB Flash (3MB APP/9.9MB FATFS)" |
| Flash Mode | "QIO 80MHz" |
| Flash Size | "16MB (128Mb)" |
| PSRAM | "OPI PSRAM" |
| Arduino Runs On | "Core 1" |
| Events Run On | "Core 1" |
| Erase All Flash Before Sketch Upload | "Disabled" (Enable only if having upload issues) |
| Upload Speed | "921600" |

## Option 2: LilyGo T-Display-S3

This is the option specifically for LilyGo boards. While the T-Display-S3 is slightly different from the T-Dongle-S3, this board option also works with the T-Dongle-S3.

### Tools Settings

| Setting | Value |
|---------|-------|
| Board | "LilyGo T-Display-S3" |
| USB CDC On Boot | "Enabled" |
| CPU Frequency | "240MHz (WiFi)" |
| USB DFU On Boot | "Enabled" |
| USB Mode | "USB-OTG (TinyUSB)" |
| Flash Mode | "QIO 80MHz" |
| Flash Size | "16MB (128Mb)" |
| Partition Scheme | "16MB Flash (3MB APP/9.9MB FATFS)" |
| Core Debug Level | "None" |
| PSRAM | "OPI PSRAM" |
| Arduino Runs On | "Core 1" |
| Events Run On | "Core 1" |
| Upload Mode | "USB-OTG" |
| Upload Speed | "921600" |

## Upload Instructions (Both Options)

1. Connect your LilyGo T-Dongle-S3 to your computer via USB-C
2. Select the appropriate COM port in Tools > Port
3. If the upload fails with "Failed to connect" error:
   - Hold the BOOT button on the device
   - Click the Upload button in Arduino IDE
   - Release the BOOT button when you see "Connecting..." in the output window

## Serial Port Settings

If you need to check or configure the COM port settings in Device Manager (Windows) or similar tools, use these parameters:

| Parameter | Value |
|-----------|-------|
| Bits per second (Baud rate) | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Flow control | None |

These settings are standard for ESP32 devices and should be automatically configured when using the Arduino IDE. When opened in a serial terminal, these settings will allow proper communication with the device for debugging and sending commands.

## Troubleshooting Upload Issues

If you encounter upload problems:

1. Try setting "Erase All Flash Before Sketch Upload" to "Enabled"
2. Use a high-quality USB cable (some cables are power-only)
3. Try a different USB port (preferably USB 2.0 instead of 3.0)
4. For persistent issues, try this sequence:
   - Unplug the device
   - Hold the BOOT button
   - While holding BOOT, plug in the device
   - Continue holding BOOT for 2-3 seconds
   - Release BOOT
   - Start the upload immediately

## Troubleshooting PSRAM Errors

If you encounter "PSRAM read error" or "chip not found or not supported" errors:

1. First, try changing the PSRAM setting:
   - For ESP32S3 Dev Module: Try changing PSRAM from "OPI PSRAM" to "QSPI PSRAM" or "Disabled"
   - For LilyGo T-Display-S3: Try changing PSRAM to "Disabled" temporarily
   
2. If the error persists, try this combination of settings:
   - PSRAM: "Disabled"
   - Flash Mode: "QIO 80MHz" 
   - Flash Size: "16MB (128Mb)"
   - Partition Scheme: "Huge APP (3MB No OTA/1MB SPIFFS)"
   
3. Once the upload succeeds with these settings, you may be able to re-enable PSRAM in subsequent uploads.

4. Some ESP32-S3 boards have different PSRAM configurations or may not have PSRAM at all. The T-Dongle-S3 should use the QSPI PSRAM setting if available, instead of OPI PSRAM.

5. Another possible solution is to first upload the "FactoryReset.ino" sketch with PSRAM disabled, then try your main sketch with the correct PSRAM setting.

## Note on SD Card and Display Configuration

For both board options:

- The SD card CS pin should be set to 10
- The display configuration for the T-Dongle-S3 uses:
  - TFT_MISO = -1
  - TFT_MOSI = 3
  - TFT_SCLK = 5
  - TFT_CS = 4
  - TFT_DC = 2
  - TFT_RST = 1
  - TFT_BL = 38

These pin definitions are already included in the sketch files, so you don't need to modify them.

## Serial Monitor Usage

When using the Serial Monitor in Arduino IDE to communicate with the device:

1. Set the baud rate to 115200 (this matches the setting in the sketch)
2. Make sure "Both NL & CR" is selected for line ending
3. After uploading a sketch, wait a few seconds for the device to initialize before opening the Serial Monitor
4. The benchmark sketch supports several commands via Serial Monitor:
   - `help` - Display available commands
   - `run_benchmark` - Run the benchmark tests again
   - `create_large_file` - Generate a large test file on the SD card
   - `info` - Display device information