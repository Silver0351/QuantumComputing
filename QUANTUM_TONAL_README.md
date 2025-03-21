# Quantum-Inspired Tonal Compression

This document explains the color-coded quantum state representation system integrated with the tonal compression benchmark for the LilyGo ESP32-S3.

## Concept Overview

The Quantum-Tonal Compression system combines the efficiency of tonal data compression with a quantum-inspired state representation system that maps quantum properties to visual attributes. This approach enables efficient encoding, transmission, and visualization of complex data patterns.

### Color-Coded Quantum State Representation

The system uses a comprehensive mapping between quantum properties and color attributes:

| Quantum Property | Visual Attribute | Range |
|------------------|------------------|-------|
| Phase angle | Hue | 0-360° |
| Certainty/coherence | Saturation | 0-100% |
| Amplitude/energy | Brightness | 0-100% |

This creates an intuitive representation where:
- **Red (0°)** corresponds to a |0⟩ quantum state
- **Green (120°)** corresponds to a |1⟩ quantum state
- **Blue (240°)** corresponds to a |2⟩ quantum state
- Intermediate hues represent superposition states
- Low saturation indicates uncertainty 
- High brightness indicates high signal energy

### Stick Notation System

The quantum states are visualized using a "stick notation" system:

- **Vertical position**: Represents frequency band (lower frequency = lower position)
- **Horizontal position**: Represents time position in the signal
- **Stick length**: Represents amplitude strength
- **Stick orientation**: Represents phase (direction)
- **Stick color**: Full HSV encoding of quantum state (hue, saturation, brightness)

This creates a comprehensive visual representation where complex quantum-like patterns are immediately visible and intuitively understandable.

## Benchmark Details

The `TonalQuantumBenchmark.ino` sketch demonstrates and benchmarks this system on the LilyGo ESP32-S3 with TFT display. The benchmark measures:

1. **Encoding Performance**: Speed of extracting quantum states from tonal signals
2. **Visualization Performance**: Time to render quantum states on the display
3. **Serialization Performance**: Efficiency of encoding quantum states for transmission
4. **Transmission Performance**: Simulated data transfer rates
5. **Compression Ratio**: Data size reduction compared to raw signal data
6. **Quantum Fidelity**: State preservation quality (simulated)

## Installation Instructions

To install and run the Quantum-Tonal Benchmark:

1. **Prerequisites**:
   - Arduino IDE 1.8.x or 2.x
   - ESP32 Arduino core 2.0.5 or newer
   - TFT_eSPI library configured for LilyGo T-Display-S3
   - LilyGo ESP32-S3 with TFT display

2. **Board Configuration**:
   - Board: "ESP32S3 Dev Module" or "LilyGo T-Display-S3"
   - Flash Mode: "QIO"
   - Flash Size: "16MB"
   - PSRAM: "OPI PSRAM"
   - USB CDC On Boot: "Enabled"

3. **TFT_eSPI Configuration**:
   - Modify `User_Setup_Select.h` in the TFT_eSPI library
   - Uncomment the line: `#include <User_Setups/Setup_T_Display_S3.h>`

4. **Upload the Sketch**:
   - Connect your LilyGo ESP32-S3 board
   - Select the correct port in Arduino IDE
   - Upload the sketch (if upload fails, hold BOOT button while connecting)

5. **Running the Benchmark**:
   - The benchmark runs automatically on startup
   - Benchmark results are displayed on both TFT and Serial Monitor
   - Connect to Serial Monitor at 115200 baud to view detailed results

## Understanding the Results

After running the benchmark, the display will show:

- **Quantum States**: Number of detected quantum states in the signal
- **Compression Ratio**: Data size reduction compared to raw signal
- **Data Size**: Size of serialized quantum state data in bytes
- **Quantum Fidelity**: Quality of state preservation after transmission
- **Processing Times**: Time for each stage (encoding, visualization, etc.)
- **Tonal-Quantum Advantage**: Performance gain compared to standard methods

The benchmark demonstrates how the color-coded quantum state representation can compress signal data while preserving its quantum-like properties, achieving both size and speed advantages over traditional methods.

## Applications

This approach has several practical applications:

1. **Efficient Data Transmission**: Reduced data size with minimal information loss
2. **Quantum-Inspired Processing**: Using quantum concepts without quantum hardware
3. **Visual Pattern Recognition**: Direct visualization of signal patterns through color
4. **Intuitive Signal Analysis**: Representing complex data in an understandable format
5. **Edge AI Applications**: Compressed data representation for ML on microcontrollers
6. **Serial Device Communication**: Enhanced tonal compression for serial devices

## Technical Details

### Memory Usage

The benchmark allocates:
- Signal buffer: 4KB (1024 samples * 4 bytes per float)
- Quantum states: ~20KB (1000 states * ~20 bytes per state)
- Serialization buffer: ~20KB
- Display buffer: Uses TFT library's memory

PSRAM is recommended for complex signals with many quantum states.

### Performance Considerations

- **CPU Usage**: The encoding process is the most CPU-intensive part
- **Memory Efficiency**: Serialized quantum states typically use 1/4 to 1/10 the memory of raw signals
- **Display Rendering**: Visualization time scales linearly with quantum state count
- **Transmission Speed**: Limited by serial baud rate, typically 115200 bps

## Advanced Customization

The benchmark can be customized by modifying:

- `NUM_FREQUENCY_BANDS`: Change frequency resolution (more bands = more detail)
- `MAX_QUANTUM_STATES`: Maximum number of quantum states to track (higher = more memory)
- `TEST_SIGNAL_LENGTH`: Length of test signal (longer = more data, slower processing)
- `BENCHMARK_ITERATIONS`: Number of benchmark iterations to run (more = better average)

For real-world applications, replace the test signal generation with actual sensor data or communication signals.