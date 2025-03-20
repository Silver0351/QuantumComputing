# LilyGo ESP32 S3 Setup for Tonal Compression

This guide will walk you through setting up your LilyGo ESP32 S3 device for use with the tonal compression benchmark system.

## Hardware Requirements

- LilyGo ESP32 S3 T-Dongle board
- MicroSD card (8GB or larger recommended)
- USB-C cable for data transfer and power
- Computer with Arduino IDE installed

## Software Requirements

- Arduino IDE 2.0 or newer
- ESP32 board support package
- Required libraries:
  - TFT_eSPI
  - SD
  - SPI
  - Wire

## Installation Steps

### Step 1: Install Arduino IDE and ESP32 Support

1. Download and install Arduino IDE 2.0 or newer from [arduino.cc](https://www.arduino.cc/en/software)
2. Open Arduino IDE
3. Go to **File > Preferences**
4. Add the following URL to the "Additional Boards Manager URLs" field:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
5. Go to **Tools > Board > Boards Manager**
6. Search for "ESP32" and install the latest version of "ESP32 by Espressif Systems"

### Step 2: Configure Board Settings

1. After installing the ESP32 package, go to **Tools > Board > ESP32 Arduino**
2. Select **ESP32S3 Dev Module**
3. Configure the following settings under the Tools menu:
   - USB CDC On Boot: **Enabled**
   - CPU Frequency: **240MHz**
   - USB DFU On Boot: **Enabled**
   - Flash Size: **16MB (128Mb)**
   - USB Firmware MSC On Boot: **Disabled**
   - PSRAM: **Disabled**
   - Partition Scheme: **16MB Flash (3MB APP/9.9MB FATFS)**
   - Upload Mode: **UART0 / Hardware CDC**
   - Upload Speed: **921600**

### Step 3: Install Required Libraries

1. Go to **Tools > Manage Libraries**
2. Search for and install the following libraries:
   - TFT_eSPI
   - SD (usually pre-installed)
   - Wire (usually pre-installed)
   - SPI (usually pre-installed)

### Step 4: Configure TFT_eSPI for T-Dongle-S3

The TFT_eSPI library needs to be configured specifically for LilyGo T-Dongle-S3:

1. Find the TFT_eSPI library folder (usually in your Arduino libraries folder)
2. Open the `User_Setup_Select.h` file
3. Comment out the default setup line: 
   ```
   // #include <User_Setup.h>
   ```
4. Add the following line (uncommented):
   ```
   #include <User_Setups/Setup71_ESP32_S3_Dongle.h>
   ```
5. Save and close the file

> **Alternative**: Create a new file named `User_Setup_Select.h` in your sketch folder with only the line `#include <User_Setups/Setup71_ESP32_S3_Dongle.h>`. This will override the library's default file.

### Step 5: Prepare SD Card

1. Format your MicroSD card to FAT32 format
2. Download the benchmark data files:
   - benchmark_data.bin (1KB test file)
   - large_test.bin (32KB test file)
3. Copy these files to the root directory of your SD card
4. Insert the SD card into the T-Dongle-S3's microSD slot

### Step 6: Upload the Tester Sketch

1. First, upload the `LilyGoTester.ino` sketch to verify all hardware components are working correctly
2. To upload:
   - Connect the T-Dongle-S3 to your computer via USB
   - In Arduino IDE, select the correct COM port under **Tools > Port**
   - Click the Upload button (right-facing arrow)
   - If needed, press the BOOT button on the device during the "Connecting..." stage
3. After successful upload, the device will run a hardware test sequence
4. Verify that all critical components (display and SD card) pass the tests

### Step 7: Factory Reset (Optional)

If you need to reset your device to a clean state:

1. Upload the `FactoryReset.ino` sketch
2. Follow the on-screen instructions to perform a factory reset
3. This will erase all configuration and prepare the device for use

### Step 8: Upload the Benchmark Sketch

1. Upload the `tonal_benchmark_fixed.ino` sketch
2. The benchmark will start automatically after upload
3. Results will be displayed on the device's screen and logged to the SD card

## Troubleshooting

### Upload Issues

- **Serial port not found**
  - Check that the device is properly connected
  - Try a different USB cable (some cables are power-only)
  - Try a different USB port (preferably USB 2.0)
  - Install CP210x or CH340 drivers if needed

- **Upload fails with "A device attached to the system is not functioning"**
  1. Unplug the device
  2. Hold BOOT button
  3. Plug in the device while holding BOOT
  4. Release BOOT after 2 seconds
  5. Try upload again

- **"Failed to connect" error**
  - Press and hold BOOT button when you see "Connecting..." in the IDE
  - Try enabling "Erase All Flash Before Sketch Upload" in the Tools menu
  - Try a slower upload speed (115200)

### Display Issues

- **No display output**
  - Check that the TFT_eSPI library is properly configured for T-Dongle-S3
  - Verify the backlight is working (should emit light)
  - Try resetting the device

### SD Card Issues

- **"Card Mount Failed" error**
  - Check that the SD card is properly inserted
  - Try reformatting the card to FAT32
  - Try a different card

## LED Status Codes

The onboard LED will blink in different patterns to indicate status:

- **Rapid blinking (10 times)**: Factory reset cancelled
- **Slow blinking (once every 2 seconds)**: Device failed critical tests
- **Quick blink followed by long pause**: Device passed all tests and is ready
- **Three quick blinks every 3 seconds**: Factory reset complete, reboot required

## Serial Commands

The benchmark sketch accepts the following commands via Serial Monitor (115200 baud):

- `help` - Show command list
- `run_benchmark` - Run the standard benchmark
- `run_large_benchmark` - Run the extended benchmark
- `create_large_file` - Create a new large test file
- `show_results` - Show current benchmark results

## Additional Resources

- [LilyGo T-Dongle-S3 GitHub Repository](https://github.com/Xinyuan-LilyGO/T-Dongle-S3)
- [ESP32-S3 Technical Reference Manual](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)
- [TFT_eSPI Library Documentation](https://github.com/Bodmer/TFT_eSPI)