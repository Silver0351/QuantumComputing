# LilyGo ESP32 S3 Diagnostics and Troubleshooting

This guide provides advanced diagnostic procedures and troubleshooting techniques for the LilyGo ESP32 S3 T-Dongle when using it for tonal compression applications.

## Hardware Diagnostic Procedures

### LED Status Diagnosis

The onboard LED (GPIO2) provides valuable information about the device status:

| Pattern | Meaning | Action Required |
|---------|---------|----------------|
| Steady on | Setup in progress | Wait for initialization to complete |
| Single blink every 2s | Normal operation | None - device is functioning properly |
| Fast blinking | Error state | Check serial output for specific error messages |
| Triple blink pattern | Waiting for user input | Press BOOT button if required |
| No blinking at all | Power issue or crash | Check power source, try resetting device |

### Physical Inspection

1. **MicroSD Card Slot**
   - Check for bent pins
   - Ensure card is seated properly and clicks into place
   - Verify card is not upside-down

2. **USB-C Port**
   - Inspect for debris or bent pins
   - Try multiple cables (some cables are power-only)
   - Check for any physical damage

3. **Display**
   - Verify the backlight is working (should emit light)
   - Check for any visible damage or dead pixels
   - Ensure ribbon cable is properly connected

4. **BOOT Button**
   - Test by holding during power-up
   - Should feel tactile feedback when pressed
   - Test continuity with multimeter if available

### Hardware Configuration Settings

For optimal performance, verify these board settings in Arduino IDE:

1. **CPU Frequency**: 240MHz (WiFi) is recommended
   - Lower to 160MHz only if experiencing instability

2. **Flash/PSRAM Configuration**:
   - For OPI PSRAM: Use OPI 80MHz flash mode
   - For QSPI PSRAM: Use QIO 80MHz flash mode (more reliable)
   - If experiencing errors, try disabling PSRAM temporarily

3. **Core Settings**:
   - "Arduino Runs On": Core 1 (default)
   - "Events Run On": Core 1 (default)
   - Only change if experiencing task scheduling issues

4. **Debug Level**:
   - For normal use: Set "Core Debug Level" to "None"
   - For troubleshooting: Set to "Error" or "Info"
   - For deep debugging: Set to "Debug" or "Verbose" (impacts performance)

5. **USB Configuration**:
   - "USB CDC On Boot": Enabled
   - "USB DFU On Boot": Enabled
   - "USB Mode": USB-OTG (TinyUSB)
   - "Upload Mode": USB-OTG

## Software Diagnostic Procedures

### Serial Monitor Diagnostics

Connect to the device at 115200 baud and use these diagnostic commands:

```
help
```
Shows available commands and basic information

```
show_results
```
Displays current benchmark metrics and system status

```
run_benchmark
```
Runs standard diagnostic benchmark to test functionality

### SD Card Diagnostics

Test SD card functionality with these steps:

1. Format card as FAT32 using official SD Card Formatter tool
2. Create test files with this serial command:
   ```
   create_large_file
   ```
3. Verify read operation with:
   ```
   run_large_benchmark
   ```

### Display Diagnostic Pattern

The tester sketch runs a diagnostic pattern on startup:
- **Red → Green → Blue → Black**: If all colors appear, display is working
- **Text appears**: Display driver is properly configured
- **No output**: Display driver issue or hardware failure

## Common Errors and Solutions

### Upload Errors

#### "A serial exception error occurred: Write timeout"

**Possible Causes:**
- USB cable is power-only (no data lines)
- USB port doesn't provide enough power
- ESP32 is in an inconsistent state

**Solutions:**
1. Try a different, high-quality USB-C cable
2. Use a USB 2.0 port instead of USB 3.0
3. Hold BOOT button during upload
4. Enable "Erase All Flash Before Sketch Upload" in Tools menu
5. Try reducing upload speed to 115200 baud

#### "Failed to connect to ESP32: Timed out waiting for packet header"

**Possible Causes:**
- ESP32 is not in bootloader mode
- Incorrect board settings in Arduino IDE
- Power issue

**Solutions:**
1. Press and hold BOOT button while initiating upload
2. Double-check board settings match LilyGo T-Dongle-S3
3. Try the following manual bootloader sequence:
   - Unplug USB
   - Hold BOOT button
   - Plug in USB while holding BOOT
   - Release BOOT after 2-3 seconds
   - Start upload immediately

#### "Flash Size Error"

**Possible Causes:**
- Incorrect board or partition scheme selected
- Sketch too large for selected partition

**Solutions:**
1. Verify "16MB Flash (3MB APP/9.9MB FATFS)" is selected
2. Check that the board is set to "ESP32S3 Dev Module"
3. Reduce sketch size by removing debug code if needed

### SD Card Errors

#### "Card Mount Failed"

**Possible Causes:**
- Card not inserted properly
- Incompatible card format
- Damaged card or slot
- Incorrect CS pin configuration

**Solutions:**
1. Re-insert the card, ensuring it clicks into place
2. Format card as FAT32 using SD Association formatter
3. Try a different card
4. Verify SD_CS is set to 10 in the sketch

#### "File not found" or "Failed to open file"

**Possible Causes:**
- Benchmark files not copied to the SD card
- Files in wrong location (not in root directory)
- SD card in read-only state

**Solutions:**
1. Copy benchmark_data.bin and large_test.bin to the root directory
2. Verify file names and location
3. Format card to remove read-only state
4. Make sure the card is not locked (physical switch)

### Display Issues

#### Display shows nothing

**Possible Causes:**
- TFT_eSPI not properly configured for T-Dongle-S3
- Backlight not enabled
- Wrong display rotation

**Solutions:**
1. Configure TFT_eSPI with Setup71_ESP32_S3_Dongle.h
2. Verify TFT_LED_PIN (38) is set to OUTPUT and HIGH
3. Try different rotation values (0-3)
4. Verify display pinout matches T-Dongle-S3

#### Garbled or partial display

**Possible Causes:**
- SPI speed too high
- Wrong display driver or pinout
- Power instability

**Solutions:**
1. Reduce SPI speed in TFT_eSPI configuration
2. Verify display model is ST7735S for T-Dongle-S3
3. Use a stable power source (PC USB port, not USB hub)
4. Add a small delay after display commands

## Advanced Hardware Debug

### Serial Debug Pins

For advanced debugging, use the following connections:

- **TX (GPIO43)** - Connect to RX of UART adapter
- **RX (GPIO44)** - Connect to TX of UART adapter
- **GND** - Connect to GND of UART adapter

### ESP32-S3 Recovery Mode

If the device is completely unresponsive or stuck in boot loop:

1. Disconnect USB
2. Hold BOOT button
3. Reconnect USB while holding BOOT
4. Keep holding BOOT for 5 seconds, then release
5. The device should now be in recovery mode
6. Use esptool.py with the `--before no_reset` option:
   ```
   esptool.py --chip esp32s3 --port COM3 --before no_reset erase_flash
   ```
7. After erasing, upload the tester sketch

## ESP32-S3 Register Dumps

For advanced debugging, run the LilyGoTester sketch with serial monitor and type:

```
dump_registers
```

This will output internal ESP32-S3 register values that can help diagnose hardware issues.

## Performance Issues

If benchmark results are significantly lower than expected:

1. **Check CPU frequency**
   - Verify in Tools menu that 240MHz is selected
   - Lower speeds will dramatically impact results

2. **Check SD card speed**
   - Use Class 10 or UHS-I cards for best performance
   - Benchmark results can vary up to 40% based on card speed

3. **Reduce serial logging**
   - Comment out Serial.print lines in benchmark functions
   - Heavy serial output can skew timing results

4. **Check power supply**
   - Unstable power can cause CPU throttling
   - Use a dedicated USB port (not a hub)

5. **Check debugging settings**
   - Set "Core Debug Level" to "None" for benchmark tests
   - Higher debug levels (Error, Info, Debug, Verbose) slow performance

6. **Verify PSRAM settings**
   - Make sure PSRAM is properly configured
   - For best performance with QSPI PSRAM, use QIO 80MHz flash mode
   - For best performance with OPI PSRAM, use OPI 80MHz flash mode

## Factory Reset

If your device is in an inconsistent state, perform a factory reset:

1. Upload the `FactoryReset.ino` sketch
2. Follow the on-screen instructions
3. After reset, upload the tester sketch, then the benchmark sketch

## Support Resources

- [ESP32-S3 Troubleshooting Guide](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/get-started/establish-serial-connection.html)
- [LilyGo T-Dongle-S3 GitHub Issues](https://github.com/Xinyuan-LilyGO/T-Dongle-S3/issues)
- [Arduino-ESP32 Troubleshooting](https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html)

If problems persist after trying these solutions, run the diagnostic sketch and share the full output from the serial monitor when seeking further assistance.