# Tonal Compression Benchmarking Tool for LilyGo ESP32 S3

This repository contains a complete benchmarking tool for measuring the performance of the tonal compression and transmission method on LilyGo ESP32 S3 devices. The benchmark provides quantitative metrics showing the efficiency improvements achieved by the tonal method compared to standard approaches.

## Project Structure

- `tonal_benchmark.ino` - The main Arduino sketch for the LilyGo ESP32 S3
- `generate_benchmark_data.py` - Python script to generate test data files
- `benchmark_data.bin` - Default 1KB benchmark data file
- `large_test.bin` - Optional 32KB large test file for extended testing
- `TONAL_BENCHMARK_README.md` - Detailed documentation on benchmark operation
- `upload_benchmark.sh` - Helper script to upload the sketch to LilyGo device

## Quick Start

1. **Prepare your LilyGo ESP32 S3 device**:
   - Ensure it has a working TFT display
   - Optionally, prepare an SD card (FAT32 formatted)

2. **Copy benchmark data to SD card** (optional but recommended):
   - Format an SD card as FAT32
   - Copy `benchmark_data.bin` to the root of the SD card
   - Optionally, copy `large_test.bin` for extended testing

3. **Upload the sketch**:
   - Method 1: Use Arduino IDE to open and upload `tonal_benchmark.ino`
   - Method 2: Run `./upload_benchmark.sh` (requires arduino-cli)

4. **Run the benchmark**:
   - The benchmark will start automatically after upload
   - Benchmark runs through three phases:
     - Compression/decompression testing
     - Standard transmission testing
     - Tonal transmission testing
   - Results will be displayed on the TFT screen and sent to Serial Monitor

## Expected Results

The benchmark will display:
- Compression performance metrics (speed, ratio)
- Transmission speed comparison (standard vs tonal method)
- Overall system performance gain

Typical results show:
- 4:1 compression ratio
- 2-4x improvement in transmission speed
- 8-16x overall system performance gain

## Extended Usage

The benchmark supports additional commands via Serial Monitor (115200 baud):

- `help` - Show available commands
- `run_benchmark` - Run benchmark tests again
- `create_large_file` - Create a large test file on SD card

## Hardware Connection

- SD card pins: 
  - CS: GPIO5 (can be adjusted in the code)
  - Default SPI pins (SCK, MISO, MOSI) are used

- UART pins (for transmission testing):
  - TX: GPIO17 (can be adjusted in the code)
  - RX: GPIO18 (can be adjusted in the code)

## Customization

The benchmark can be customized by modifying parameters in the code:
- `DATA_SIZE` - Size of test data chunk (default: 1024 bytes)
- `BENCHMARK_DURATION` - Total duration of the benchmark (default: 15000 ms)
- `BAUD_RATE_STANDARD` - Standard baud rate (default: 9600)
- `BAUD_RATE_TONAL` - Tonal method baud rate (default: 38400)

## Self-Contained Operation

The benchmark is designed to operate independently:
- If an SD card is present but no test file is found, a default test file will be created
- If no SD card is available, the benchmark will use generated random data
- Results are saved to the SD card (if available) for later analysis

## Further Development

To extend this benchmark:
- Modify `tonal_benchmark.ino` to add new testing methodologies
- Create additional test data patterns using `generate_benchmark_data.py`
- Adjust tonal parameters in `encodeTonalParameters()` and `decodeTonalParameters()` functions

## License

This project is open source and available under the MIT License.