#!/usr/bin/env python3
"""
Benchmark Data Generator for Tonal Compression Benchmark
This script generates a binary test file with a predefined pattern
that will be used for benchmarking the tonal compression algorithm.
"""

import os
import struct
import math
import sys

# Define parameters
DATA_SIZE = 1024  # 1KB default benchmark file
LARGE_TEST_SIZE = 32 * 1024  # 32KB extended test file

def generate_test_data(size, pattern_type="mixed"):
    """
    Generate test data with specified pattern
    
    pattern_type options:
    - "random": pseudo-random data
    - "incremental": 0-255 repeated
    - "sine": sine wave pattern
    - "mixed": combination of patterns (default)
    """
    data = bytearray(size)
    
    if pattern_type == "random":
        # Use a seeded random to ensure consistency
        import random
        random.seed(42)  # Fixed seed for reproducibility
        for i in range(size):
            data[i] = random.randint(0, 255)
            
    elif pattern_type == "incremental":
        for i in range(size):
            data[i] = i % 256
            
    elif pattern_type == "sine":
        for i in range(size):
            # Generate sine wave values mapped to 0-255
            value = int(127.5 + 127.5 * math.sin(i * 2 * math.pi / 128))
            data[i] = value
            
    elif pattern_type == "mixed":
        # First quarter: incremental
        for i in range(size // 4):
            data[i] = i % 256
            
        # Second quarter: sine wave
        for i in range(size // 4, size // 2):
            value = int(127.5 + 127.5 * math.sin((i - size // 4) * 2 * math.pi / 64))
            data[i] = value
            
        # Third quarter: alternating high/low values
        for i in range(size // 2, 3 * size // 4):
            data[i] = 240 if i % 2 == 0 else 16
            
        # Fourth quarter: pseudo-random with fixed seed
        import random
        random.seed(42)
        for i in range(3 * size // 4, size):
            data[i] = random.randint(0, 255)
    
    return data

def main():
    print("Tonal Compression Benchmark - Test Data Generator")
    print("=" * 50)
    
    # Generate standard benchmark file
    print(f"Generating {DATA_SIZE} byte benchmark data file...")
    benchmark_data = generate_test_data(DATA_SIZE, "mixed")
    
    with open("benchmark_data.bin", "wb") as f:
        f.write(benchmark_data)
    print(f"Created benchmark_data.bin ({len(benchmark_data)} bytes)")
    
    # Generate large test file if requested
    if len(sys.argv) > 1 and sys.argv[1] == "--large":
        print(f"\nGenerating {LARGE_TEST_SIZE} byte large test file...")
        large_test_data = generate_test_data(LARGE_TEST_SIZE, "mixed")
        
        with open("large_test.bin", "wb") as f:
            f.write(large_test_data)
        print(f"Created large_test.bin ({len(large_test_data)} bytes)")
    
    print("\nFiles generated successfully.")
    print("Copy these files to your SD card for use with the tonal_benchmark.ino sketch.")

if __name__ == "__main__":
    main()