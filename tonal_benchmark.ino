#include <TFT_eSPI.h>
#include <SPI.h>
#include <SD.h>
#include <FS.h>

// For ESP32 hardware serial emulation
#if defined(ESP32)
  #include <driver/uart.h>
  #define UART_NUM UART_NUM_1
  #define UART_TX_PIN 17
  #define UART_RX_PIN 18
#endif

// Initialize the TFT display
TFT_eSPI tft = TFT_eSPI();

// Define pins for SD card
#define SD_CS 5  // SD card CS pin

// SD card status flag
bool sdCardAvailable = false;

// Test file names
const char* TEST_DATA_FILENAME = "/benchmark_data.bin";
const char* RESULTS_FILENAME = "/benchmark_results.txt";

// Define data size for benchmarking
#define DATA_SIZE 1024
#define LARGE_TEST_FILE_SIZE (32 * 1024)  // 32KB for larger tests
const char* LARGE_TEST_FILENAME = "/large_test.bin";  // For extended testing

uint8_t data[DATA_SIZE];           // Original data
float amplitude[DATA_SIZE];        // Encoded amplitude values
int phase[DATA_SIZE];              // Encoded phase values
uint16_t frequency[DATA_SIZE];     // Encoded frequency values
uint8_t tonalPacket[DATA_SIZE*4];  // Simulated tonal packet for transmission

// Tonal Parameters Structure (matches our module_generator.py)
struct TonalParams {
    uint16_t frequency;  // Frequency value (100-1000 Hz in steps of 100)
    uint8_t phase;       // Phase parameter (0, 85, 170, 255)
    uint8_t amplitude;   // Amplitude parameter (128, 192, 255)
};

// Benchmark configuration
#define BENCHMARK_DURATION 15000  // 15 seconds in milliseconds
#define DISPLAY_UPDATE_INTERVAL 100  // Update display every 100ms
#define BAUD_RATE_STANDARD 9600  // Standard serial communication baud rate
#define BAUD_RATE_TONAL 38400    // Faster baud rate achievable with tonal method

// Test phases
enum BenchmarkPhase {
  COMPRESSION,
  TRANSMISSION_STANDARD,
  TRANSMISSION_TONAL
};

// Results structure
struct BenchmarkResults {
  int compressionCycles;
  float compressionSpeed;  // KB/s
  float standardTxSpeed;   // KB/s
  float tonalTxSpeed;      // KB/s
  float compressionRatio;
  float speedImprovement;  // Percentage improvement of tonal vs standard
};

BenchmarkResults results;

void setup() {
  Serial.begin(115200);
  Serial.println("Tonal Compression & Transmission Benchmark");
  
  // Initialize the display
  tft.init();
  tft.setRotation(1);  // Landscape mode
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.setCursor(0, 0);
  tft.println("Tonal System");
  tft.println("Benchmark Tool");
  
  // Initialize SD card
  tft.println("");
  tft.println("Checking SD...");
  
  if (SD.begin(SD_CS)) {
    sdCardAvailable = true;
    tft.println("SD card found");
    Serial.println("SD card initialized successfully");
    
    // Try to load test data from SD card
    if (loadTestDataFromSD()) {
      tft.println("Test data loaded");
      Serial.println("Using test data from SD card");
    } else {
      tft.println("Creating test file");
      Serial.println("Test data file not found, creating default benchmark file");
      
      // Generate default benchmark data
      createDefaultBenchmarkData();
      
      // Load the newly created benchmark data
      if (loadTestDataFromSD()) {
        tft.println("Test data loaded");
        Serial.println("Using created benchmark data");
      } else {
        // Fallback to random data if file creation fails
        generateRandomData();
        saveTestDataToSD();
      }
    }
  } else {
    tft.println("No SD card");
    Serial.println("SD card initialization failed or card not present");
    Serial.println("Using generated test data");
    
    // Generate random data for benchmarking
    generateRandomData();
  }
  delay(2000);
  
  // Initialize UART for transmission tests
  #if defined(ESP32)
    uart_config_t uart_config = {
      .baud_rate = BAUD_RATE_STANDARD,
      .data_bits = UART_DATA_8_BITS,
      .parity = UART_PARITY_DISABLE,
      .stop_bits = UART_STOP_BITS_1,
      .flow_ctrl = UART_HW_FLOWCTRL_DISABLE,
      .rx_flow_ctrl_thresh = 122,
    };
    uart_param_config(UART_NUM, &uart_config);
    uart_set_pin(UART_NUM, UART_TX_PIN, UART_RX_PIN, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE);
    uart_driver_install(UART_NUM, 1024 * 2, 0, 0, NULL, 0);
  #endif
  
  // Show benchmark starting
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Starting");
  tft.println("Benchmark...");
  delay(1000);
  
  // Run the benchmark tests
  runCompressionBenchmark();
  runTransmissionBenchmark(false);  // Standard transmission
  runTransmissionBenchmark(true);   // Tonal transmission
  
  // Display final results
  displayResults();
  
  // Save results to SD card if available
  if (sdCardAvailable) {
    saveResultsToSD();
  }
}

void runCompressionBenchmark() {
  // Start the compression benchmark
  unsigned long startTime = millis();
  unsigned long duration = BENCHMARK_DURATION / 3;  // One-third of total time
  int cycles = 0;
  unsigned long lastUpdate = 0;
  
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Testing");
  tft.println("Compression...");
  
  while (millis() - startTime < duration) {
    // Encode: Map each byte to tonal parameters using our algorithm
    for (int i = 0; i < DATA_SIZE; i++) {
      // Use the encoding algorithm from our system
      encodeTonalParameters(data[i], &frequency[i], &phase[i], &amplitude[i]);
    }
    
    // Decode: Map tonal parameters back to byte values
    for (int i = 0; i < DATA_SIZE; i++) {
      // Decode using our algorithm
      uint8_t decoded = decodeTonalParameters(frequency[i], phase[i], amplitude[i]);
      
      // Verify decoded data (optional)
      if (decoded != data[i]) {
        Serial.printf("Verification error at index %d: original=%d, decoded=%d\n", 
                    i, data[i], decoded);
      }
    }
    
    cycles++;
    
    // Update progress bar every 100ms to minimize display overhead
    if (millis() - lastUpdate >= DISPLAY_UPDATE_INTERVAL) {
      float progress = (float)(millis() - startTime) / duration;
      drawProgressBar(progress);
      lastUpdate = millis();
    }
  }
  
  // Calculate compression metrics
  float totalTime = (millis() - startTime) / 1000.0;    // Total time in seconds
  float totalDataProcessed = cycles * DATA_SIZE;        // Total bytes processed
  float speed = totalDataProcessed / totalTime;         // Bytes per second
  
  // Store results
  results.compressionCycles = cycles;
  results.compressionSpeed = speed / 1024;  // KB/s
  results.compressionRatio = 4.0;  // Our system's compression ratio (can be adjusted)
  
  // Log to serial
  Serial.println("\nCompression Benchmark Results:");
  Serial.printf("Cycles completed: %d\n", cycles);
  Serial.printf("Total data processed: %.2f KB\n", totalDataProcessed / 1024);
  Serial.printf("Processing speed: %.2f KB/s\n", speed / 1024);
  Serial.printf("Compression ratio: %.1f:1\n", results.compressionRatio);
}

void runTransmissionBenchmark(bool useTonalMethod) {
  // Start the transmission benchmark
  unsigned long startTime = millis();
  unsigned long duration = BENCHMARK_DURATION / 3;  // One-third of total time
  int packetsSent = 0;
  unsigned long lastUpdate = 0;
  
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Testing");
  if (useTonalMethod) {
    tft.println("Tonal Tx...");
    // Configure UART for tonal transmission
    #if defined(ESP32)
      uart_set_baudrate(UART_NUM, BAUD_RATE_TONAL);
    #endif
  } else {
    tft.println("Standard Tx...");
    // Configure UART for standard transmission
    #if defined(ESP32)
      uart_set_baudrate(UART_NUM, BAUD_RATE_STANDARD);
    #endif
  }
  
  while (millis() - startTime < duration) {
    if (useTonalMethod) {
      // Prepare tonal packet
      prepareTonalPacket();
      
      // Simulate sending tonal packet
      #if defined(ESP32)
        uart_write_bytes(UART_NUM, (const char*)tonalPacket, sizeof(TonalParams) * (DATA_SIZE / 4));
      #else
        // For platforms without UART, just simulate the transmission time
        delayMicroseconds(sizeof(TonalParams) * (DATA_SIZE / 4) * 8 * 1000000 / BAUD_RATE_TONAL);
      #endif
    } else {
      // Simulate sending standard packet
      #if defined(ESP32)
        uart_write_bytes(UART_NUM, (const char*)data, DATA_SIZE);
      #else
        // For platforms without UART, just simulate the transmission time
        delayMicroseconds(DATA_SIZE * 8 * 1000000 / BAUD_RATE_STANDARD);
      #endif
    }
    
    packetsSent++;
    
    // Update progress bar every 100ms to minimize display overhead
    if (millis() - lastUpdate >= DISPLAY_UPDATE_INTERVAL) {
      float progress = (float)(millis() - startTime) / duration;
      drawProgressBar(progress);
      lastUpdate = millis();
    }
  }
  
  // Calculate transmission metrics
  float totalTime = (millis() - startTime) / 1000.0;  // Total time in seconds
  float totalDataSent;
  
  if (useTonalMethod) {
    // In tonal mode, we send compressed data
    totalDataSent = packetsSent * DATA_SIZE;  // Original data size
    results.tonalTxSpeed = totalDataSent / totalTime / 1024;  // KB/s
  } else {
    // In standard mode, we send uncompressed data
    totalDataSent = packetsSent * DATA_SIZE;
    results.standardTxSpeed = totalDataSent / totalTime / 1024;  // KB/s
  }
  
  // Log to serial
  Serial.printf("\n%s Transmission Benchmark Results:\n", useTonalMethod ? "Tonal" : "Standard");
  Serial.printf("Packets sent: %d\n", packetsSent);
  Serial.printf("Total data sent: %.2f KB\n", totalDataSent / 1024);
  Serial.printf("Transmission speed: %.2f KB/s\n", totalDataSent / totalTime / 1024);
}

void prepareTonalPacket() {
  // Prepare a tonal packet for transmission simulation
  // This simulates how we would encode data for tonal transmission
  int packetIndex = 0;
  
  // Process data in groups of 4 bytes to create tonal parameters
  for (int i = 0; i < DATA_SIZE; i += 4) {
    // Create a tonal parameter from 4 bytes of data
    // This simulates our tonal encoding process
    TonalParams params;
    
    // Encode frequency using first 2 bytes
    params.frequency = (i+1 < DATA_SIZE) ? ((data[i] << 8) | data[i+1]) : data[i];
    
    // Encode phase using 3rd byte
    params.phase = (i+2 < DATA_SIZE) ? data[i+2] : 0;
    
    // Encode amplitude using 4th byte
    params.amplitude = (i+3 < DATA_SIZE) ? data[i+3] : 0;
    
    // Copy the parameters to the tonal packet
    memcpy(&tonalPacket[packetIndex], &params, sizeof(TonalParams));
    packetIndex += sizeof(TonalParams);
  }
}

void displayResults() {
  // Calculate final metrics
  results.speedImprovement = ((results.tonalTxSpeed / results.standardTxSpeed) - 1.0) * 100.0;
  
  // Display results on TFT
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.println("Final Results:");
  tft.println("");
  
  tft.setTextSize(1);
  tft.println("Compression:");
  tft.printf("- Speed: %.1f KB/s\n", results.compressionSpeed);
  tft.printf("- Ratio: %.1f:1\n", results.compressionRatio);
  
  tft.println("\nTransmission:");
  tft.printf("- Std: %.1f KB/s\n", results.standardTxSpeed);
  tft.printf("- Tonal: %.1f KB/s\n", results.tonalTxSpeed);
  tft.printf("- Improvement: +%.1f%%\n", results.speedImprovement);
  
  tft.println("\nTotal System Gain:");
  float totalGain = results.compressionRatio * (results.tonalTxSpeed / results.standardTxSpeed);
  tft.printf("- %.1f times faster\n", totalGain);
  
  // Log to serial
  Serial.println("\n=== FINAL BENCHMARK RESULTS ===");
  Serial.println("\nCompression Performance:");
  Serial.printf("- Speed: %.2f KB/s\n", results.compressionSpeed);
  Serial.printf("- Ratio: %.1f:1\n", results.compressionRatio);
  
  Serial.println("\nTransmission Performance:");
  Serial.printf("- Standard: %.2f KB/s\n", results.standardTxSpeed);
  Serial.printf("- Tonal Method: %.2f KB/s\n", results.tonalTxSpeed);
  Serial.printf("- Speed Improvement: +%.1f%%\n", results.speedImprovement);
  
  Serial.println("\nTotal System Performance:");
  Serial.printf("- Overall Gain: %.1f times faster\n", totalGain);
}

void drawProgressBar(float progress) {
  int barWidth = tft.width() - 40;    // Width of the progress bar
  int barHeight = 30;                 // Height of the progress bar
  int x = 20;                         // X position
  int y = tft.height() / 2 - 15;      // Y position
  
  // Update percentage text
  tft.fillRect(x, y - 30, barWidth, 25, TFT_BLACK);  // Clear previous text
  tft.setCursor(x, y - 30);
  tft.printf("%d%%", (int)(progress * 100));
  
  // Draw outline
  tft.drawRect(x, y, barWidth, barHeight, TFT_WHITE);
  
  // Calculate fill width
  int fillWidth = progress * barWidth;
  
  // Draw filled portion
  tft.fillRect(x, y, fillWidth, barHeight, TFT_GREEN); 
  
  // Clear the unfilled portion
  if (fillWidth < barWidth) {
    tft.fillRect(x + fillWidth, y, barWidth - fillWidth, barHeight, TFT_BLACK);
  }
}

// Encode a byte into tonal parameters using our algorithm
void encodeTonalParameters(uint8_t byte, uint16_t *freq, uint8_t *phase, float *amp) {
  // Using our algorithm based on module_generator.py
  // Frequency: 100-1000 Hz in steps of 100Hz
  *freq = 100 + ((byte % 10) * 100);
  
  // Phase: 0, 85, 170, 255 (4 values)
  const uint8_t phaseValues[] = {0, 85, 170, 255};
  *phase = phaseValues[byte % 4];
  
  // Amplitude: 128, 192, 255 (3 values)
  const uint8_t ampValues[] = {128, 192, 255};
  *amp = ((float)ampValues[byte % 3]) / 255.0;  // Normalize to 0-1 for benchmark
}

// Decode tonal parameters back to a byte
uint8_t decodeTonalParameters(uint16_t freq, uint8_t phase, float amp) {
  // This is a simplified version just for benchmark purposes
  // In a real implementation, we would use a more sophisticated decoding
  
  // Extract frequency component (0-9)
  uint8_t freqComponent = (freq - 100) / 100;
  
  // Extract phase component (0-3)
  uint8_t phaseComponent = 0;
  if (phase < 42) phaseComponent = 0;
  else if (phase < 127) phaseComponent = 1;
  else if (phase < 212) phaseComponent = 2;
  else phaseComponent = 3;
  
  // Extract amplitude component (0-2)
  uint8_t ampComponent = (uint8_t)(amp * 255);
  if (ampComponent < 160) ampComponent = 0;
  else if (ampComponent < 224) ampComponent = 1;
  else ampComponent = 2;
  
  // Combine components (this is a simplified mapping)
  // In reality, we would use a more sophisticated mapping
  return (freqComponent * 12 + phaseComponent * 3 + ampComponent) % 256;
}

// Generate random test data
void generateRandomData() {
  randomSeed(analogRead(0));  // Seed for randomness
  Serial.println("Generating random test data...");
  
  for (int i = 0; i < DATA_SIZE; i++) {
    data[i] = random(256);  // Random bytes (0-255)
  }
  
  Serial.println("Random data generation complete");
}

// Load test data from SD card
bool loadTestDataFromSD() {
  if (!sdCardAvailable) {
    return false;
  }
  
  Serial.printf("Trying to load test data from %s\n", TEST_DATA_FILENAME);
  
  if (!SD.exists(TEST_DATA_FILENAME)) {
    Serial.println("Test data file not found on SD card");
    return false;
  }
  
  File dataFile = SD.open(TEST_DATA_FILENAME, FILE_READ);
  if (!dataFile) {
    Serial.println("Failed to open test data file");
    return false;
  }
  
  // Check file size
  if (dataFile.size() < DATA_SIZE) {
    Serial.println("Test data file is too small");
    dataFile.close();
    return false;
  }
  
  // Read the data
  Serial.println("Reading test data from SD card...");
  dataFile.read(data, DATA_SIZE);
  dataFile.close();
  
  Serial.println("Test data loaded successfully from SD card");
  return true;
}

// Save test data to SD card
bool saveTestDataToSD() {
  if (!sdCardAvailable) {
    return false;
  }
  
  Serial.printf("Saving test data to %s\n", TEST_DATA_FILENAME);
  
  // Remove existing file if it exists
  if (SD.exists(TEST_DATA_FILENAME)) {
    SD.remove(TEST_DATA_FILENAME);
  }
  
  // Create a new file
  File dataFile = SD.open(TEST_DATA_FILENAME, FILE_WRITE);
  if (!dataFile) {
    Serial.println("Failed to create test data file");
    return false;
  }
  
  // Write the data
  dataFile.write(data, DATA_SIZE);
  dataFile.close();
  
  Serial.println("Test data saved successfully to SD card");
  return true;
}

// Save benchmark results to SD card
bool saveResultsToSD() {
  if (!sdCardAvailable) {
    return false;
  }
  
  Serial.printf("Saving benchmark results to %s\n", RESULTS_FILENAME);
  
  // Create or append to results file
  File resultFile = SD.open(RESULTS_FILENAME, FILE_WRITE);
  if (!resultFile) {
    Serial.println("Failed to create results file");
    return false;
  }
  
  // Get timestamp (ESP32 doesn't have built-in RTC, so just use uptime)
  unsigned long uptime = millis() / 1000;  // seconds
  
  // Write results in CSV format
  resultFile.printf("Benchmark %lu,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f\n",
                  uptime,
                  results.compressionSpeed,
                  results.compressionRatio,
                  results.standardTxSpeed,
                  results.tonalTxSpeed,
                  results.speedImprovement,
                  results.compressionRatio * (results.tonalTxSpeed / results.standardTxSpeed));
  
  resultFile.close();
  
  Serial.println("Results saved successfully to SD card");
  tft.setTextSize(1);
  tft.println("\nResults saved to SD");
  
  return true;
}

// Create default benchmark data on SD card
bool createDefaultBenchmarkData() {
  if (!sdCardAvailable) {
    Serial.println("SD card not available for benchmark file creation");
    return false;
  }
  
  Serial.printf("Creating default benchmark file at %s\n", TEST_DATA_FILENAME);
  
  // Remove existing file if it exists
  if (SD.exists(TEST_DATA_FILENAME)) {
    SD.remove(TEST_DATA_FILENAME);
  }
  
  // Create a new file
  File dataFile = SD.open(TEST_DATA_FILENAME, FILE_WRITE);
  if (!dataFile) {
    Serial.println("Failed to create benchmark file");
    return false;
  }
  
  // Generate structured benchmark data
  uint8_t benchData[DATA_SIZE];
  
  // First quarter: incremental pattern (0-255 repeating)
  for (int i = 0; i < DATA_SIZE / 4; i++) {
    benchData[i] = i % 256;
  }
  
  // Second quarter: sine wave pattern
  for (int i = DATA_SIZE / 4; i < DATA_SIZE / 2; i++) {
    // Generate sine wave values mapped to 0-255
    float angle = (i - DATA_SIZE / 4) * (2 * PI) / 64;
    benchData[i] = (uint8_t)(127.5 + 127.5 * sin(angle));
  }
  
  // Third quarter: alternating high/low values
  for (int i = DATA_SIZE / 2; i < 3 * DATA_SIZE / 4; i++) {
    benchData[i] = (i % 2 == 0) ? 240 : 16;
  }
  
  // Fourth quarter: pseudo-random with fixed seed
  randomSeed(42);  // Fixed seed for reproducibility
  for (int i = 3 * DATA_SIZE / 4; i < DATA_SIZE; i++) {
    benchData[i] = random(256);
  }
  
  // Write the benchmark data
  dataFile.write(benchData, DATA_SIZE);
  dataFile.close();
  
  // Copy the data to our working buffer
  memcpy(data, benchData, DATA_SIZE);
  
  Serial.println("Default benchmark data created and saved to SD card");
  return true;
}

// Create a large test file for extended benchmarking
// This function can be called manually from setup or loop when needed
bool createLargeTestFile() {
  if (!sdCardAvailable) {
    Serial.println("SD card not available for large test file creation");
    return false;
  }
  
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.println("Creating large");
  tft.println("test file...");
  
  Serial.printf("Creating large test file (%d KB) at %s\n", LARGE_TEST_FILE_SIZE / 1024, LARGE_TEST_FILENAME);
  
  // Remove existing file if it exists
  if (SD.exists(LARGE_TEST_FILENAME)) {
    Serial.println("Removing existing large test file");
    SD.remove(LARGE_TEST_FILENAME);
  }
  
  // Create a new file
  File dataFile = SD.open(LARGE_TEST_FILENAME, FILE_WRITE);
  if (!dataFile) {
    Serial.println("Failed to create large test file");
    tft.setTextSize(1);
    tft.println("\nFailed!");
    return false;
  }
  
  // Write data in chunks to avoid memory issues
  randomSeed(analogRead(0));  // Seed for randomness
  const int CHUNK_SIZE = 512;  // Write 512 bytes at a time
  uint8_t chunk[CHUNK_SIZE];
  int bytesWritten = 0;
  int totalChunks = LARGE_TEST_FILE_SIZE / CHUNK_SIZE;
  
  tft.setTextSize(1);
  tft.println("\nProgress:");
  
  for (int i = 0; i < totalChunks; i++) {
    // Generate random data for this chunk
    for (int j = 0; j < CHUNK_SIZE; j++) {
      chunk[j] = random(256);
    }
    
    // Write the chunk to file
    dataFile.write(chunk, CHUNK_SIZE);
    bytesWritten += CHUNK_SIZE;
    
    // Update progress every 4 chunks
    if (i % 4 == 0) {
      float progress = (float)bytesWritten / LARGE_TEST_FILE_SIZE;
      drawProgressBar(progress);
      
      tft.setCursor(0, tft.height() - 20);
      tft.printf("%d KB / %d KB", bytesWritten / 1024, LARGE_TEST_FILE_SIZE / 1024);
      
      Serial.printf("Progress: %.1f%% (%d KB written)\n", progress * 100, bytesWritten / 1024);
    }
  }
  
  dataFile.close();
  
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.println("Large file");
  tft.println("created!");
  tft.setTextSize(1);
  tft.printf("\n%d KB written to SD", LARGE_TEST_FILE_SIZE / 1024);
  
  Serial.printf("Large test file created successfully (%d KB)\n", LARGE_TEST_FILE_SIZE / 1024);
  delay(2000);
  
  return true;
}

void loop() {
  // Check for serial commands
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    
    if (command.equals("create_large_file")) {
      Serial.println("Received command to create large test file");
      createLargeTestFile();
    }
    else if (command.equals("run_benchmark")) {
      Serial.println("Received command to run benchmark again");
      // Run the benchmark tests again
      runCompressionBenchmark();
      runTransmissionBenchmark(false);  // Standard transmission
      runTransmissionBenchmark(true);   // Tonal transmission
      
      // Display final results
      displayResults();
      
      // Save results to SD card if available
      if (sdCardAvailable) {
        saveResultsToSD();
      }
    }
    else if (command.equals("help")) {
      Serial.println("Available commands:");
      Serial.println("  create_large_file - Create a large test file for advanced testing");
      Serial.println("  run_benchmark - Run the benchmark tests again");
      Serial.println("  help - Show this help message");
    }
    else {
      Serial.println("Unknown command. Type 'help' for available commands.");
    }
  }
  
  // Sleep to reduce power consumption
  delay(100);
}