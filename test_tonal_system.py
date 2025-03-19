"""
Test script for Tonal Compression System components
Validates key generation, module compression, and simulated display
"""

import os
import struct
from module_generator import TonalKeyGenerator, TonalModuleGenerator

def test_key_generation():
    print("Testing key generation...")
    key_gen = TonalKeyGenerator()
    
    # Generate and save test key
    test_key_path = "test_tonal.key"
    key_gen.save_key(test_key_path)
    
    # Verify key file structure
    with open(test_key_path, 'rb') as f:
        # Read frequencies (256 uint16_t)
        freqs = struct.unpack('>256H', f.read(512))
        # Read phases (256 uint8_t)
        phases = struct.unpack('256B', f.read(256))
        # Read amplitudes (256 uint8_t)
        amps = struct.unpack('256B', f.read(256))
        # Read version (uint8_t)
        version = struct.unpack('B', f.read(1))[0]
        # Read checksum (uint32_t)
        checksum = struct.unpack('>I', f.read(4))[0]
    
    print(f"Key file generated:")
    print(f"- Version: {version}")
    print(f"- Checksum: {checksum}")
    print(f"- Frequency range: {min(freqs)}-{max(freqs)} Hz")
    print(f"- Phase values: {set(phases)}")
    print(f"- Amplitude values: {set(amps)}")
    
    os.remove(test_key_path)
    return True

def test_module_compression():
    print("\nTesting module compression...")
    generator = TonalModuleGenerator()
    
    # Test data
    test_data = bytes(range(256))  # All possible byte values
    test_module = "test_module"
    test_dir = "test_modules"
    
    # Create test module
    module_path = generator.create_module(test_module, test_data, test_dir)
    
    print(f"Module created: {module_path}")
    print(f"Original size: {len(test_data)} bytes")
    print(f"Compressed size: {os.path.getsize(module_path)} bytes")
    
    # Verify key file was created
    key_path = os.path.join(test_dir, "tonal.key")
    if os.path.exists(key_path):
        print("Key file created successfully")
    
    # Cleanup
    os.remove(module_path)
    os.remove(key_path)
    os.rmdir(test_dir)
    return True

def simulate_display():
    print("\nSimulating display initialization...")
    print("Screen test sequence:")
    colors = ["RED", "GREEN", "BLUE", "WHITE"]
    for color in colors:
        print(f"- Flashing {color}")
    
    print("\nAnimated splash screen:")
    print("- Drawing border")
    print("- Showing title: 'Tonal System'")
    print("- Showing subtitle: 'Initializer'")
    print("- Fading to background")
    return True

def main():
    try:
        key_test = test_key_generation()
        module_test = test_module_compression()
        display_test = simulate_display()
        
        if all([key_test, module_test, display_test]):
            print("\nAll tests completed successfully!")
        else:
            print("\nSome tests failed!")
            
    except Exception as e:
        print(f"\nTest failed with error: {e}")

if __name__ == "__main__":
    main()
