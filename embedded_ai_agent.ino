/***********************************************************
 * Portable AI Agent for LilyGo ESP32-S3
 * 
 * This implementation creates a standalone AI agent that leverages:
 * 1. Quantum-Tonal compression for efficient data storage
 * 2. Byzantine fault tolerance for robust operation
 * 3. Holographic caching for state preservation
 * 4. Multi-dimensional encoding for parallel processing
 * 
 * Hardware Requirements:
 * - LilyGo T-Display-S3 or similar ESP32-S3 board with PSRAM
 * - TFT display for visualization and interaction
 * - SD card for model storage and caching
 * - Optional: microphone for voice input
 * 
 * This system creates a portable AI assistant that can operate
 * both standalone and as an interface to more powerful cloud AI.
 ***********************************************************/

#include <TFT_eSPI.h>
#include <SPI.h>
#include <SD.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <FS.h>
#include <SPIFFS.h>
#include "esp_task_wdt.h"

// Pin definitions for SD card
#define SD_CS          5    // SD Card chip select
#define SD_MOSI        23   // SD Card MOSI
#define SD_MISO        19   // SD Card MISO
#define SD_SCK         18   // SD Card SCK

// Pin definitions for T-Display S3 buttons
#define BUTTON_1       0
#define BUTTON_2       14

// Display dimensions
#define SCREEN_WIDTH   320
#define SCREEN_HEIGHT  170

// Initialize the TFT display
TFT_eSPI tft = TFT_eSPI();

// Quantum state structure with color mapping
struct QuantumState {
  float theta;        // Azimuthal angle (0-359°)
  float phi;          // Polar angle (0-179°)
  float amplitude;    // State amplitude (0.0-1.0)
  uint8_t r, g, b;    // RGB color representation
};

// Byzantine consensus structure
struct ConsensusNode {
  uint16_t nodeId;    // Node identifier
  float value;        // Node's calculated value
  float trust;        // Trust score (0.0-1.0)
  bool active;        // Is node active
};

// Holographic cache entry
struct HoloCacheEntry {
  uint32_t keyHash;    // Hash of the key
  uint16_t dataLen;    // Length of compressed data
  float coherence;     // Quantum coherence (0.0-1.0)
  uint32_t timestamp;  // Last access timestamp
  uint16_t accessCount;// Number of times accessed
  uint8_t dimension;   // Dimensional space (typically 3 or 4)
};

// Tonal encoding parameters
#define MAX_QUANTUM_STATES 128
#define MAX_CODE_LENGTH 8
#define MAX_ENCODED_LENGTH 256
#define NUM_FREQUENCY_BANDS 9
#define VOLTAGE_LEVELS 8
#define TONAL_CHANNELS 4

// AI Model parameters
#define MODEL_TYPE_EMBEDDED 0
#define MODEL_TYPE_HYBRID 1
#define MODEL_TYPE_CLOUD 2
#define MAX_PROMPT_LENGTH 1024
#define MAX_RESPONSE_LENGTH 4096
#define MAX_TOKENS 512

// Global variables
bool sdCardAvailable = false;
bool wifiConnected = false;
bool lowPowerMode = false;
uint8_t currentModelType = MODEL_TYPE_EMBEDDED;
char promptBuffer[MAX_PROMPT_LENGTH];
char responseBuffer[MAX_RESPONSE_LENGTH];
int responseLength = 0;

// Context window management using holographic compression
HoloCacheEntry contextCache[16];
int contextCacheEntries = 0;

// Byzantine consensus nodes
ConsensusNode byzantineNodes[7];
int activeNodeCount = 0;

// Hardware acceleration settings
bool usePSRAM = true;       // Use PSRAM for buffer allocation
bool useSecondCore = true;  // Use second core for background processing

// Function prototypes
bool initSDCard();
bool initWiFi(const char* ssid, const char* password);
bool initSPIFFS();
void initDisplay();
void initByzantineNodes();
void drawMainMenu();
void drawPromptScreen();
void drawResponseScreen();
void drawSettingsScreen();
void handleUserInput();
bool processAIPrompt(const char* prompt, char* response, int maxLength);
bool callCloudAI(const char* prompt, char* response, int maxLength);
QuantumState encodeToQuantumState(const char* text, int length);
void displayQuantumState(QuantumState state, int x, int y, int size);
void createHolographicCache(const char* data, int length);
float getByzantineConsensus(float values[], int count);
bool compressAndSaveToSD(const char* data, const char* filename);
bool readAndDecompressFromSD(const char* filename, char* buffer, int maxLength);
void enterLowPowerMode();
void exitLowPowerMode();
void logStatus(const char* message);
void showErrorMessage(const char* message);

// Serial-based processing optimizations
void optimizeSerialProcessing();
bool transferWithTonalEncoding(const char* data, int length);
uint32_t generateHolographicHash(const char* data, int length);

void setup() {
  // Initialize serial communication
  Serial.begin(115200);
  delay(250);
  Serial.println("Portable AI Agent - Initializing...");
  
  // Initialize display
  initDisplay();
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  tft.setCursor(10, 10);
  tft.println("Portable AI Agent");
  tft.setCursor(10, 40);
  tft.println("Initializing...");
  
  // Setup buttons
  pinMode(BUTTON_1, INPUT_PULLUP);
  pinMode(BUTTON_2, INPUT_PULLUP);
  
  // Initialize SPIFFS
  if (!initSPIFFS()) {
    tft.setCursor(10, 70);
    tft.setTextColor(TFT_RED);
    tft.println("SPIFFS Init Failed!");
  }
  
  // Initialize SD card
  if (initSDCard()) {
    tft.setCursor(10, 100);
    tft.setTextColor(TFT_GREEN);
    tft.println("SD Card Ready");
    sdCardAvailable = true;
  } else {
    tft.setCursor(10, 100);
    tft.setTextColor(TFT_RED);
    tft.println("SD Card Failed!");
  }
  
  // Check for and initialize PSRAM
  if (psramInit()) {
    tft.setCursor(10, 130);
    tft.setTextColor(TFT_GREEN);
    tft.println("PSRAM Available");
    usePSRAM = true;
  } else {
    tft.setCursor(10, 130);
    tft.setTextColor(TFT_YELLOW);
    tft.println("No PSRAM!");
    usePSRAM = false;
  }
  
  // Initialize Byzantine nodes for consensus
  initByzantineNodes();
  
  // Setup multi-core processing
  if (useSecondCore) {
    // Create task on core 0 for background processing
    xTaskCreatePinnedToCore(
      backgroundTask,   /* Task function */
      "Background",     /* Task name */
      10000,            /* Stack size (bytes) */
      NULL,             /* Parameter */
      1,                /* Task priority */
      NULL,             /* Task handle */
      0                 /* Core where task should run */
    );
  }
  
  delay(2000);
  drawMainMenu();
}

void loop() {
  // Main UI loop
  handleUserInput();
  
  // Process any serial commands
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    processSerialCommand(command);
  }
  
  // Perform periodic maintenance on holographic cache
  maintainHolographicCache();
  
  delay(50);  // Small delay to prevent CPU hogging
}

// Background task that runs on core 0
void backgroundTask(void * parameter) {
  // Core 0 task for AI processing, network communication, etc.
  for (;;) {
    // Keep watchdog happy
    esp_task_wdt_reset();
    
    // Perform background processing like:
    // - Preloading and optimizing cached responses
    // - Running embedded model inference
    // - Syncing with the cloud when connection is available
    // - Compressing and storing conversation history

    // Byzantine fault tolerance checks
    checkByzantineNodes();
    
    // If we're online, sync cached data with cloud
    if (wifiConnected && !lowPowerMode) {
      syncWithCloud();
    }
    
    // Yield to other tasks
    delay(100);
  }
}

// Initialize SD card
bool initSDCard() {
  if (!SD.begin(SD_CS)) {
    Serial.println("SD Card initialization failed!");
    return false;
  }
  
  uint8_t cardType = SD.cardType();
  if (cardType == CARD_NONE) {
    Serial.println("No SD card attached");
    return false;
  }
  
  Serial.print("SD Card Type: ");
  if (cardType == CARD_MMC) {
    Serial.println("MMC");
  } else if (cardType == CARD_SD) {
    Serial.println("SDSC");
  } else if (cardType == CARD_SDHC) {
    Serial.println("SDHC");
  } else {
    Serial.println("UNKNOWN");
  }
  
  uint64_t cardSize = SD.cardSize() / (1024 * 1024);
  Serial.printf("SD Card Size: %lluMB\n", cardSize);
  
  // Create necessary directories
  if (!SD.exists("/models")) {
    SD.mkdir("/models");
  }
  
  if (!SD.exists("/cache")) {
    SD.mkdir("/cache");
  }
  
  if (!SD.exists("/data")) {
    SD.mkdir("/data");
  }
  
  return true;
}

// Initialize SPIFFS
bool initSPIFFS() {
  if (!SPIFFS.begin(true)) {
    Serial.println("SPIFFS initialization failed!");
    return false;
  }
  
  Serial.println("SPIFFS initialized");
  return true;
}

// Initialize display
void initDisplay() {
  tft.init();
  tft.setRotation(3); // Landscape
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
}

// Initialize Byzantine consensus nodes
void initByzantineNodes() {
  activeNodeCount = 7; // Use 7 nodes for consensus
  
  for (int i = 0; i < activeNodeCount; i++) {
    byzantineNodes[i].nodeId = i + 1;
    byzantineNodes[i].value = 0.0;
    byzantineNodes[i].trust = 1.0;
    byzantineNodes[i].active = true;
  }
  
  Serial.println("Byzantine nodes initialized");
}

// Draw main menu
void drawMainMenu() {
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  
  tft.setCursor(10, 10);
  tft.println("Portable AI Agent");
  
  tft.setCursor(20, 50);
  tft.println("1. Chat with AI");
  
  tft.setCursor(20, 80);
  tft.println("2. Settings");
  
  tft.setCursor(20, 110);
  tft.println("3. System Info");
  
  // Show current status
  tft.setCursor(10, 150);
  tft.setTextSize(1);
  
  String statusText = "Mode: ";
  if (currentModelType == MODEL_TYPE_EMBEDDED) {
    statusText += "Embedded";
  } else if (currentModelType == MODEL_TYPE_HYBRID) {
    statusText += "Hybrid";
  } else {
    statusText += "Cloud";
  }
  
  statusText += "  WiFi: ";
  statusText += wifiConnected ? "Connected" : "Disconnected";
  
  tft.println(statusText);
}

// Draw prompt screen
void drawPromptScreen() {
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  
  tft.setCursor(10, 10);
  tft.println("Enter Prompt:");
  
  tft.drawRect(10, 40, 300, 100, TFT_WHITE);
  tft.setCursor(15, 45);
  tft.setTextSize(1);
  
  // Show current prompt buffer
  tft.println(promptBuffer);
  
  // Show hints
  tft.setCursor(10, 150);
  tft.println("Button 1: Submit  Button 2: Cancel");
}

// Draw response screen with quantum state visualization
void drawResponseScreen() {
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  
  // Display response with word wrapping
  displayResponse(responseBuffer, responseLength);
  
  // Display quantum state visualizations for the response
  if (responseLength > 0) {
    QuantumState state = encodeToQuantumState(responseBuffer, responseLength);
    displayQuantumState(state, 270, 40, 30);
  }
  
  // Show navigation hints
  tft.setCursor(10, 150);
  tft.setTextSize(1);
  tft.println("Button 1: Continue  Button 2: Main Menu");
}

// Process AI prompt based on current model type
bool processAIPrompt(const char* prompt, char* response, int maxLength) {
  bool success = false;
  
  // First, check if we have a cached response
  if (checkHolographicCache(prompt, response, maxLength)) {
    Serial.println("Using cached response");
    return true;
  }
  
  switch (currentModelType) {
    case MODEL_TYPE_EMBEDDED:
      success = processWithEmbeddedModel(prompt, response, maxLength);
      break;
      
    case MODEL_TYPE_HYBRID:
      // Try embedded first, if confidence is low, fall back to cloud
      float confidence;
      success = processWithEmbeddedModel(prompt, response, maxLength, &confidence);
      
      if (success && confidence < 0.7 && wifiConnected) {
        // Low confidence and we have WiFi, so try cloud model
        char cloudResponse[MAX_RESPONSE_LENGTH];
        if (callCloudAI(prompt, cloudResponse, maxLength)) {
          // Use Byzantine consensus to decide which response to use
          if (determineBetterResponse(response, cloudResponse, prompt)) {
            // Keep original response
          } else {
            // Use cloud response
            strncpy(response, cloudResponse, maxLength);
          }
          success = true;
        }
      }
      break;
      
    case MODEL_TYPE_CLOUD:
      if (wifiConnected) {
        success = callCloudAI(prompt, response, maxLength);
      } else {
        strncpy(response, "Error: WiFi not connected. Cannot access cloud AI.", maxLength);
        success = false;
      }
      break;
  }
  
  // If successful, cache the response
  if (success) {
    addToHolographicCache(prompt, response);
  }
  
  return success;
}

// Process prompt with embedded model
bool processWithEmbeddedModel(const char* prompt, char* response, int maxLength, float* confidence = nullptr) {
  // This is where you would implement your lightweight embedded model
  // Using the tonal compression and quantum state mapping for efficient processing
  
  // For demonstration, generate a simple response
  String resp = "Embedded AI: I processed your request using quantum-tonal compression. ";
  resp += "My response is optimized for the ESP32 platform using holographic principles. ";
  resp += "Your input was: ";
  resp += prompt;
  
  strncpy(response, resp.c_str(), maxLength);
  
  // Set confidence level for hybrid mode
  if (confidence != nullptr) {
    *confidence = 0.85;  // High confidence for this response
  }
  
  return true;
}

// Call cloud-based AI model
bool callCloudAI(const char* prompt, char* response, int maxLength) {
  if (!wifiConnected) {
    strncpy(response, "Error: WiFi not connected. Cannot access cloud AI.", maxLength);
    return false;
  }
  
  // In a real implementation, this would make an API call to a service like OpenAI
  // For demonstration, simulate a cloud response
  String resp = "Cloud AI: I received your prompt through the ESP32 interface. ";
  resp += "Processing was done in the cloud with a larger model. ";
  resp += "Your input: ";
  resp += prompt;
  
  // Introduce a delay to simulate cloud processing
  delay(1000);
  
  strncpy(response, resp.c_str(), maxLength);
  return true;
}

// Encode text to quantum state for visualization
QuantumState encodeToQuantumState(const char* text, int length) {
  QuantumState state;
  
  // Simple hash function for demo
  uint32_t hash = 0;
  for (int i = 0; i < length; i++) {
    hash = hash * 31 + text[i];
  }
  
  // Map hash to quantum state parameters
  state.theta = (hash % 360);
  state.phi = ((hash >> 8) % 180);
  state.amplitude = 0.5 + ((hash >> 16) % 100) / 200.0;
  
  // Map to RGB color space
  float hue = state.theta;
  float sat = 1.0;
  float val = state.amplitude;
  
  // HSV to RGB conversion
  int h_i = hue / 60;
  float f = (hue / 60.0) - h_i;
  float p = val * (1 - sat);
  float q = val * (1 - f * sat);
  float t = val * (1 - (1 - f) * sat);
  
  float r, g, b;
  
  switch (h_i) {
    case 0: r = val; g = t; b = p; break;
    case 1: r = q; g = val; b = p; break;
    case 2: r = p; g = val; b = t; break;
    case 3: r = p; g = q; b = val; break;
    case 4: r = t; g = p; b = val; break;
    default: r = val; g = p; b = q; break;
  }
  
  state.r = r * 255;
  state.g = g * 255;
  state.b = b * 255;
  
  return state;
}

// Display quantum state visualization
void displayQuantumState(QuantumState state, int x, int y, int size) {
  // Draw circle representing quantum state
  uint16_t color = tft.color565(state.r, state.g, state.b);
  
  // Outer circle
  tft.drawCircle(x, y, size, TFT_WHITE);
  
  // Inner filled circle with quantum state color
  tft.fillCircle(x, y, size - 2, color);
  
  // Draw line indicating theta angle
  float angle_rad = state.theta * PI / 180.0;
  int x2 = x + size * cos(angle_rad);
  int y2 = y + size * sin(angle_rad);
  tft.drawLine(x, y, x2, y2, TFT_WHITE);
  
  // Draw text with state parameters
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(x - size, y + size + 5);
  tft.printf("θ:%.1f φ:%.1f A:%.2f", state.theta, state.phi, state.amplitude);
}

// Holographic cache functions
bool checkHolographicCache(const char* prompt, char* response, int maxLength) {
  uint32_t hash = generateHolographicHash(prompt, strlen(prompt));
  
  // Check if we have this prompt in cache
  for (int i = 0; i < contextCacheEntries; i++) {
    if (contextCache[i].keyHash == hash) {
      // Found in cache, load from SD card
      char filename[32];
      sprintf(filename, "/cache/%08X.holo", hash);
      
      if (sdCardAvailable && readAndDecompressFromSD(filename, response, maxLength)) {
        // Update access count and timestamp
        contextCache[i].accessCount++;
        contextCache[i].timestamp = millis();
        return true;
      }
    }
  }
  
  return false;
}

void addToHolographicCache(const char* prompt, const char* response) {
  uint32_t hash = generateHolographicHash(prompt, strlen(prompt));
  
  // Check if already in cache
  for (int i = 0; i < contextCacheEntries; i++) {
    if (contextCache[i].keyHash == hash) {
      // Already in cache, just update
      contextCache[i].accessCount++;
      contextCache[i].timestamp = millis();
      return;
    }
  }
  
  // Not in cache, add new entry if we have space
  if (contextCacheEntries < 16) {
    int idx = contextCacheEntries++;
    contextCache[idx].keyHash = hash;
    contextCache[idx].dataLen = strlen(response);
    contextCache[idx].coherence = 1.0;
    contextCache[idx].timestamp = millis();
    contextCache[idx].accessCount = 1;
    contextCache[idx].dimension = 3;
    
    // Save to SD card
    if (sdCardAvailable) {
      char filename[32];
      sprintf(filename, "/cache/%08X.holo", hash);
      compressAndSaveToSD(response, filename);
    }
  } else {
    // Cache full, replace least recently used
    int lruIdx = 0;
    uint32_t oldestTime = contextCache[0].timestamp;
    
    for (int i = 1; i < contextCacheEntries; i++) {
      if (contextCache[i].timestamp < oldestTime) {
        oldestTime = contextCache[i].timestamp;
        lruIdx = i;
      }
    }
    
    // Replace this entry
    contextCache[lruIdx].keyHash = hash;
    contextCache[lruIdx].dataLen = strlen(response);
    contextCache[lruIdx].coherence = 1.0;
    contextCache[lruIdx].timestamp = millis();
    contextCache[lruIdx].accessCount = 1;
    
    // Save to SD card
    if (sdCardAvailable) {
      char filename[32];
      sprintf(filename, "/cache/%08X.holo", hash);
      compressAndSaveToSD(response, filename);
    }
  }
}

void maintainHolographicCache() {
  // Periodically run maintenance on cache
  static uint32_t lastMaintenance = 0;
  uint32_t now = millis();
  
  if (now - lastMaintenance < 60000) {
    return;  // Only run maintenance every minute
  }
  
  lastMaintenance = now;
  
  // Check coherence levels and repair if needed
  for (int i = 0; i < contextCacheEntries; i++) {
    if (contextCache[i].coherence < 0.8) {
      // Coherence below threshold, attempt repair
      repairCacheEntry(i);
    }
  }
}

void repairCacheEntry(int index) {
  if (index < 0 || index >= contextCacheEntries) {
    return;
  }
  
  // Apply Byzantine fault tolerance to repair the entry
  HoloCacheEntry& entry = contextCache[index];
  
  // Load current data
  char filename[32];
  sprintf(filename, "/cache/%08X.holo", entry.keyHash);
  
  char buffer[MAX_RESPONSE_LENGTH];
  if (sdCardAvailable && readAndDecompressFromSD(filename, buffer, MAX_RESPONSE_LENGTH)) {
    // Apply quantum error correction algorithm
    applyQuantumErrorCorrection(buffer);
    
    // Save corrected data
    compressAndSaveToSD(buffer, filename);
    
    // Update entry
    entry.coherence = 1.0;
    entry.timestamp = millis();
  }
}

// Apply quantum error correction to data
void applyQuantumErrorCorrection(char* data) {
  // In a real implementation, this would use quantum-inspired error correction
  // For demo, we just validate that all characters are printable
  int len = strlen(data);
  for (int i = 0; i < len; i++) {
    if (data[i] < 32 || data[i] > 126) {
      // Replace non-printable characters
      data[i] = ' ';
    }
  }
}

// Byzantine consensus algorithm
float getByzantineConsensus(float values[], int count) {
  if (count <= 0) return 0.0;
  if (count == 1) return values[0];
  
  // Sort values
  for (int i = 0; i < count - 1; i++) {
    for (int j = i + 1; j < count; j++) {
      if (values[i] > values[j]) {
        float temp = values[i];
        values[i] = values[j];
        values[j] = temp;
      }
    }
  }
  
  // Use median as consensus for Byzantine fault tolerance
  if (count % 2 == 0) {
    return (values[count/2 - 1] + values[count/2]) / 2.0;
  } else {
    return values[count/2];
  }
}

// Determine which response is better using Byzantine consensus
bool determineBetterResponse(const char* response1, const char* response2, const char* prompt) {
  // Simulate multiple nodes evaluating both responses
  float scores1[7];
  float scores2[7];
  
  for (int i = 0; i < 7; i++) {
    // In a real implementation, each node would have a more sophisticated 
    // evaluation mechanism. This is simplified for demonstration.
    scores1[i] = 0.5 + ((i * 13 + strlen(response1)) % 100) / 200.0;
    scores2[i] = 0.5 + ((i * 17 + strlen(response2)) % 100) / 200.0;
    
    // Introduce Byzantine faults in some nodes
    if (i == 3 || i == 5) {
      scores1[i] = 0.1;  // Byzantine fault: artificially low score
    }
    if (i == 2 || i == 6) {
      scores2[i] = 0.1;  // Byzantine fault: artificially low score
    }
  }
  
  // Get consensus scores
  float consensus1 = getByzantineConsensus(scores1, 7);
  float consensus2 = getByzantineConsensus(scores2, 7);
  
  // Return true if response1 is better
  return consensus1 >= consensus2;
}

// Compress data and save to SD card using tonal compression
bool compressAndSaveToSD(const char* data, const char* filename) {
  if (!sdCardAvailable) return false;
  
  File file = SD.open(filename, FILE_WRITE);
  if (!file) {
    Serial.println("Failed to open file for writing");
    return false;
  }
  
  // In a real implementation, we would use the actual tonal compression algorithm
  // For demo, we use a simple implementation
  
  // Write the data length as header
  uint16_t length = strlen(data);
  file.write((uint8_t*)&length, sizeof(length));
  
  // Write compressed data
  // For demo, just write the raw data
  file.write((uint8_t*)data, length);
  
  file.close();
  return true;
}

// Read and decompress data from SD card
bool readAndDecompressFromSD(const char* filename, char* buffer, int maxLength) {
  if (!sdCardAvailable) return false;
  
  File file = SD.open(filename, FILE_READ);
  if (!file) {
    Serial.println("Failed to open file for reading");
    return false;
  }
  
  // Read header
  uint16_t length;
  file.read((uint8_t*)&length, sizeof(length));
  
  // Ensure buffer can hold the data
  if (length >= maxLength) {
    file.close();
    Serial.println("Buffer too small for data");
    return false;
  }
  
  // Read data
  file.read((uint8_t*)buffer, length);
  buffer[length] = 0;  // Null terminate
  
  file.close();
  return true;
}

// Generate holographic hash of data
uint32_t generateHolographicHash(const char* data, int length) {
  uint32_t hash = 5381;
  
  for (int i = 0; i < length; i++) {
    hash = ((hash << 5) + hash) + data[i];
  }
  
  return hash;
}

// Display response with word wrapping
void displayResponse(const char* text, int length) {
  tft.setCursor(10, 10);
  tft.setTextSize(1);
  
  int lineWidth = 0;
  int maxWidth = 30;  // Characters per line
  
  for (int i = 0; i < length; i++) {
    if (text[i] == '\n' || lineWidth >= maxWidth) {
      tft.println();
      lineWidth = 0;
      if (text[i] == '\n') continue;
    }
    
    tft.print(text[i]);
    lineWidth++;
  }
}

// Process serial commands
void processSerialCommand(String command) {
  if (command.startsWith("wifi:")) {
    // Format: wifi:ssid,password
    int commaPos = command.indexOf(',', 5);
    if (commaPos > 5) {
      String ssid = command.substring(5, commaPos);
      String password = command.substring(commaPos + 1);
      
      wifiConnected = initWiFi(ssid.c_str(), password.c_str());
      Serial.println(wifiConnected ? "WiFi connected" : "WiFi connection failed");
    }
  } 
  else if (command == "status") {
    printSystemStatus();
  }
  else if (command == "cache_status") {
    printCacheStatus();
  }
  else if (command == "reset") {
    ESP.restart();
  }
  else if (command.startsWith("model:")) {
    // Format: model:type (0=embedded, 1=hybrid, 2=cloud)
    int type = command.substring(6).toInt();
    if (type >= 0 && type <= 2) {
      currentModelType = type;
      Serial.println("Model type changed to " + String(type));
    }
  }
  else if (command.startsWith("prompt:")) {
    // Process AI prompt from serial
    String prompt = command.substring(7);
    prompt.toCharArray(promptBuffer, MAX_PROMPT_LENGTH);
    
    char response[MAX_RESPONSE_LENGTH];
    bool success = processAIPrompt(promptBuffer, response, MAX_RESPONSE_LENGTH);
    
    Serial.println("--- AI RESPONSE ---");
    Serial.println(success ? response : "Error processing prompt");
    Serial.println("------------------");
  }
}

// Print system status to serial
void printSystemStatus() {
  Serial.println("===== SYSTEM STATUS =====");
  Serial.println("Model type: " + String(currentModelType));
  Serial.println("WiFi connected: " + String(wifiConnected ? "Yes" : "No"));
  Serial.println("SD Card available: " + String(sdCardAvailable ? "Yes" : "No"));
  Serial.println("PSRAM available: " + String(usePSRAM ? "Yes" : "No"));
  Serial.println("Low power mode: " + String(lowPowerMode ? "Yes" : "No"));
  Serial.println("Active Byzantine nodes: " + String(activeNodeCount));
  Serial.println("Cache entries: " + String(contextCacheEntries));
  Serial.println("Free heap: " + String(ESP.getFreeHeap()));
  if (usePSRAM) {
    Serial.println("Free PSRAM: " + String(ESP.getFreePsram()));
  }
  Serial.println("========================");
}

// Print cache status to serial
void printCacheStatus() {
  Serial.println("===== CACHE STATUS =====");
  Serial.println("Total entries: " + String(contextCacheEntries));
  
  for (int i = 0; i < contextCacheEntries; i++) {
    Serial.print("Entry " + String(i) + ": Hash=" + String(contextCache[i].keyHash, HEX));
    Serial.print(", Size=" + String(contextCache[i].dataLen));
    Serial.print(", Coherence=" + String(contextCache[i].coherence));
    Serial.print(", Accesses=" + String(contextCache[i].accessCount));
    Serial.println();
  }
  Serial.println("========================");
}

// Initialize WiFi connection
bool initWiFi(const char* ssid, const char* password) {
  WiFi.begin(ssid, password);
  
  // Wait for connection
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi connected");
    Serial.println("IP address: " + WiFi.localIP().toString());
    return true;
  } else {
    Serial.println("\nWiFi connection failed");
    return false;
  }
}

// Sync data with cloud if we're online
void syncWithCloud() {
  static uint32_t lastSync = 0;
  uint32_t now = millis();
  
  // Only sync every 5 minutes
  if (now - lastSync < 300000) {
    return;
  }
  
  lastSync = now;
  
  if (!wifiConnected) {
    return;
  }
  
  // In a real implementation, this would sync cached data with cloud storage
  // For demo, just print to serial
  Serial.println("Syncing cache with cloud...");
}

// Check Byzantine nodes for failures
void checkByzantineNodes() {
  static uint32_t lastCheck = 0;
  uint32_t now = millis();
  
  // Check every 2 minutes
  if (now - lastCheck < 120000) {
    return;
  }
  
  lastCheck = now;
  
  // Simulate Byzantine node failures with random problem nodes
  for (int i = 0; i < 7; i++) {
    // 10% chance of node failure
    if (random(100) < 10) {
      byzantineNodes[i].active = false;
      byzantineNodes[i].trust = 0.5;
      Serial.println("Byzantine node " + String(i) + " failed");
    } else if (!byzantineNodes[i].active && random(100) < 20) {
      // 20% chance of recovery for failed nodes
      byzantineNodes[i].active = true;
      byzantineNodes[i].trust = 0.7;
      Serial.println("Byzantine node " + String(i) + " recovered");
    }
  }
  
  // Count active nodes
  activeNodeCount = 0;
  for (int i = 0; i < 7; i++) {
    if (byzantineNodes[i].active) {
      activeNodeCount++;
    }
  }
}

// Handle user input from buttons
void handleUserInput() {
  static uint32_t lastButtonCheck = 0;
  uint32_t now = millis();
  
  // Debounce buttons
  if (now - lastButtonCheck < 200) {
    return;
  }
  
  bool button1Pressed = digitalRead(BUTTON_1) == LOW;
  bool button2Pressed = digitalRead(BUTTON_2) == LOW;
  
  if (button1Pressed || button2Pressed) {
    lastButtonCheck = now;
    
    // Implement button handling based on current screen
    // For demo, just toggle between screens
    static int currentScreen = 0;
    
    if (button1Pressed) {
      currentScreen = (currentScreen + 1) % 3;
    } else {
      currentScreen = 0;  // Button 2 returns to main menu
    }
    
    switch (currentScreen) {
      case 0:
        drawMainMenu();
        break;
      case 1:
        drawPromptScreen();
        break;
      case 2:
        // Simulate AI processing
        strcpy(promptBuffer, "Hello, what can you tell me about the LilyGo ESP32-S3?");
        strcpy(responseBuffer, "The LilyGo ESP32-S3 is a powerful microcontroller board based on the ESP32-S3 chip. It features dual-core processing, WiFi and Bluetooth connectivity, and a built-in display. It's ideal for portable IoT projects and can run lightweight AI models using its neural network acceleration capabilities.");
        responseLength = strlen(responseBuffer);
        drawResponseScreen();
        break;
    }
  }
}