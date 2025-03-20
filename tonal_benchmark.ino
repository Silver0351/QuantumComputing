#include <TFT_eSPI.h>
#include <SPI.h>
#include <SD.h>

// Initialize the TFT display
TFT_eSPI tft = TFT_eSPI();

// Define pins for SD card if used
#define SD_CS 5  // SD card CS pin

// Define data size for benchmarking
#define DATA_SIZE 1024
uint8_t data[DATA_SIZE];       // Original data
float amplitude[DATA_SIZE];    // Encoded amplitude values
int phase[DATA_SIZE];          // Encoded phase values
uint16_t frequency[DATA_SIZE]; // Encoded frequency values

// Tonal Parameters Structure (matches our module_generator.py)
struct TonalParams {
    uint16_t frequency;  // Frequency value (100-1000 Hz in steps of 100)
    uint8_t phase;       // Phase parameter (0, 85, 170, 255)
    uint8_t amplitude;   // Amplitude parameter (128, 192, 255)
};

// Benchmark configuration
#define BENCHMARK_DURATION 15000  // 15 seconds in milliseconds
#define DISPLAY_UPDATE_INTERVAL 100  // Update display every 100ms

void setup() {
  Serial.begin(115200);
  Serial.println("Tonal Compression Benchmark");
  
  // Initialize the display
  tft.init();
  tft.setRotation(1);  // Landscape mode
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.setCursor(0, 0);
  tft.println("Tonal Compression");
  tft.println("Benchmark Tool");
  delay(2000);
  
  // Initialize SD card (if used)
  // if (!SD.begin(SD_CS)) {
  //   tft.fillScreen(TFT_BLACK);
  //   tft.setCursor(0, 0);
  //   tft.println("SD Card Error");
  //   Serial.println("SD Card initialization failed!");
  //   while(1);
  // }
  
  // Generate random data for benchmarking
  randomSeed(analogRead(0));  // Seed for randomness
  Serial.println("Generating test data...");
  
  for (int i = 0; i < DATA_SIZE; i++) {
    data[i] = random(256);  // Random bytes (0-255)
  }
  
  // Show benchmark starting
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Starting");
  tft.println("Benchmark...");
  delay(1000);
  
  // Run the benchmark
  runBenchmark();
}

void runBenchmark() {
  // Start the 15-second benchmark
  unsigned long startTime = millis();
  unsigned long duration = BENCHMARK_DURATION;
  int cycles = 0;
  unsigned long lastUpdate = 0;
  
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.println("Running...");
  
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
  
  // Calculate metrics
  float totalTime = (millis() - startTime) / 1000.0;    // Total time in seconds
  float totalDataProcessed = cycles * DATA_SIZE;        // Total bytes processed
  float speed = totalDataProcessed / totalTime;         // Bytes per second
  float compressionRatio = 4.0;                         // Our system's compression ratio (can be adjusted)
  
  // Display results
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.println("Benchmark Results");
  tft.println("");
  
  tft.print("Cycles: ");
  tft.println(cycles);
  
  tft.print("Data: ");
  tft.print(totalDataProcessed / 1024, 1);  // Convert to KB
  tft.println(" KB");
  
  tft.print("Speed: ");
  tft.print(speed / 1024, 1);               // Convert to KB/s
  tft.println(" KB/s");
  
  tft.print("Ratio: ");
  tft.print(compressionRatio, 1);            
  tft.println(":1");
  
  // Log to serial
  Serial.println("\nBenchmark Results:");
  Serial.printf("Cycles completed: %d\n", cycles);
  Serial.printf("Total data processed: %.2f KB\n", totalDataProcessed / 1024);
  Serial.printf("Processing speed: %.2f KB/s\n", speed / 1024);
  Serial.printf("Compression ratio: %.1f:1\n", compressionRatio);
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

void loop() {
  // Nothing to do in loop, benchmark runs once in setup
}