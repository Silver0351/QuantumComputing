# LilyGo ESP32 S3 Diagnostic Tool

This tool performs comprehensive hardware testing of your LilyGo ESP32 S3 device with enhanced feedback and accuracy.

## 🔍 Tests Performed

1. **Display Test**
   - Cycles through RGB colors
   - Verifies display functionality
   - Tests text rendering
   - Reports timing metrics

2. **Memory Test**
   - Allocates 32KB test buffer
   - Writes and verifies pattern
   - Checks memory integrity
   - Reports allocation speed

3. **WiFi Test**
   - Scans for available networks
   - Verifies WiFi hardware functionality
   - Reports number of networks found
   - Measures scan duration

4. **Storage Test**
   - Mounts SPIFFS
   - Performs read/write operations
   - Verifies data integrity
   - Times I/O operations

5. **GPIO Test**
   - Tests STATUS LED
   - Verifies GPIO functionality
   - Reports response time

6. **Battery Test**
   - Monitors battery voltage (10-sample average)
   - Verifies charging circuit
   - Reports actual voltage level
   - Provides battery status (Excellent/Good/Fair/Low)

7. **Button Test**
   - Tests boot button
   - Tests user button
   - Verifies button responsiveness
   - Times user response

8. **SD Card Test**
   - Tests SD card initialization
   - Verifies read/write operations
   - Checks data integrity
   - Measures I/O speed

## 📱 Enhanced Display Output

The test results are shown with improved detail:
- Green text: Test passed
- Red text: Test failed
- Test duration in milliseconds
- Detailed status messages
- Battery voltage with status indicator
- Overall success rate percentage

## 💡 LED Status Indicators

The STATUS LED (GPIO 38) provides enhanced status feedback:
- Solid ON: All tests passed
- Slow Blink: Partial success (some tests failed)
- Fast Blink: All tests failed

## 📋 Installation Instructions

1. Open Arduino IDE
2. Install required libraries:
   - TFT_eSPI
   - Wire (built-in)
3. Configure board settings:
   - Board: "LILYGO T-Display-S3"
   - Upload Speed: 921600
   - Flash Frequency: 80MHz
   - Flash Mode: QIO
   - Partition Scheme: Default

4. Upload the sketch

## 🔍 Enhanced Serial Output

The Serial monitor (115200 baud) now provides detailed diagnostics:
```
Test: Battery
Status: PASS
Message: Battery: 4.12V (Excellent)
Duration: 105ms
------------------------
```

## 🔧 Troubleshooting

If tests fail:

1. **Display Test Failure**
   - Check display connection
   - Verify TFT_eSPI configuration
   - Check timing results for anomalies

2. **Memory Test Failure**
   - Restart device
   - Check for memory-intensive processes
   - Review allocation timing

3. **WiFi Test Failure**
   - Ensure area has WiFi networks
   - Check antenna connection
   - Verify scan duration is reasonable

4. **Storage Test Failure**
   - Try reformatting SPIFFS
   - Check flash memory health
   - Monitor I/O timing

5. **GPIO Test Failure**
   - Verify LED connection
   - Check GPIO configuration
   - Review response timing

6. **Battery Test Failure**
   - Check battery connection
   - Verify battery is charged
   - Check voltage divider circuit
   - Review sample readings for consistency

7. **Button Test Failure**
   - Clean button contacts
   - Check button pins
   - Verify pull-up resistors
   - Monitor response timing

8. **SD Card Test Failure**
   - Check SD card is properly inserted
   - Verify SD card is formatted correctly
   - Test with a different SD card
   - Review I/O timing metrics

## 📊 Performance Metrics

The tool now provides detailed performance metrics:
- Individual test durations
- Overall test suite completion time
- Success rate percentage
- Battery voltage accuracy (10-sample average)
- I/O operation speeds

## ⚠️ Important Notes

- Keep device powered during entire test sequence
- Ensure stable USB connection
- Tests take approximately 30 seconds to complete
- Do not interrupt testing process
- Review both display and Serial output for complete diagnostics
- Pay attention to timing metrics for performance issues

For additional support, refer to the LilyGo ESP32 S3 documentation or create an issue in the project repository.