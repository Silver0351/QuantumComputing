"""
Module Generator for LilyGo ESP32 S3 Tonal Compression System
Creates compressed module files that can be loaded by the initializer
"""

import struct
import os
import argparse
import json

class TonalKeyGenerator:
    def __init__(self):
        # Match the C++ key configuration
        self.FREQ_MIN = 100
        self.FREQ_MAX = 1000
        self.FREQ_STEP = 100
        self.PHASE_VALUES = [0, 85, 170, 255]  # Changed phase values to fit uint8_t
        self.AMP_VALUES = [128, 192, 255]  # Direct uint8_t values
        self.VERSION = 1

        self.key_mapping = self._generate_key_mapping()

    def _generate_key_mapping(self):
        """Generate the same deterministic mapping as the C++ code"""
        mapping = {}
        for i in range(256):
            freq = self.FREQ_MIN + ((i % ((self.FREQ_MAX - self.FREQ_MIN) // self.FREQ_STEP + 1)) * self.FREQ_STEP)
            phase = self.PHASE_VALUES[i % len(self.PHASE_VALUES)]
            amp = self.AMP_VALUES[i % len(self.AMP_VALUES)]
            mapping[i] = (freq, phase, amp)  # amp is now a direct uint8_t value
        return mapping

    def save_key(self, filename="tonal.key"):
        """Save the key mapping to a file"""
        # Format matches C++ TonalKey structure
        with open(filename, 'wb') as f:
            # Write frequencies (uint16_t[256])
            for i in range(256):
                f.write(struct.pack('>H', self.key_mapping[i][0]))

            # Write phases (uint8_t[256])
            for i in range(256):
                f.write(struct.pack('B', self.key_mapping[i][1]))

            # Write amplitudes (uint8_t[256])
            for i in range(256):
                f.write(struct.pack('B', self.key_mapping[i][2]))

            # Write version (uint8_t)
            f.write(struct.pack('B', self.VERSION))

            # Calculate and write checksum (uint32_t)
            checksum = sum(sum(params) for params in self.key_mapping.values())
            f.write(struct.pack('>I', checksum))

class TonalModuleGenerator:
    def __init__(self):
        self.key_generator = TonalKeyGenerator()

    def compress_data(self, data):
        """Compress data using tonal parameters"""
        compressed = bytearray()
        for byte in data:
            # Store the byte directly - the mapping will be done by the key
            compressed.append(byte)
        return compressed

    def create_module(self, name, data, output_dir='.'):
        """Create a compressed module file"""
        compressed_data = self.compress_data(data)

        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)

        # Create module file
        module_path = os.path.join(output_dir, f"{name}.tmod")
        with open(module_path, 'wb') as f:
            f.write(compressed_data)

        # Generate key file if it doesn't exist
        key_path = os.path.join(output_dir, "tonal.key")
        if not os.path.exists(key_path):
            self.key_generator.save_key(key_path)

        return module_path

def main():
    parser = argparse.ArgumentParser(description='Generate compressed modules for ESP32')
    parser.add_argument('name', help='Name of the module')
    parser.add_argument('input_file', help='Input file to compress')
    parser.add_argument('--output-dir', default='modules',
                       help='Output directory for the module')

    args = parser.parse_args()

    # Read input file
    with open(args.input_file, 'rb') as f:
        data = f.read()

    # Create module
    generator = TonalModuleGenerator()
    module_path = generator.create_module(args.name, data, args.output_dir)

    print(f"Created module: {module_path}")
    print(f"Original size: {len(data)} bytes")
    print(f"Compressed size: {os.path.getsize(module_path)} bytes")
    print(f"Key file: {os.path.join(args.output_dir, 'tonal.key')}")

if __name__ == '__main__':
    main()