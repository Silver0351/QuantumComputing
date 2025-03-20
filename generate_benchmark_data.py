#!/usr/bin/env python3
"""
Benchmark Data Generator for Tonal Compression Benchmark
This script generates binary test files with predefined patterns
that will be used for benchmarking the tonal compression algorithm.
"""

import os
import sys
import random
import math
import argparse
from typing import List, Optional

def generate_test_data(size: int, pattern_type: str = "mixed") -> bytes:
    """
    Generate test data with specified pattern
    
    pattern_type options:
    - "random": pseudo-random data
    - "incremental": 0-255 repeated
    - "sine": sine wave pattern
    - "mixed": combination of patterns (default)
    - "zeros": all zeros
    - "ones": all 0xFF
    - "alternating": alternating 0x00 and 0xFF
    
    Args:
        size: Size of data to generate in bytes
        pattern_type: Type of pattern to generate
        
    Returns:
        Bytes object containing the generated data
    """
    data = bytearray(size)
    
    if pattern_type == "random":
        # Pure random data
        for i in range(size):
            data[i] = random.randint(0, 255)
    
    elif pattern_type == "incremental":
        # 0-255 repeating sequence
        for i in range(size):
            data[i] = i % 256
    
    elif pattern_type == "sine":
        # Sine wave pattern
        for i in range(size):
            # Generate sine wave with 64-byte period
            value = int(127.5 + 127.5 * math.sin(i * 2 * math.pi / 64))
            data[i] = value
    
    elif pattern_type == "zeros":
        # All zeros
        for i in range(size):
            data[i] = 0
    
    elif pattern_type == "ones":
        # All 0xFF
        for i in range(size):
            data[i] = 0xFF
    
    elif pattern_type == "alternating":
        # Alternating 0x00 and 0xFF
        for i in range(size):
            data[i] = 0xFF if i % 2 else 0x00
    
    elif pattern_type == "mixed":
        # Mixed patterns for comprehensive testing
        section_size = size // 4  # Divide into 4 sections
        
        # Section 1: Random data
        for i in range(section_size):
            data[i] = random.randint(0, 255)
        
        # Section 2: Incremental pattern
        for i in range(section_size, 2 * section_size):
            data[i] = (i - section_size) % 256
        
        # Section 3: Sine wave
        for i in range(2 * section_size, 3 * section_size):
            value = int(127.5 + 127.5 * math.sin((i - 2 * section_size) * 2 * math.pi / 64))
            data[i] = value
        
        # Section 4: Alternating high/low values with variable frequency
        for i in range(3 * section_size, size):
            pos = i - 3 * section_size
            freq = 1 + pos // (section_size // 8)  # Increasing frequency
            data[i] = 0xFF if (pos // freq) % 2 else 0x00
    
    else:
        raise ValueError(f"Unknown pattern type: {pattern_type}")
    
    return bytes(data)

def create_files(output_dir: str, patterns: List[str], small_size: int = 1024, large_size: int = 32768) -> None:
    """
    Create benchmark files with various patterns
    
    Args:
        output_dir: Directory to write files to
        patterns: List of pattern types to generate
        small_size: Size of small benchmark file in bytes (default: 1KB)
        large_size: Size of large benchmark file in bytes (default: 32KB)
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # Create standard benchmark files
    print(f"Generating benchmark_data.bin ({small_size} bytes) with 'mixed' pattern...")
    with open(os.path.join(output_dir, "benchmark_data.bin"), "wb") as f:
        f.write(generate_test_data(small_size, "mixed"))
    
    print(f"Generating large_test.bin ({large_size} bytes) with 'mixed' pattern...")
    with open(os.path.join(output_dir, "large_test.bin"), "wb") as f:
        f.write(generate_test_data(large_size, "mixed"))
    
    # Create additional pattern-specific files if requested
    if patterns and "mixed" not in patterns:
        patterns.append("mixed")  # Always include mixed
    
    if patterns:
        for pattern in set(patterns):
            if pattern != "mixed":  # Already created above
                filename = f"benchmark_{pattern}.bin"
                print(f"Generating {filename} ({small_size} bytes)...")
                with open(os.path.join(output_dir, filename), "wb") as f:
                    f.write(generate_test_data(small_size, pattern))
    
    print("All benchmark files generated successfully.")

def main():
    parser = argparse.ArgumentParser(description="Generate benchmark data files for tonal compression testing")
    parser.add_argument("--output-dir", "-o", default=".", help="Output directory for benchmark files")
    parser.add_argument("--small-size", "-s", type=int, default=1024, help="Size of small benchmark file in bytes (default: 1KB)")
    parser.add_argument("--large-size", "-l", type=int, default=32768, help="Size of large benchmark file in bytes (default: 32KB)")
    parser.add_argument("--patterns", "-p", nargs="*", choices=["random", "incremental", "sine", "zeros", "ones", "alternating", "mixed"], 
                      help="Generate additional pattern-specific benchmark files")
    
    args = parser.parse_args()
    
    create_files(args.output_dir, args.patterns, args.small_size, args.large_size)
    
    print("\nNext steps:")
    print("1. Copy these files to the root directory of a FAT32-formatted microSD card")
    print("2. Insert the SD card into your LilyGo T-Dongle-S3 device")
    print("3. Upload the benchmark sketch to your device")
    print("\nFor more details, refer to TONAL_BENCHMARK_README.md")

if __name__ == "__main__":
    main()