# Tonal Benchmark System for LilyGo ESP32 S3

## Overview

The Tonal Benchmark System measures the performance advantages of tonal compression and transmission methods compared to standard approaches. This system provides quantitative data demonstrating the efficiency improvements across multiple metrics.

## Benchmark Methodology

The benchmark evaluates three key aspects of the tonal method:

1. **Compression Performance**
   - Tests how quickly data can be compressed and decompressed
   - Measures the compression ratio achieved
   - Verifies data integrity after compression/decompression cycle

2. **Standard Transmission Speed**
   - Simulates transmission of uncompressed data
   - Uses standard UART communication
   - Measures raw throughput in KB/s

3. **Tonal Transmission Speed**
   - Simulates transmission using the tonal method
   - Uses optimized parameters for audio-based transmission
   - Measures effective throughput in KB/s

## Technical Details

### Hardware Requirements

- LilyGo ESP32 S3 device with TFT display
- MicroSD card (optional but recommended)
- USB connection for serial monitoring

### Test Data

The benchmark uses a carefully designed test data set that includes:
- Incremental pattern (0-255 repeating)
- Sine wave pattern 
- Alternating high/low values
- Pseudo-random data with fixed seed

This diverse pattern ensures comprehensive testing across different data types.

### Tonal Encoding

The benchmark implements a simplified version of the tonal compression algorithm:

1. **Frequency Encoding**: Maps data to frequency bands (100-1000 Hz)
2. **Phase Encoding**: Uses 4 distinct phase values (0°, 90°, 180°, 270°)
3. **Amplitude Encoding**: Utilizes 3 amplitude levels

This 3-parameter encoding allows each tonal "symbol" to represent multiple bytes, achieving compression while maintaining data integrity.

### Performance Metrics

The benchmark collects and displays:
- **Compression Speed**: How many KB/s can be processed
- **Compression Ratio**: How much the data is reduced (typically 4:1)
- **Standard TX Speed**: Baseline transmission speed 
- **Tonal TX Speed**: Enhanced transmission speed
- **Speed Improvement**: Percentage gain in transmission speed
- **Total System Gain**: Overall efficiency improvement factor

## Using the Benchmark

### Automatic Operation

1. After uploading the sketch, the benchmark runs automatically
2. Progress bars indicate each test phase
3. Final results display on the TFT screen and via Serial Monitor

### Serial Commands

The benchmark supports these commands (115200 baud):
- `help`: Display available commands
- `run_benchmark`: Run the benchmark again
- `create_large_file`: Create extended test file on SD card

### Results Interpretation

The benchmark displays results in the following format:

```
Final Results:

Compression:
- Speed: 120.5 KB/s
- Ratio: 4.0:1

Transmission:
- Std: 0.9 KB/s
- Tonal: 3.6 KB/s
- Improvement: +300.0%

Total System Gain:
- 16.0 times faster
```

#### Understanding Results

- **Compression Speed**: Higher is better. This shows how quickly the system can compress/decompress data.
- **Compression Ratio**: Higher is better. A 4:1 ratio means data is reduced to 25% of original size.
- **Standard TX Speed**: Baseline for comparison. Typically around 1 KB/s.
- **Tonal TX Speed**: Speed using the tonal method. Should be 2-4× higher than standard.
- **Improvement**: Percentage gain in transmission speed. 300% means 4× faster.
- **Total System Gain**: Combines compression ratio and transmission improvement. This shows the total efficiency gain of the complete system.

### SD Card Operation

Results are saved to the SD card in CSV format for later analysis. Each benchmark run adds a new entry to `bench_results.csv`.

## Advanced Configuration

### Parameter Tuning

The following parameters can be modified in the code:

- `DATA_SIZE`: Test data size (default: 1024 bytes)
- `BENCHMARK_DURATION`: Duration of each test phase (default: 15000 ms)
- `BAUD_RATE_STANDARD`: Standard transmission baud rate (default: 9600)
- `BAUD_RATE_TONAL`: Tonal transmission baud rate (default: 38400)
- `DISPLAY_UPDATE_INTERVAL`: Progress display update frequency (default: 100 ms)

### Extended Testing

For more thorough testing:
1. Create the large test file using the `create_large_file` command
2. Modify the `runLargeFileTest()` function to customize the test approach
3. Add this function call to the main benchmark sequence if desired

## Troubleshooting

### Display Issues
- If the display shows incorrect information, check the TFT library configuration
- Ensure the correct rotation is set with `tft.setRotation(1)`

### SD Card Problems
- Verify the SD card is formatted as FAT32
- Check that the CS pin matches your hardware configuration
- Try a different card if persistent issues occur

### Inconsistent Results
- Ensure the device is fully charged or connected to stable power
- Eliminate interference sources that may affect UART transmission
- Run multiple tests and average the results for greater accuracy

## Further Development

This benchmark can be extended by:

1. Adding new test methodologies
2. Implementing more sophisticated tonal encoding algorithms
3. Testing with different data patterns and sizes
4. Integrating with actual audio hardware for real-world testing
5. Comparing against other compression techniques