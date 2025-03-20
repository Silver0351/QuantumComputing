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