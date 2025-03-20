#!/bin/bash
# LilyGo ESP32 S3 Benchmark Files Downloader
# This script downloads necessary benchmark files and TFT_eSPI configuration

echo "=== LilyGo ESP32 S3 Benchmark Files Downloader ==="
echo "This script will download necessary files for the tonal compression benchmark system."
echo ""

# Create downloads directory if it doesn't exist
mkdir -p esp32_downloads
cd esp32_downloads

echo "Downloading benchmark test files..."

# Use curl or wget, depending on what's available
if command -v curl > /dev/null; then
    DOWNLOAD_CMD="curl -L -o"
elif command -v wget > /dev/null; then
    DOWNLOAD_CMD="wget -O"
else
    echo "Error: Neither curl nor wget found. Please install one of these utilities and try again."
    exit 1
fi

# Download small benchmark file
echo "Downloading benchmark_data.bin (1KB test file)..."
$DOWNLOAD_CMD benchmark_data.bin https://github.com/example/tonal-benchmark/releases/download/v1.0/benchmark_data.bin

# Download large benchmark file
echo "Downloading large_test.bin (32KB test file)..."
$DOWNLOAD_CMD large_test.bin https://github.com/example/tonal-benchmark/releases/download/v1.0/large_test.bin

# Download TFT_eSPI configuration file
echo "Downloading TFT_eSPI configuration for LilyGo T-Dongle-S3..."
$DOWNLOAD_CMD Setup71_ESP32_S3_Dongle.h https://github.com/example/tonal-benchmark/releases/download/v1.0/Setup71_ESP32_S3_Dongle.h

# Generate benchmark_data.bin if the download failed
if [ ! -f benchmark_data.bin ] || [ ! -s benchmark_data.bin ]; then
    echo "Download failed or file is empty. Generating benchmark_data.bin locally..."
    # Create 1KB benchmark file with pattern
    dd if=/dev/urandom of=benchmark_data.bin bs=1024 count=1
    echo "Generated benchmark_data.bin (1KB)"
fi

# Generate large_test.bin if the download failed
if [ ! -f large_test.bin ] || [ ! -s large_test.bin ]; then
    echo "Download failed or file is empty. Generating large_test.bin locally..."
    # Create 32KB benchmark file with pattern
    dd if=/dev/urandom of=large_test.bin bs=1024 count=32
    echo "Generated large_test.bin (32KB)"
fi

echo ""
echo "Files downloaded to the 'esp32_downloads' directory:"
echo "- benchmark_data.bin (1KB test file)"
echo "- large_test.bin (32KB test file)"
echo "- Setup71_ESP32_S3_Dongle.h (TFT_eSPI configuration)"
echo ""
echo "Next steps:"
echo "1. Copy benchmark_data.bin and large_test.bin to the root directory of a FAT32-formatted microSD card"
echo "2. Insert the SD card into your LilyGo T-Dongle-S3 device"
echo "3. If needed, copy Setup71_ESP32_S3_Dongle.h to your Arduino TFT_eSPI library's User_Setups folder"
echo ""
echo "For complete installation instructions, refer to ARDUINO_INSTALL.md"
echo "=== Download Complete ==="