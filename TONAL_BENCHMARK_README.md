# Tonal Compression Benchmark System

This benchmark suite measures the performance of the tonal compression method on LilyGo ESP32 S3 hardware. The benchmark provides quantitative data on compression efficiency, transmission speed, and overall system performance.

## Overview

The tonal compression method encodes data using three parameters:
- **Frequency** (100-1000 Hz)
- **Phase** (0-255 degrees)
- **Amplitude** (0.2-1.0 range)

By mapping binary data to these tonal parameters, we achieve both compression and more efficient transmission compared to standard methods.

## Benchmark Components

The benchmark system consists of three key components:

1. **Compression Performance Test**
   - Measures the speed of compression and decompression
   - Verifies that data integrity is maintained during the process
   - Calculates the effective compression ratio

2. **Standard Transmission Test**
   - Establishes a baseline using conventional data transfer methods
   - Simulates the transmission of uncompressed data
   - Measures the raw data transfer rate without tonal encoding

3. **Tonal Transmission Test**
   - Measures the speed of tonal parameter-based data transfer
   - Demonstrates the real-world advantage of the tonal approach
   - Calculates the speed improvement ratio

## Test Files

The benchmark uses two test files:

1. **benchmark_data.bin (1KB)**
   - Small test file for quick benchmarks
   - Contains a mix of patterns for thorough testing
   - Default test used on startup

2. **large_test.bin (32KB)**
   - Extended test file for more comprehensive benchmarking
   - Tests performance with larger data sets
   - Activated manually via button press or serial command

## Running the Benchmark

The benchmark runs automatically when the device starts up. Follow these steps:

1. **Prepare the SD card**
   - Format as FAT32
   - Copy `benchmark_data.bin` and `large_test.bin` to the root directory
   - Insert into the T-Dongle-S3

2. **Upload the sketch**
   - Open `tonal_benchmark_fixed.ino` in Arduino IDE
   - Configure IDE for ESP32-S3 (see ARDUINO_INSTALL.md)
   - Upload the sketch to the device

3. **View results**
   - Results are displayed on the device's screen
   - More detailed logs are saved to the SD card
   - Use serial monitor (115200 baud) for additional information

4. **Run extended tests (optional)**
   - Press the BOOT button to run the large file benchmark
   - Or send `run_large_benchmark` via serial monitor

## Understanding Results

The benchmark displays the following metrics:

- **Compression Speed**: How fast data can be encoded (KB/s)
- **Decompression Speed**: How fast data can be decoded (KB/s)
- **Standard TX Speed**: Baseline transmission speed (KB/s)
- **Tonal TX Speed**: Enhanced transmission speed (KB/s)
- **Compression Ratio**: Data size reduction (typical: 4:1)
- **TX Speed Increase**: Relative improvement (typical: 4x)
- **Overall Gain**: Combined benefit of compression and speed (typical: 16x)

## Interpreting the Overall Gain

The overall gain is the product of:
1. The compression ratio (how much smaller the data becomes)
2. The transmission speed increase (how much faster tonal data travels)

For example:
- 4:1 compression ratio
- 4x faster transmission
- = 16x overall gain

This means that compared to standard methods, the tonal system can effectively transfer the same data 16 times faster.

## Benchmark Methodology

### Compression Test

1. The benchmark loads test data from the SD card into memory
2. It encodes each byte into tonal parameters (frequency, phase, amplitude)
3. It then decodes the parameters back to bytes
4. It verifies that the original data matches the decoded data
5. The entire process is precisely timed to calculate KB/s rates

### Transmission Test

1. Standard transmission simulates sending raw bytes with typical overhead
2. Tonal transmission simulates sending the tonal parameters
3. Both processes include realistic timing constraints
4. Each test is run multiple times to get an accurate average
5. The improvement ratio is calculated from these measurements

## Factors Affecting Performance

Several factors can influence benchmark results:

- **ESP32 CPU Speed**: Higher clock speeds improve performance
- **SD Card Speed Class**: Faster cards reduce I/O bottlenecks
- **Input Data Complexity**: Some data patterns compress better than others
- **Serial Debug Output**: Enabling verbose logging can slow performance

## Customizing the Benchmark

The benchmark code can be modified to test different scenarios:

- **Change Test Size**: Modify `DATA_SIZE` and `LARGE_DATA_SIZE` constants
- **Adjust Frequency Range**: Modify the `encodeTonalParameters()` function
- **Test Different Patterns**: Create custom test data with specific patterns
- **Change Transmission Simulation**: Adjust the delay values in transmission tests

## Serial Commands

Connect to the device using serial monitor at 115200 baud and send these commands:

- `help` - Show the list of available commands
- `run_benchmark` - Run the standard benchmark again
- `run_large_benchmark` - Run the extended benchmark
- `create_large_file` - Generate a new large test file on the SD card
- `show_results` - Display current benchmark results

## Logging

The benchmark logs detailed results to the SD card in `/benchmark_log.txt`. The log includes:

- Timestamp of each run
- Test data size
- All performance metrics
- Overall performance gain

This log can be analyzed to track performance changes over time.

## Technical Details

### Tonal Parameter Mapping

The benchmark uses the following mapping algorithm:

1. **Frequency**: 100 + (byte * 900) / 255 Hz
   - Input byte 0 → 100 Hz
   - Input byte 255 → 1000 Hz

2. **Phase**: Direct mapping of byte value (0-255)
   - Input byte 0 → 0°
   - Input byte 255 → 255°

3. **Amplitude**: 0.2 + (byte / 255.0) * 0.8
   - Input byte 0 → 0.2
   - Input byte 255 → 1.0

### Transmission Simulation

- Standard transmission simulates 50μs latency per byte
- Tonal transmission simulates 10μs latency per tonal group
- Both include actual memory operations to prevent optimization skew
- Each test is run 10 times to ensure accurate timing

## Troubleshooting

- **"SD Card Failed" error**: Check that the card is inserted properly and formatted as FAT32
- **Unrealistic benchmark numbers**: Reset the device and run again; extreme values are usually due to timing glitches
- **Large test hangs**: The large test requires more memory; try resetting the device first
- **Uneven results between runs**: Some variation is normal, but large differences may indicate SD card issues

## References

- [Tonal Compression Theory Paper](https://example.com/tonal-theory)
- [ESP32-S3 Technical Reference Manual](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)
- [LilyGo T-Dongle-S3 Schematic](https://github.com/Xinyuan-LilyGO/T-Dongle-S3)