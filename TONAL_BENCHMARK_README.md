# LilyGo ESP32 S3 Tonal Compression & Transmission Benchmark Tool

This comprehensive tool benchmarks both the compression/decompression performance and data transmission capabilities of the tonal method on your LilyGo ESP32 S3 device. It compares standard serial transmission with our optimized tonal transmission approach for a complete system evaluation.

## Features

- **Three-phase benchmark**: Tests compression, standard transmission, and tonal transmission
- **15-second performance test**: Each phase runs for 5 seconds for a total of 15 seconds of benchmarking
- **Visual feedback**: Real-time progress bar and percentage display during the benchmark
- **Detailed metrics**: Shows compression cycles, data processed, processing speed, compression ratio
- **Transmission comparison**: Directly compares standard serial transmission with tonal transmission
- **Overall system gain**: Calculates the total performance improvement from the combined approach
- **Verification**: Validates that decompressed data matches the original

## Hardware Requirements

- LilyGo ESP32 S3 device (T-Dongle-S3 or similar)
- USB cable for programming
- TFT display (integrated in most LilyGo ESP32 S3 boards)
- Optional: Second ESP32 device for actual serial communication testing (the benchmark will simulate the transmission if a second device is not available)

## Installation Instructions

1. **Set up Arduino IDE**:
   - Install Arduino IDE 2.0 or newer
   - Add ESP32 board support via Board Manager
   - Configure for "ESP32S3 Dev Module"
   - Set appropriate flash size and speed

2. **Install Required Libraries**:
   - TFT_eSPI (for display)
   - SPI (included in Arduino)
   - SD (for optional SD card functionality)

3. **Configure TFT_eSPI Library**:
   - Open the TFT_eSPI library's User_Setup.h file
   - Uncomment the ESP32 S3 section 
   - Configure the correct pins for your specific board

4. **Upload the Sketch**:
   - Open tonal_benchmark.ino in Arduino IDE
   - Select your board and port
   - Click Upload

## Running the Benchmark

1. After uploading, the benchmark will start automatically
2. The display will show:
   - An initial welcome screen
   - A progress bar during the 15-second benchmark
   - Final results showing:
     - Cycles completed
     - Total data processed
     - Processing speed (KB/s)
     - Compression ratio

## Understanding the Results

- **Cycles**: The number of complete compression/decompression cycles completed in 15 seconds
- **Data**: The total amount of data processed during the benchmark
- **Speed**: The processing speed in KB per second
- **Ratio**: The compression ratio achieved (bytes in : bytes out)

A higher number of cycles and processing speed indicates better performance.

## Customization

You can modify the following parameters in the code:

- `DATA_SIZE`: Change the size of the data chunk processed in each cycle (default: 1024 bytes)
- `BENCHMARK_DURATION`: Change the benchmark duration (default: 15000 ms)
- `DISPLAY_UPDATE_INTERVAL`: Change how often the display updates (default: 100 ms)

## Troubleshooting

- If the display doesn't show anything, check that your TFT_eSPI library is configured correctly for your board
- If you see verification errors in the Serial Monitor, there may be issues with the encoding/decoding algorithms
- If the benchmark seems slow, ensure your board is running at the correct CPU frequency (240MHz recommended)

## Serial Output

Connect to the Serial Monitor at 115200 baud to see additional debugging information and benchmark results.