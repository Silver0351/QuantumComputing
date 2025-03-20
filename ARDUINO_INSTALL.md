# LilyGo ESP32 S3 Arduino Setup Guide

This guide provides step-by-step instructions for setting up Arduino IDE to work with the LilyGo T-Dongle-S3 board and installing all necessary drivers and libraries.

## Prerequisites

- Arduino IDE 1.8.13 or later (2.x.x is also supported)
- USB-C cable with data capability (not just power)
- MicroSD card (FAT32 formatted) for benchmark files
- Internet connection for downloading libraries

## 1. Arduino IDE Installation

If you don't have Arduino IDE installed:

1. Download Arduino IDE from [arduino.cc/en/software](https://www.arduino.cc/en/software)
2. Install the application following the instructions for your operating system

## 2. ESP32 Board Support Installation

1. Open Arduino IDE
2. Go to **File > Preferences**
3. In the "Additional Boards Manager URLs" field, add:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
   (If there are already URLs, separate them with commas)
4. Click "OK"
5. Go to **Tools > Board > Boards Manager**
6. Search for "esp32"
7. Install "ESP32 by Espressif Systems" (version 2.0.5 or newer)
8. Close the Boards Manager window

## 3. Board Configuration

Configure the Arduino IDE settings for LilyGo T-Dongle-S3:

1. Go to **Tools > Board > ESP32 Arduino**
2. Select **ESP32S3 Dev Module**
3. Set the following options:
   - USB CDC On Boot: **Enabled**
   - CPU Frequency: **240MHz (WiFi)**
   - Core Debug Level: **None**
   - USB DFU On Boot: **Disabled**
   - USB Firmware MSC On Boot: **Disabled**
   - USB Mode: **Hardware CDC and JTAG**
   - Upload Mode: **UART0 / Hardware CDC**
   - Partition Scheme: **16MB Flash (3MB APP/9.9MB FATFS)**
   - Flash Mode: **QIO 80MHz**
   - Flash Size: **16MB (128Mb)**
   - PSRAM: **QSPI PSRAM**
   - Arduino Runs On: **Core 1**
   - Events Run On: **Core 1**
   - Erase All Flash Before Sketch Upload: **Disabled**

## 4. Required Libraries Installation

Install the following libraries through the Arduino Library Manager:

1. Go to **Sketch > Include Library > Manage Libraries**
2. Install the following libraries:
   - **TFT_eSPI** by Bodmer
   - **SPI** (usually included with Arduino IDE)
   - **SD** (usually included with Arduino IDE)

## 5. TFT_eSPI Configuration for LilyGo T-Dongle-S3

The TFT_eSPI library requires specific configuration for the T-Dongle-S3 display:

1. Locate the TFT_eSPI library folder:
   - Windows: `Documents\Arduino\libraries\TFT_eSPI`
   - macOS: `~/Documents/Arduino/libraries/TFT_eSPI`
   - Linux: `~/Arduino/libraries/TFT_eSPI`

2. Open the `User_Setup_Select.h` file

3. Comment out the default setup line:
   ```cpp
   //#include <User_Setup.h>
   ```

4. Uncomment or add the line:
   ```cpp
   #include <User_Setups/Setup71_ESP32_S3_Dongle.h>
   ```

5. If `Setup71_ESP32_S3_Dongle.h` doesn't exist in the User_Setups folder, create it with the following content:

```cpp
// Configuration for LilyGo T-Dongle-S3
#define ST7735_DRIVER

#define TFT_WIDTH  80
#define TFT_HEIGHT 160

#define CGRAM_OFFSET

// ESP32-S3 pins used for the display
#define TFT_MISO -1
#define TFT_MOSI 3
#define TFT_SCLK 5
#define TFT_CS   4
#define TFT_DC   2
#define TFT_RST  1
#define TFT_BL   38  // Backlight control

// Default rotation
#define TFT_ROTATION 0

#define LOAD_GLCD
#define LOAD_FONT2
#define LOAD_FONT4
#define LOAD_FONT6
#define LOAD_FONT7
#define LOAD_FONT8
#define LOAD_GFXFF

#define SMOOTH_FONT

// Use hardware SPI
#define SPI_FREQUENCY  27000000
#define SPI_READ_FREQUENCY  20000000
#define SPI_TOUCH_FREQUENCY  2500000
```

## 6. Preparing the SD Card

1. Format a microSD card to FAT32
2. Copy the provided benchmark files to the root directory:
   - `benchmark_data.bin` (1KB test file)
   - `large_test.bin` (32KB test file)
3. Insert the SD card into the T-Dongle-S3

## 7. Connecting the Device

1. Connect your LilyGo T-Dongle-S3 to your computer using a USB-C cable
2. Windows users might need to install CH340 drivers if the device is not recognized:
   - Download from [WCH CH340 Drivers](http://www.wch-ic.com/downloads/CH341SER_EXE.html)
   - Install the drivers
   - Reconnect the device

3. Identify the correct port:
   - Go to **Tools > Port**
   - Select the port that appears when your T-Dongle-S3 is connected
   - On Windows, it will be something like `COM3`
   - On macOS, it will be something like `/dev/cu.usbserial-XXX`
   - On Linux, it will be something like `/dev/ttyUSB0`

## 8. Upload the Setup Sketch

1. Open the provided `LilyGo_Complete_Setup.ino` sketch
2. Click the **Upload** button (right arrow)
3. If upload fails with "Timed out waiting for packet header":
   - Press and hold the BOOT button on the T-Dongle-S3
   - Click Upload
   - Release the BOOT button when you see "Connecting..."
4. After successful upload, the sketch will:
   - Initialize all necessary drivers
   - Test the display and SD card functionality
   - Verify that benchmark files are present
   - Show installation status on the display

## 9. Troubleshooting

### Upload Problems

- **Error: "Failed to connect to ESP32: Timed out waiting for packet header"**
  - Solution: Hold down the BOOT button while starting the upload, release when you see "Connecting..."

- **Error: "A fatal error occurred: Failed to connect to ESP32: Invalid head of packet"**
  - Solutions: 
    - Try a different USB-C cable (some are power-only)
    - Try a different USB port (preferably USB 2.0)
    - In **Tools**, set "Erase All Flash Before Sketch Upload" to "Enabled"

- **Error: "error: esp_image: image at 0x10000 has invalid magic byte"**
  - Solution: Verify that you selected the correct board (ESP32S3 Dev Module)

### Display Issues

- **No output on display**
  - Check TFT_eSPI configuration in `User_Setup_Select.h`
  - Verify pin definitions match the T-Dongle-S3
  - Ensure the backlight pin (38) is properly configured

- **Garbled or partial display**
  - Try different rotation settings (0-3)
  - Reduce SPI frequency in TFT_eSPI configuration

### SD Card Issues

- **"Card Mount Failed" error**
  - Verify the card is properly inserted
  - Try formatting the card using the [SD Card Formatter](https://www.sdcard.org/downloads/formatter/)
  - Check that SD_CS pin is set to 10

## 10. Next Steps

After successful installation and verification:

1. Upload the `tonal_benchmark_fixed.ino` sketch to run benchmarks
2. View results on the device's display
3. For detailed analysis, check the log file created on the SD card

For more detailed information about the benchmark process, refer to `TONAL_BENCHMARK_README.md`.
For troubleshooting, refer to `DIAGNOSTIC_README.md`.