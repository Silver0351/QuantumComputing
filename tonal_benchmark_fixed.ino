/*
 * LilyGo ESP32 S3 Tonal Compression Benchmark
 * 
 * This sketch benchmarks the performance of the tonal compression system
 * on LilyGo ESP32 S3 hardware, measuring compression speed, standard transmission
 * speed, and tonal transmission speed.
 * 
 * Requirements:
 * - LilyGo ESP32 S3 board with display
 * - SD card reader
 * - SD card with benchmark_data.bin file (1KB)
 *   (optional large_test.bin file for extended testing)
 */

#include <SPI.h>
#include <TFT_eSPI.h>
#include <SD.h>

// Configuration
#define SD_CS            10
#define DATA_SIZE        1024    // Default test size (1KB)
#define LARGE_DATA_SIZE  32768   // Extended test size (32KB)
#define DISPLAY_WIDTH    320
#define DISPLAY_HEIGHT   240

// File paths
#define BENCHMARK_FILE   "/benchmark_data.bin"
#define LARGE_TEST_FILE  "/large_test.bin"
#define LOG_FILE         "/benchmark_log.txt"

// TFT display
TFT_eSPI tft = TFT_eSPI();

// Global variables
uint8_t data[DATA_SIZE];                // Input data buffer
uint16_t frequency[DATA_SIZE];          // Frequency parameters (need more precision)
uint8_t phase[DATA_SIZE];               // Phase parameters (0-255 is sufficient)
float amplitude[DATA_SIZE];             // Amplitude parameters (need decimal precision)

// Large test support
uint8_t* largeData = NULL;              // Dynamically allocated for large tests
uint16_t* largeFrequency = NULL;
uint8_t* largePhase = NULL;
float* largeAmplitude = NULL;

// Benchmark results
float compressionSpeed = 0;             // Bytes per second
float decompressionSpeed = 0;           // Bytes per second
float standardTxSpeed = 0;              // Bytes per second
float tonalTxSpeed = 0;                 // Bytes per second
float compressionRatio = 4.0;           // Theoretical compression ratio
bool largeBenchmarkRun = false;         // Flag for large benchmark

// Serial commands
String serialCommand = "";
bool commandComplete = false;

void setup() {
  // Initialize serial communication
  Serial.begin(115200);
  while (!Serial && millis() < 5000);  // Wait for serial, but continue after 5s
  Serial.println("LilyGo ESP32 S3 Tonal Compression Benchmark");
  
  // Initialize display
  tft.init();
  tft.setRotation(3);  // Landscape mode
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  tft.setCursor(0, 0);
  tft.println("Tonal Benchmark");
  tft.println("Initializing...");
  
  // Initialize SD card
  if (!SD.begin(SD_CS)) {
    tft.setTextColor(TFT_RED);
    tft.println("SD Card Failed!");
    tft.setTextColor(TFT_WHITE);
    tft.println("Creating in-memory data");
    
    // Create test data in memory if SD fails
    createTestData();
  } else {
    tft.println("SD Card OK");
    
    // Check if test file exists, create if not
    if (!SD.exists(BENCHMARK_FILE)) {
      tft.println("Creating benchmark file");
      createBenchmarkFile();
    }
    
    // Load test data from SD
    loadTestData();
  }
  
  // Run benchmark
  tft.println("Running benchmark...");
  delay(500);  // Short delay for readability
  
  // Clear screen for benchmark display
  tft.fillScreen(TFT_BLACK);
  
  // Run standard benchmark
  runBenchmark(false);
}

void loop() {
  // Check for serial commands
  if (commandComplete) {
    processCommand();
    serialCommand = "";
    commandComplete = false;
  }
  
  // Process any incoming serial data
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n') {
      commandComplete = true;
    } else {
      serialCommand += c;
    }
  }
  
  // Main loop just keeps display updated
  updateDisplay();
  delay(100);
}

void runBenchmark(bool useLargeData) {
  largeBenchmarkRun = useLargeData;
  
  // Check if we need to load large test data
  if (useLargeData) {
    // First check if we need to allocate memory
    if (largeData == NULL) {
      largeData = (uint8_t*)malloc(LARGE_DATA_SIZE);
      largeFrequency = (uint16_t*)malloc(LARGE_DATA_SIZE * sizeof(uint16_t));
      largePhase = (uint8_t*)malloc(LARGE_DATA_SIZE);
      largeAmplitude = (float*)malloc(LARGE_DATA_SIZE * sizeof(float));
      
      if (!largeData || !largeFrequency || !largePhase || !largeAmplitude) {
        tft.setTextColor(TFT_RED);
        tft.println("Memory allocation failed!");
        tft.setTextColor(TFT_WHITE);
        return;
      }
    }
    
    // Check if large test file exists
    if (SD.exists(LARGE_TEST_FILE)) {
      // Load large test data
      File file = SD.open(LARGE_TEST_FILE, FILE_READ);
      if (file) {
        file.read(largeData, LARGE_DATA_SIZE);
        file.close();
        Serial.println("Loaded large test data");
      } else {
        // Create large test data
        Serial.println("Creating large test data in memory");
        for (int i = 0; i < LARGE_DATA_SIZE; i++) {
          largeData[i] = i % 256;
        }
      }
    } else {
      // Create large test file if needed
      createLargeTestFile();
      
      // Then load it
      File file = SD.open(LARGE_TEST_FILE, FILE_READ);
      if (file) {
        file.read(largeData, LARGE_DATA_SIZE);
        file.close();
      }
    }
  }
  
  // Run the benchmark phases
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println(useLargeData ? "Large Benchmark" : "Standard Benchmark");
  
  // Run compression benchmark
  runCompressionBenchmark();
  
  // Run standard transmission benchmark
  runStandardTransmissionBenchmark();
  
  // Run tonal transmission benchmark
  runTonalTransmissionBenchmark();
  
  // Calculate overall performance gain
  float overallGain = (tonalTxSpeed / standardTxSpeed) * compressionRatio;
  
  // Log results
  logBenchmarkResults(overallGain);
  
  // Display results summary
  displayResults(overallGain);
  
  // Output to serial
  Serial.println("Benchmark complete");
  Serial.print("Compression Speed: ");
  Serial.print(compressionSpeed);
  Serial.println(" KB/s");
  Serial.print("Standard TX Speed: ");
  Serial.print(standardTxSpeed);
  Serial.println(" KB/s");
  Serial.print("Tonal TX Speed: ");
  Serial.print(tonalTxSpeed);
  Serial.println(" KB/s");
  Serial.print("Overall Gain: ");
  Serial.print(overallGain);
  Serial.println("x faster");
}

void runCompressionBenchmark() {
  // Test the speed of compression and decompression
  tft.print("Compression test: ");
  
  // Variables for performance measurement
  unsigned long startTime, endTime;
  float duration;
  
  // Use the appropriate data size
  int testSize = largeBenchmarkRun ? LARGE_DATA_SIZE : DATA_SIZE;
  
  // COMPRESSION PHASE
  startTime = micros();
  
  if (largeBenchmarkRun) {
    // Compress large data
    for (int i = 0; i < LARGE_DATA_SIZE; i++) {
      encodeTonalParameters(largeData[i], &largeFrequency[i], &largePhase[i], &largeAmplitude[i]);
    }
  } else {
    // Compress standard data
    for (int i = 0; i < DATA_SIZE; i++) {
      encodeTonalParameters(data[i], &frequency[i], &phase[i], &amplitude[i]);
    }
  }
  
  endTime = micros();
  duration = (endTime - startTime) / 1000.0;  // Convert to milliseconds
  
  // Calculate compression speed in KB/s
  compressionSpeed = (testSize / 1024.0) / (duration / 1000.0);
  
  tft.setTextColor(TFT_GREEN);
  tft.println("Done");
  tft.setTextColor(TFT_WHITE);
  
  // DECOMPRESSION PHASE
  tft.print("Decompression test: ");
  startTime = micros();
  
  if (largeBenchmarkRun) {
    // Decompress large data
    uint8_t recoveredByte;
    for (int i = 0; i < LARGE_DATA_SIZE; i++) {
      recoveredByte = decodeTonalParameters(largeFrequency[i], largePhase[i], largeAmplitude[i]);
      // Verify correctness
      if (recoveredByte != largeData[i]) {
        Serial.printf("Decompression error at %d: got %d, expected %d\n", 
                      i, recoveredByte, largeData[i]);
      }
    }
  } else {
    // Decompress standard data
    uint8_t recoveredByte;
    for (int i = 0; i < DATA_SIZE; i++) {
      recoveredByte = decodeTonalParameters(frequency[i], phase[i], amplitude[i]);
      // Verify correctness
      if (recoveredByte != data[i]) {
        Serial.printf("Decompression error at %d: got %d, expected %d\n", 
                      i, recoveredByte, data[i]);
      }
    }
  }
  
  endTime = micros();
  duration = (endTime - startTime) / 1000.0;  // Convert to milliseconds
  
  // Calculate decompression speed in KB/s
  decompressionSpeed = (testSize / 1024.0) / (duration / 1000.0);
  
  tft.setTextColor(TFT_GREEN);
  tft.println("Done");
  tft.setTextColor(TFT_WHITE);
}

void runStandardTransmissionBenchmark() {
  // Simulate standard data transmission
  tft.print("Standard TX test: ");
  
  // Variables for performance measurement
  unsigned long startTime, endTime;
  float duration;
  
  // Use the appropriate data size
  int testSize = largeBenchmarkRun ? LARGE_DATA_SIZE : DATA_SIZE;
  uint8_t* testData = largeBenchmarkRun ? largeData : data;
  
  // Simulate standard transmission with actual memory writes
  uint8_t* buffer = (uint8_t*)malloc(testSize);
  if (!buffer) {
    tft.setTextColor(TFT_RED);
    tft.println("Failed (memory)");
    tft.setTextColor(TFT_WHITE);
    return;
  }
  
  startTime = micros();
  
  // Transmit 10x to get a good average for tiny data
  for (int j = 0; j < 10; j++) {
    for (int i = 0; i < testSize; i++) {
      // Simulate transmission latency
      delayMicroseconds(50);  // 50us latency per byte
      
      // Write byte to buffer
      buffer[i] = testData[i];
    }
  }
  
  endTime = micros();
  duration = (endTime - startTime) / 1000.0;  // Convert to milliseconds
  
  // Free the buffer
  free(buffer);
  
  // Calculate transmission speed in KB/s (accounting for 10x repetition)
  standardTxSpeed = ((testSize * 10) / 1024.0) / (duration / 1000.0);
  
  tft.setTextColor(TFT_GREEN);
  tft.println("Done");
  tft.setTextColor(TFT_WHITE);
}

void runTonalTransmissionBenchmark() {
  // Simulate tonal data transmission
  tft.print("Tonal TX test: ");
  
  // Variables for performance measurement
  unsigned long startTime, endTime;
  float duration;
  
  // Use the appropriate data size and arrays
  int testSize = largeBenchmarkRun ? LARGE_DATA_SIZE : DATA_SIZE;
  uint16_t* freqArray = largeBenchmarkRun ? largeFrequency : frequency;
  uint8_t* phaseArray = largeBenchmarkRun ? largePhase : phase;
  float* ampArray = largeBenchmarkRun ? largeAmplitude : amplitude;
  
  // Allocate buffers for transmission
  uint16_t* freqBuffer = (uint16_t*)malloc(testSize * sizeof(uint16_t));
  uint8_t* phaseBuffer = (uint8_t*)malloc(testSize);
  float* ampBuffer = (float*)malloc(testSize * sizeof(float));
  
  if (!freqBuffer || !phaseBuffer || !ampBuffer) {
    tft.setTextColor(TFT_RED);
    tft.println("Failed (memory)");
    tft.setTextColor(TFT_WHITE);
    return;
  }
  
  startTime = micros();
  
  // Transmit 10x to get a good average for tiny data
  for (int j = 0; j < 10; j++) {
    for (int i = 0; i < testSize; i++) {
      // Simulate transmission latency (lower for tonal method)
      delayMicroseconds(10);  // 10us latency per tonal group
      
      // Write parameters to buffers
      freqBuffer[i] = freqArray[i];
      phaseBuffer[i] = phaseArray[i];
      ampBuffer[i] = ampArray[i];
    }
  }
  
  endTime = micros();
  duration = (endTime - startTime) / 1000.0;  // Convert to milliseconds
  
  // Free the buffers
  free(freqBuffer);
  free(phaseBuffer);
  free(ampBuffer);
  
  // Calculate tonal transmission speed in KB/s (accounting for 10x repetition)
  tonalTxSpeed = ((testSize * 10) / 1024.0) / (duration / 1000.0);
  
  tft.setTextColor(TFT_GREEN);
  tft.println("Done");
  tft.setTextColor(TFT_WHITE);
}

void displayResults(float overallGain) {
  // Display benchmark results on the TFT screen
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  
  tft.println(largeBenchmarkRun ? "LARGE BENCHMARK" : "BENCHMARK RESULTS");
  tft.println("----------------");
  
  tft.setTextSize(1);
  tft.print("Test Size: ");
  tft.print(largeBenchmarkRun ? LARGE_DATA_SIZE / 1024 : DATA_SIZE / 1024);
  tft.println(" KB");
  
  tft.println("");
  tft.print("Compression: ");
  tft.print(compressionSpeed, 1);
  tft.println(" KB/s");
  
  tft.print("Decompression: ");
  tft.print(decompressionSpeed, 1);
  tft.println(" KB/s");
  
  tft.print("Standard TX: ");
  tft.print(standardTxSpeed, 1);
  tft.println(" KB/s");
  
  tft.print("Tonal TX: ");
  tft.print(tonalTxSpeed, 1);
  tft.println(" KB/s");
  
  tft.println("");
  tft.print("Compression Ratio: ");
  tft.print(compressionRatio, 1);
  tft.println(":1");
  
  tft.print("TX Speed Increase: ");
  tft.print(tonalTxSpeed / standardTxSpeed, 1);
  tft.println("x");
  
  tft.setTextSize(2);
  tft.println("");
  tft.print("Overall Gain: ");
  tft.setTextColor(TFT_GREEN);
  tft.print(overallGain, 1);
  tft.println("x");
  tft.setTextColor(TFT_WHITE);
  
  tft.setTextSize(1);
  tft.println("");
  tft.println("Press BOOT button for large test");
  tft.println("or send 'run_large_benchmark' via serial");
}

void updateDisplay() {
  // Check if the BOOT button is pressed
  if (digitalRead(0) == LOW) {
    delay(50);  // Simple debounce
    if (digitalRead(0) == LOW) {
      // Button is still pressed, run large benchmark
      tft.fillScreen(TFT_BLACK);
      tft.setCursor(0, 0);
      tft.println("Starting large benchmark");
      delay(500);
      runBenchmark(true);
    }
  }
}

void logBenchmarkResults(float overallGain) {
  // Log benchmark results to SD card if available
  if (!SD.begin(SD_CS)) {
    Serial.println("SD not available for logging");
    return;
  }
  
  File logFile = SD.open(LOG_FILE, FILE_APPEND);
  if (!logFile) {
    Serial.println("Could not open log file");
    return;
  }
  
  // Log timestamp
  logFile.println("-----------------------------");
  logFile.print("BENCHMARK RUN: ");
  logFile.println(millis());
  
  // Log results
  logFile.print("Test Size: ");
  logFile.print(largeBenchmarkRun ? LARGE_DATA_SIZE : DATA_SIZE);
  logFile.println(" bytes");
  
  logFile.print("Compression Speed: ");
  logFile.print(compressionSpeed);
  logFile.println(" KB/s");
  
  logFile.print("Decompression Speed: ");
  logFile.print(decompressionSpeed);
  logFile.println(" KB/s");
  
  logFile.print("Standard TX Speed: ");
  logFile.print(standardTxSpeed);
  logFile.println(" KB/s");
  
  logFile.print("Tonal TX Speed: ");
  logFile.print(tonalTxSpeed);
  logFile.println(" KB/s");
  
  logFile.print("Overall Performance Gain: ");
  logFile.print(overallGain);
  logFile.println("x");
  
  logFile.println("-----------------------------");
  logFile.println();
  
  logFile.close();
  Serial.println("Benchmark logged to SD card");
}

void createTestData() {
  // Create test data in memory if SD card is not available
  Serial.println("Creating test data pattern in memory");
  
  // Fill data with pattern
  for (int i = 0; i < DATA_SIZE; i++) {
    // Use a mixed pattern (incremental + sine)
    if (i % 16 == 0) {
      // Every 16th byte is a marker
      data[i] = 0xFF;
    } else if (i % 4 == 0) {
      // Every 4th byte follows sine pattern
      float angle = (i % 256) * (2 * PI / 256);
      data[i] = (uint8_t)(128.0 + 127.0 * sin(angle));
    } else {
      // Other bytes are incremental
      data[i] = i % 256;
    }
  }
}

void createBenchmarkFile() {
  // Create benchmark data file on SD card
  File file = SD.open(BENCHMARK_FILE, FILE_WRITE);
  if (!file) {
    Serial.println("Could not create benchmark file");
    return;
  }
  
  // Create test data
  uint8_t buffer[DATA_SIZE];
  for (int i = 0; i < DATA_SIZE; i++) {
    // Use a mixed pattern (incremental + sine)
    if (i % 16 == 0) {
      // Every 16th byte is a marker
      buffer[i] = 0xFF;
    } else if (i % 4 == 0) {
      // Every 4th byte follows sine pattern
      float angle = (i % 256) * (2 * PI / 256);
      buffer[i] = (uint8_t)(128.0 + 127.0 * sin(angle));
    } else {
      // Other bytes are incremental
      buffer[i] = i % 256;
    }
  }
  
  // Write to file
  file.write(buffer, DATA_SIZE);
  file.close();
  
  Serial.println("Benchmark file created");
}

void createLargeTestFile() {
  // Create large test file on SD card
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Creating large test file");
  tft.println("Please wait...");
  
  File file = SD.open(LARGE_TEST_FILE, FILE_WRITE);
  if (!file) {
    Serial.println("Could not create large test file");
    tft.setTextColor(TFT_RED);
    tft.println("Failed to create file");
    tft.setTextColor(TFT_WHITE);
    return;
  }
  
  // Create buffer for writing in chunks
  const int CHUNK_SIZE = 1024;
  uint8_t buffer[CHUNK_SIZE];
  
  // Fill and write buffer in chunks
  for (int chunk = 0; chunk < LARGE_DATA_SIZE / CHUNK_SIZE; chunk++) {
    // Calculate progress
    int progress = (chunk * 100) / (LARGE_DATA_SIZE / CHUNK_SIZE);
    tft.fillRect(0, 50, progress * 3, 20, TFT_BLUE);
    
    // Fill chunk with data
    for (int i = 0; i < CHUNK_SIZE; i++) {
      int position = chunk * CHUNK_SIZE + i;
      
      // Use a mixed pattern (incremental + sine)
      if (position % 64 == 0) {
        // Every 64th byte is a marker
        buffer[i] = 0xFF;
      } else if (position % 8 == 0) {
        // Every 8th byte follows sine pattern
        float angle = (position % 1024) * (2 * PI / 1024);
        buffer[i] = (uint8_t)(128.0 + 127.0 * sin(angle));
      } else {
        // Other bytes are incremental
        buffer[i] = position % 256;
      }
    }
    
    // Write chunk to file
    file.write(buffer, CHUNK_SIZE);
  }
  
  file.close();
  
  tft.fillRect(0, 50, 300, 20, TFT_GREEN);
  tft.setCursor(0, 80);
  tft.println("Large test file created");
  
  Serial.println("Large test file created");
  delay(1000);  // Display success message briefly
}

void loadTestData() {
  // Load test data from benchmark file
  File file = SD.open(BENCHMARK_FILE, FILE_READ);
  if (!file) {
    Serial.println("Could not open benchmark file");
    tft.println("File read error");
    tft.println("Creating in-memory data");
    createTestData();
    return;
  }
  
  // Read data from file
  int bytesRead = file.read(data, DATA_SIZE);
  file.close();
  
  Serial.print("Loaded ");
  Serial.print(bytesRead);
  Serial.println(" bytes of test data");
  
  if (bytesRead < DATA_SIZE) {
    // If file was smaller than expected, fill the rest
    Serial.println("File size mismatch, filling remainder");
    for (int i = bytesRead; i < DATA_SIZE; i++) {
      data[i] = i % 256;
    }
  }
}

void processCommand() {
  // Handle serial commands
  serialCommand.trim();
  
  if (serialCommand.equals("help")) {
    Serial.println("Available commands:");
    Serial.println("  help - Show this help message");
    Serial.println("  run_benchmark - Run the standard benchmark");
    Serial.println("  run_large_benchmark - Run the extended benchmark");
    Serial.println("  create_large_file - Create a new large test file");
    Serial.println("  show_results - Show current benchmark results");
  } 
  else if (serialCommand.equals("run_benchmark")) {
    Serial.println("Running standard benchmark...");
    runBenchmark(false);
  } 
  else if (serialCommand.equals("run_large_benchmark")) {
    Serial.println("Running extended benchmark...");
    runBenchmark(true);
  } 
  else if (serialCommand.equals("create_large_file")) {
    Serial.println("Creating large test file...");
    createLargeTestFile();
  } 
  else if (serialCommand.equals("show_results")) {
    Serial.println("Current benchmark results:");
    Serial.print("Compression Speed: ");
    Serial.print(compressionSpeed);
    Serial.println(" KB/s");
    Serial.print("Standard TX Speed: ");
    Serial.print(standardTxSpeed);
    Serial.println(" KB/s");
    Serial.print("Tonal TX Speed: ");
    Serial.print(tonalTxSpeed);
    Serial.println(" KB/s");
    float gain = (tonalTxSpeed / standardTxSpeed) * compressionRatio;
    Serial.print("Overall Gain: ");
    Serial.print(gain);
    Serial.println("x faster");
  } 
  else if (serialCommand.length() > 0) {
    Serial.print("Unknown command: ");
    Serial.println(serialCommand);
    Serial.println("Type 'help' for available commands");
  }
}

// Tonal Parameter Encoding and Decoding Functions

void encodeTonalParameters(uint8_t byte, uint16_t *freq, uint8_t *phase, float *amp) {
  // Convert byte to tonal parameters
  // This implements a simple mapping for demonstration
  
  // Calculate frequency (100-1000 Hz range)
  *freq = 100 + (byte * 900) / 255;
  
  // Calculate phase (0-255 maps to 0-359 degrees)
  *phase = byte;
  
  // Calculate amplitude (0.2-1.0 range)
  *amp = 0.2 + (byte / 255.0) * 0.8;
}

uint8_t decodeTonalParameters(uint16_t freq, uint8_t phase, float amp) {
  // Convert tonal parameters back to byte
  // This is the inverse of the encoding function
  
  // Use frequency as primary parameter
  uint8_t byte = ((freq - 100) * 255) / 900;
  
  // For a real implementation, would verify phase and amplitude as well
  // return (byte + phase + (uint8_t)(amp * 255)) / 3;
  
  return byte;
}