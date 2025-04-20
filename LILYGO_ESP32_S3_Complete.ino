/*
 * LILYGO ESP32 S3 T-Dongle Complete System
 * 
 * This comprehensive sketch integrates all necessary functionality for the
 * LILYGO ESP32 S3 T-Dongle, including:
 * 
 * - Animated display with Tesla-node inspired visualization
 * - Tonal binary encoding system with digital root (DR9) principles
 * - Vortex mathematics (3-6-9) optimization
 * - SD card file management
 * - System diagnostics and monitoring
 * 
 * For optimal performance, use with the provided SD card content.
 */

#include <Arduino.h>
#include <SPI.h>
#include <SD.h>
#include <TFT_eSPI.h>
#include <ArduinoJson.h>
#include <algorithm>  // For std::min and std::max

//======= CONFIGURATION =======//
#define SYSTEM_VERSION "1.0.0"
#define MAX_LOG_LENGTH 1024
#define MAX_JSON_SIZE 4096

// SD card settings
#define SD_CS_PIN 5
#define CONFIG_PATH "/config.json"
#define DATA_DIR "/data"
#define LOG_DIR "/logs"

// Tesla nodes (digital roots with special properties)
#define TESLA_NODE_1 3
#define TESLA_NODE_2 6
#define TESLA_NODE_3 9

// Vortex structure parameters
#define MAX_NODES 32
#define MAX_CONNECTIONS 6
#define DEFAULT_ENERGY 0.5f

// Display settings
#define DISPLAY_ENABLED 1
#define ANIMATION_SPEED 100  // milliseconds between frames

//======= DATA STRUCTURES =======//
// System configuration
struct SystemConfig {
  bool enable_tonal_system;     // Whether to use tonal communication
  bool enable_vortex_system;    // Whether to use harmonic vortex system
  bool use_tesla_alignment;     // Whether to use Tesla node alignment
  bool verbose_logging;         // Whether to use verbose logging
};

// Tonal signal structure
struct TonalSignal {
  uint8_t id;              // Unique ID
  uint8_t digital_root;    // Digital root (1-9)
  uint16_t frequency;      // Base frequency in Hz
  bool is_tesla_node;      // Whether this is a Tesla node (3,6,9)
  float amplitude;         // Signal amplitude (0.0-1.0)
  float harmonic_ratio;    // Harmonic ratio for musical theory
};

// Vortex node structure
struct VortexNode {
  uint8_t id;              // Unique ID
  uint8_t tier;            // Tier level (0-based)
  uint8_t position;        // Position within tier (0-based)
  uint8_t digital_root;    // Digital root (1-9)
  bool is_tesla_node;      // Whether this is a Tesla node (3,6,9)
  float energy;            // Energy level (0.0-1.0)
  uint8_t connection_count; // Number of connections
  uint8_t connections[MAX_CONNECTIONS]; // Connected node IDs
  float connection_strength[MAX_CONNECTIONS]; // Strength of connections
};

//======= GLOBAL VARIABLES =======//
// System state
SystemConfig config;
char log_buffer[MAX_LOG_LENGTH] = {0};
bool sd_available = false;
bool psram_available = false;
float system_coherence = 0.5f;
unsigned long start_time = 0;
unsigned long last_update = 0;

// Tonal signals
TonalSignal tonal_signals[9];  // One for each digital root
bool tonal_ready = false;

// Vortex system
VortexNode nodes[MAX_NODES];
uint8_t node_count = 0;
bool vortex_ready = false;

// Display
TFT_eSPI tft = TFT_eSPI();
uint8_t display_mode = 0;  // 0=status, 1=vortex, 2=tonal
uint8_t animation_frame = 0;

//======= FUNCTION PROTOTYPES =======//
// System functions
bool initSystem();
bool loadConfig();
bool initSDCard();
bool checkPSRAM();
void logMessage(const char* message);
void saveLogToSD();

// Tonal system functions
void initTonalSystem();
TonalSignal* findTonalSignalByRoot(uint8_t root);
uint8_t calculateDigitalRoot(uint32_t number);
bool isTeslaNode(uint8_t root);
void analyzeTonalPattern(uint8_t* data, size_t length);
float calculateTonalCoherence(TonalSignal* sequence, size_t length);

// Vortex system functions
void initVortexSystem();
void updateVortexEnergy();
void optimizeConnections();
float calculateVortexCoherence();
void createTeslaConnection(uint8_t source_id, uint8_t target_id, float strength);

// Display functions
void initDisplay();
void drawBootScreen();
void updateDisplayStatus(const char* status);
void drawSpinner(int x, int y, int size, uint8_t frame);
void drawVortexVisualization();
void drawTonalVisualization();
void updateDisplayMetrics();

//======= SETUP & LOOP =======//
void setup() {
  // Record start time
  start_time = millis();
  
  // Initialize serial connection
  Serial.begin(115200);
  Serial.println("\n\nLILYGO ESP32 S3 T-Dongle System Starting...");
  
  // Initialize system components
  if (initSystem()) {
    Serial.println("System initialized successfully");
  } else {
    Serial.println("System initialization failed");
  }
  
  // Initialize display
  initDisplay();
  
  // Initialize tonal system
  initTonalSystem();
  
  // Initialize vortex system
  initVortexSystem();
  
  // Log startup complete
  logMessage("System startup complete");
  updateDisplayStatus("System Ready");
}

void loop() {
  // Handle animation updates
  unsigned long current_time = millis();
  if (current_time - last_update > ANIMATION_SPEED) {
    // Update animation frame
    animation_frame = (animation_frame + 1) % 24;
    
    // Update display based on current mode
    switch (display_mode) {
      case 0:
        // Status mode - show spinner and metrics
        drawSpinner(tft.width()/2, 130, 20, animation_frame);
        if (current_time - last_update > 1000) {
          updateDisplayMetrics();
        }
        break;
      
      case 1:
        // Vortex visualization
        drawVortexVisualization();
        break;
      
      case 2:
        // Tonal visualization
        drawTonalVisualization();
        break;
    }
    
    // Cycle through display modes every 10 seconds
    if (current_time % 10000 < 100 && last_update % 10000 >= 100) {
      display_mode = (display_mode + 1) % 3;
      tft.fillScreen(TFT_BLACK);
      if (display_mode == 0) {
        drawBootScreen();
        updateDisplayStatus("System running");
      }
    }
    
    last_update = current_time;
  }
  
  // Update vortex system every second
  if (vortex_ready && current_time % 1000 < 100 && last_update % 1000 >= 100) {
    updateVortexEnergy();
    system_coherence = calculateVortexCoherence();
  }
  
  // Check for button press to cycle display modes manually
  // Note: Add button handling code here if your board has accessible buttons
  
  // Save logs to SD card every 5 minutes
  if (sd_available && current_time % 300000 < 100 && last_update % 300000 >= 100) {
    saveLogToSD();
  }
  
  // Small delay to prevent CPU overload
  delay(10);
}

//======= SYSTEM INITIALIZATION =======//
bool initSystem() {
  // Check for PSRAM
  psram_available = checkPSRAM();
  Serial.printf("PSRAM available: %s\n", psram_available ? "Yes" : "No");
  
  // Initialize SD card
  sd_available = initSDCard();
  Serial.printf("SD card available: %s\n", sd_available ? "Yes" : "No");
  
  // Load configuration
  if (!loadConfig()) {
    Serial.println("Using default configuration");
    // Set default config
    config.enable_tonal_system = true;
    config.enable_vortex_system = true;
    config.use_tesla_alignment = true;
    config.verbose_logging = true;
  }
  
  return true;
}

bool loadConfig() {
  if (!sd_available) {
    return false;
  }
  
  // Check if config file exists
  if (!SD.exists(CONFIG_PATH)) {
    Serial.println("Config file not found, creating default");
    
    // Create config directory if it doesn't exist
    if (!SD.exists("/config")) {
      SD.mkdir("/config");
    }
    
    // Create default config file
    File configFile = SD.open(CONFIG_PATH, FILE_WRITE);
    if (configFile) {
      StaticJsonDocument<256> doc;
      doc["enable_tonal_system"] = true;
      doc["enable_vortex_system"] = true;
      doc["use_tesla_alignment"] = true;
      doc["verbose_logging"] = true;
      
      if (serializeJson(doc, configFile) == 0) {
        Serial.println("Failed to write config file");
      }
      configFile.close();
    }
    
    return false;
  }
  
  // Open config file
  File configFile = SD.open(CONFIG_PATH, FILE_READ);
  if (!configFile) {
    Serial.println("Failed to open config file");
    return false;
  }
  
  // Parse JSON
  StaticJsonDocument<512> doc;
  DeserializationError error = deserializeJson(doc, configFile);
  configFile.close();
  
  if (error) {
    Serial.print("Failed to parse config file: ");
    Serial.println(error.c_str());
    return false;
  }
  
  // Load configuration
  config.enable_tonal_system = doc["enable_tonal_system"] | true;
  config.enable_vortex_system = doc["enable_vortex_system"] | true;
  config.use_tesla_alignment = doc["use_tesla_alignment"] | true;
  config.verbose_logging = doc["verbose_logging"] | true;
  
  Serial.println("Configuration loaded successfully");
  return true;
}

bool initSDCard() {
  Serial.println("Initializing SD card...");
  
  if (!SD.begin(SD_CS_PIN)) {
    Serial.println("SD card initialization failed");
    return false;
  }
  
  // Check for required directories
  if (!SD.exists(DATA_DIR)) {
    Serial.println("Creating data directory");
    SD.mkdir(DATA_DIR);
  }
  
  if (!SD.exists(LOG_DIR)) {
    Serial.println("Creating logs directory");
    SD.mkdir(LOG_DIR);
  }
  
  Serial.println("SD card initialized successfully");
  return true;
}

bool checkPSRAM() {
  // Check if PSRAM is available
  #ifdef BOARD_HAS_PSRAM
  if (psramFound() && psramInit()) {
    Serial.printf("PSRAM Size: %d bytes\n", ESP.getPsramSize());
    return true;
  }
  #endif
  return false;
}

void logMessage(const char* message) {
  if (config.verbose_logging) {
    Serial.println(message);
  }
  
  // Add to log buffer (simple ring buffer)
  static int log_pos = 0;
  int msg_len = strlen(message);
  
  // Check if message fits in buffer
  if (msg_len + 1 > MAX_LOG_LENGTH) {
    return;
  }
  
  // If buffer would overflow, wrap around
  if (log_pos + msg_len + 1 > MAX_LOG_LENGTH) {
    log_pos = 0;
  }
  
  // Copy message to buffer
  strcpy(log_buffer + log_pos, message);
  log_pos += msg_len + 1;
}

void saveLogToSD() {
  if (!sd_available) {
    return;
  }
  
  // Create log filename with timestamp
  char filename[32];
  unsigned long uptime = millis() / 1000;
  sprintf(filename, "%s/log_%lu.txt", LOG_DIR, uptime);
  
  // Open log file
  File logFile = SD.open(filename, FILE_WRITE);
  if (!logFile) {
    Serial.println("Failed to open log file");
    return;
  }
  
  // Write system status
  logFile.printf("=== System Log at %lu seconds ===\n", uptime);
  logFile.printf("PSRAM: %s\n", psram_available ? "Available" : "Not available");
  logFile.printf("System Coherence: %.2f\n", system_coherence);
  logFile.printf("Free Heap: %u bytes\n", ESP.getFreeHeap());
  
  // Write log buffer
  logFile.println("\n=== Log Messages ===");
  logFile.println(log_buffer);
  
  logFile.close();
  Serial.printf("Log saved to %s\n", filename);
}

//======= TONAL SYSTEM =======//
void initTonalSystem() {
  Serial.println("Initializing tonal system...");
  
  // Base frequency (A4 = 440Hz)
  float base_freq = 440.0;
  
  // Initialize each tonal signal with a specific frequency based on its digital root
  for (int i = 0; i < 9; i++) {
    tonal_signals[i].id = i + 1;
    tonal_signals[i].digital_root = i + 1;
    tonal_signals[i].is_tesla_node = isTeslaNode(i + 1);
    
    // Assign frequencies based on musical intervals
    // Using just intonation ratios
    switch (i + 1) {
      case 1: // Root
        tonal_signals[i].frequency = base_freq;
        tonal_signals[i].harmonic_ratio = 1.0;
        break;
      case 2: // Major Second (9/8)
        tonal_signals[i].frequency = base_freq * 9.0/8.0;
        tonal_signals[i].harmonic_ratio = 9.0/8.0;
        break;
      case 3: // Perfect Fifth (3/2) - Tesla Node
        tonal_signals[i].frequency = base_freq * 3.0/2.0;
        tonal_signals[i].harmonic_ratio = 3.0/2.0;
        break;
      case 4: // Perfect Fourth (4/3)
        tonal_signals[i].frequency = base_freq * 4.0/3.0;
        tonal_signals[i].harmonic_ratio = 4.0/3.0;
        break;
      case 5: // Major Third (5/4)
        tonal_signals[i].frequency = base_freq * 5.0/4.0;
        tonal_signals[i].harmonic_ratio = 5.0/4.0;
        break;
      case 6: // Octave (2/1) - Tesla Node
        tonal_signals[i].frequency = base_freq * 2.0;
        tonal_signals[i].harmonic_ratio = 2.0;
        break;
      case 7: // Major Seventh (15/8)
        tonal_signals[i].frequency = base_freq * 15.0/8.0;
        tonal_signals[i].harmonic_ratio = 15.0/8.0;
        break;
      case 8: // Major Sixth (5/3)
        tonal_signals[i].frequency = base_freq * 5.0/3.0;
        tonal_signals[i].harmonic_ratio = 5.0/3.0;
        break;
      case 9: // Perfect Fifth + Octave (3/1) - Tesla Node
        tonal_signals[i].frequency = base_freq * 3.0;
        tonal_signals[i].harmonic_ratio = 3.0;
        break;
    }
    
    // Set amplitude higher for Tesla nodes
    tonal_signals[i].amplitude = tonal_signals[i].is_tesla_node ? 1.0 : 0.7;
    
    Serial.printf("Tonal signal %d: Root=%d, Freq=%.1f Hz, Tesla=%s\n",
                 tonal_signals[i].id,
                 tonal_signals[i].digital_root,
                 tonal_signals[i].frequency,
                 tonal_signals[i].is_tesla_node ? "Yes" : "No");
  }
  
  tonal_ready = true;
  Serial.println("Tonal system initialized successfully");
}

TonalSignal* findTonalSignalByRoot(uint8_t root) {
  if (root < 1 || root > 9) {
    return NULL;
  }
  
  return &tonal_signals[root - 1];
}

uint8_t calculateDigitalRoot(uint32_t number) {
  // Calculate digital root (DR9)
  if (number == 0) {
    return 0;
  }
  
  uint8_t root = number % 9;
  if (root == 0) {
    return 9;  // Numbers divisible by 9 have digital root 9
  }
  
  return root;
}

bool isTeslaNode(uint8_t root) {
  // Check if the digital root is a Tesla node (3, 6, or 9)
  return (root == TESLA_NODE_1 || 
          root == TESLA_NODE_2 || 
          root == TESLA_NODE_3);
}

void analyzeTonalPattern(uint8_t* data, size_t length) {
  if (!tonal_ready || !data || length == 0) {
    return;
  }
  
  Serial.println("Analyzing tonal pattern:");
  
  // Calculate digital roots and find tonal signals
  TonalSignal* sequence[32];  // Max 32 elements to analyze
  size_t actual_length = std::min(length, (size_t)32);
  
  for (size_t i = 0; i < actual_length; i++) {
    uint8_t root = calculateDigitalRoot(data[i]);
    sequence[i] = findTonalSignalByRoot(root);
    
    Serial.printf("  Data[%d]=0x%02X -> DR%d (%s)\n", 
                 i, data[i], root, 
                 isTeslaNode(root) ? "Tesla" : "Non-Tesla");
  }
  
  // Calculate coherence
  float coherence = calculateTonalCoherence(sequence, actual_length);
  Serial.printf("Pattern coherence: %.2f\n", coherence);
  
  // Detect 3-6-9 sequences
  int pattern_count = 0;
  for (size_t i = 0; i < actual_length - 2; i++) {
    if (sequence[i]->digital_root == 3 &&
        sequence[i+1]->digital_root == 6 &&
        sequence[i+2]->digital_root == 9) {
      Serial.printf("  3-6-9 pattern found at position %d\n", i);
      pattern_count++;
    }
  }
  
  Serial.printf("Total 3-6-9 patterns: %d\n", pattern_count);
}

float calculateTonalCoherence(TonalSignal* sequence[], size_t length) {
  if (length == 0) {
    return 0.0;
  }
  
  // Count Tesla nodes
  int tesla_count = 0;
  for (size_t i = 0; i < length; i++) {
    if (sequence[i]->is_tesla_node) {
      tesla_count++;
    }
  }
  
  // Calculate Tesla ratio
  float tesla_ratio = (float)tesla_count / length;
  
  // Calculate harmonic coherence
  float harmonic_score = 0.0;
  for (size_t i = 1; i < length; i++) {
    float ratio = sequence[i]->frequency / sequence[i-1]->frequency;
    if (ratio < 1.0) ratio = 1.0 / ratio;  // Get inverse if ratio < 1
    
    // Simpler ratios are more coherent
    harmonic_score += 1.0 / ratio;
  }
  
  harmonic_score = (length > 1) ? harmonic_score / (length - 1) : 0.0;
  
  // Weighted coherence calculation
  return (tesla_ratio * 0.7) + (harmonic_score * 0.3);
}

//======= VORTEX SYSTEM =======//
void initVortexSystem() {
  Serial.println("Initializing vortex system...");
  
  // Create 3 tiers with 9 nodes each (for a total of 27 nodes)
  node_count = 27;
  
  // Initialize nodes
  for (int i = 0; i < node_count; i++) {
    nodes[i].id = i;
    nodes[i].tier = i / 9;  // 0, 1, or 2
    nodes[i].position = i % 9;  // 0-8
    
    // Calculate digital root based on position and tier
    nodes[i].digital_root = calculateDigitalRoot((nodes[i].position + 1) * (nodes[i].tier + 1));
    nodes[i].is_tesla_node = isTeslaNode(nodes[i].digital_root);
    
    // Initial energy level (higher for Tesla nodes)
    nodes[i].energy = nodes[i].is_tesla_node ? 0.8f : DEFAULT_ENERGY;
    
    // No connections initially
    nodes[i].connection_count = 0;
    
    Serial.printf("Node %d: Tier=%d, Pos=%d, DR=%d, Tesla=%s\n",
                 nodes[i].id, nodes[i].tier, nodes[i].position,
                 nodes[i].digital_root, nodes[i].is_tesla_node ? "Yes" : "No");
  }
  
  // Create connections between nodes
  for (int i = 0; i < node_count; i++) {
    // Connect to adjacent nodes in same tier (circular)
    int prev_pos = (nodes[i].position + 8) % 9;  // Wrap around for position 0
    int next_pos = (nodes[i].position + 1) % 9;  // Wrap around for position 8
    
    // Find node IDs for adjacent positions in same tier
    int prev_id = -1, next_id = -1;
    for (int j = 0; j < node_count; j++) {
      if (nodes[j].tier == nodes[i].tier) {
        if (nodes[j].position == prev_pos) prev_id = j;
        if (nodes[j].position == next_pos) next_id = j;
      }
    }
    
    // Connect to previous node
    if (prev_id >= 0) {
      nodes[i].connections[nodes[i].connection_count] = prev_id;
      nodes[i].connection_strength[nodes[i].connection_count] = 0.5f;
      nodes[i].connection_count++;
    }
    
    // Connect to next node
    if (next_id >= 0) {
      nodes[i].connections[nodes[i].connection_count] = next_id;
      nodes[i].connection_strength[nodes[i].connection_count] = 0.5f;
      nodes[i].connection_count++;
    }
    
    // Connect to corresponding node in adjacent tiers
    if (nodes[i].tier > 0) {
      // Connect to node in tier below
      for (int j = 0; j < node_count; j++) {
        if (nodes[j].tier == nodes[i].tier - 1 && 
            nodes[j].position == nodes[i].position) {
          nodes[i].connections[nodes[i].connection_count] = j;
          nodes[i].connection_strength[nodes[i].connection_count] = 0.6f;
          nodes[i].connection_count++;
          break;
        }
      }
    }
    
    if (nodes[i].tier < 2) {
      // Connect to node in tier above
      for (int j = 0; j < node_count; j++) {
        if (nodes[j].tier == nodes[i].tier + 1 && 
            nodes[j].position == nodes[i].position) {
          nodes[i].connections[nodes[i].connection_count] = j;
          nodes[i].connection_strength[nodes[i].connection_count] = 0.6f;
          nodes[i].connection_count++;
          break;
        }
      }
    }
  }
  
  // Create special Tesla node connections
  if (config.use_tesla_alignment) {
    optimizeConnections();
  }
  
  vortex_ready = true;
  Serial.println("Vortex system initialized successfully");
}

void updateVortexEnergy() {
  if (!vortex_ready) {
    return;
  }
  
  // First pass: Update each node's energy
  for (int i = 0; i < node_count; i++) {
    // Tesla nodes gain energy slowly
    if (nodes[i].is_tesla_node) {
      nodes[i].energy = std::min(1.0f, nodes[i].energy + 0.01f);
    } else {
      // Non-Tesla nodes lose energy slowly
      nodes[i].energy = std::max(0.1f, nodes[i].energy - 0.005f);
    }
  }
  
  // Second pass: Energy flows through connections
  float new_energy[MAX_NODES];
  for (int i = 0; i < node_count; i++) {
    new_energy[i] = nodes[i].energy;
  }
  
  for (int i = 0; i < node_count; i++) {
    for (int c = 0; c < nodes[i].connection_count; c++) {
      int target = nodes[i].connections[c];
      
      if (target >= 0 && target < node_count) {
        // Transfer energy based on connection strength
        float transfer = nodes[i].energy * nodes[i].connection_strength[c] * 0.1f;
        new_energy[target] += transfer;
        new_energy[i] -= transfer * 0.5f;  // Source loses some energy
      }
    }
  }
  
  // Apply new energy levels with limits
  for (int i = 0; i < node_count; i++) {
    nodes[i].energy = std::max(0.0f, std::min(1.0f, new_energy[i]));
  }
}

void optimizeConnections() {
  if (!vortex_ready) {
    return;
  }
  
  Serial.println("Optimizing Tesla node connections");
  
  // Create strong connections between Tesla nodes
  for (int i = 0; i < node_count; i++) {
    if (nodes[i].is_tesla_node) {
      for (int j = 0; j < node_count; j++) {
        if (i != j && nodes[j].is_tesla_node) {
          // Create special connections between Tesla nodes
          if (nodes[i].digital_root == 3 && nodes[j].digital_root == 6) {
            createTeslaConnection(i, j, 0.9f);  // Strong 3-6 connection
          }
          else if (nodes[i].digital_root == 6 && nodes[j].digital_root == 9) {
            createTeslaConnection(i, j, 0.9f);  // Strong 6-9 connection
          }
          else if (nodes[i].digital_root == 9 && nodes[j].digital_root == 3) {
            createTeslaConnection(i, j, 0.9f);  // Strong 9-3 connection
          }
          else {
            createTeslaConnection(i, j, 0.7f);  // Regular Tesla connection
          }
        }
      }
    }
  }
}

void createTeslaConnection(uint8_t source_id, uint8_t target_id, float strength) {
  if (source_id >= node_count || target_id >= node_count) {
    return;
  }
  
  // Check if connection already exists
  for (int c = 0; c < nodes[source_id].connection_count; c++) {
    if (nodes[source_id].connections[c] == target_id) {
      // Update strength of existing connection
      nodes[source_id].connection_strength[c] = strength;
      return;
    }
  }
  
  // Add new connection if there's room
  if (nodes[source_id].connection_count < MAX_CONNECTIONS) {
    nodes[source_id].connections[nodes[source_id].connection_count] = target_id;
    nodes[source_id].connection_strength[nodes[source_id].connection_count] = strength;
    nodes[source_id].connection_count++;
  }
}

float calculateVortexCoherence() {
  if (!vortex_ready) {
    return 0.0f;
  }
  
  // Calculate average energy
  float total_energy = 0.0f;
  float tesla_energy = 0.0f;
  int tesla_count = 0;
  
  for (int i = 0; i < node_count; i++) {
    total_energy += nodes[i].energy;
    
    if (nodes[i].is_tesla_node) {
      tesla_energy += nodes[i].energy;
      tesla_count++;
    }
  }
  
  float avg_energy = total_energy / node_count;
  float tesla_ratio = (tesla_count > 0) ? 
                    (tesla_energy / tesla_count) / avg_energy : 
                    0.0f;
  
  // Calculate average connection strength
  float total_strength = 0.0f;
  int connection_count = 0;
  
  for (int i = 0; i < node_count; i++) {
    for (int c = 0; c < nodes[i].connection_count; c++) {
      total_strength += nodes[i].connection_strength[c];
      connection_count++;
    }
  }
  
  float avg_strength = (connection_count > 0) ? 
                    total_strength / connection_count : 
                    0.0f;
  
  // Calculate coherence as weighted average of factors
  float coherence = (avg_energy * 0.3f) + (tesla_ratio * 0.5f) + (avg_strength * 0.2f);
  
  return coherence;
}

//======= DISPLAY FUNCTIONS =======//
void initDisplay() {
  #if DISPLAY_ENABLED
  drawBootScreen();
  updateDisplayStatus("Initializing...");
  #endif
}

void drawBootScreen() {
  #if DISPLAY_ENABLED
  // Initialize display
  tft.init();
  tft.setRotation(3);  // Landscape mode
  tft.fillScreen(TFT_BLACK);
  
  // Draw header
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  tft.setCursor(10, 10);
  tft.println("ESP32 Quantum System");
  
  // Draw version
  tft.setTextSize(1);
  tft.setCursor(10, 40);
  tft.printf("Version %s", SYSTEM_VERSION);
  
  // Draw loading animation placeholder
  tft.setCursor(10, 60);
  tft.println("Initializing...");
  
  // Draw a line separator
  tft.drawFastHLine(0, 80, tft.width(), TFT_DARKGREY);
  
  // Draw initial spinner
  drawSpinner(tft.width()/2, 130, 20, 0);
  #endif
}

void updateDisplayStatus(const char* status) {
  #if DISPLAY_ENABLED
  // Clear status area
  tft.fillRect(10, 90, tft.width() - 20, 30, TFT_BLACK);
  
  // Display status
  tft.setTextColor(TFT_GREEN, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(10, 90);
  tft.println(status);
  
  // Update status dot
  static int statusDot = 0;
  tft.fillCircle(tft.width() - 20, 20, 5, statusDot++ % 2 ? TFT_GREEN : TFT_RED);
  #endif
}

void drawSpinner(int x, int y, int size, uint8_t frame) {
  #if DISPLAY_ENABLED
  // Colors for the spinner segments
  uint16_t colors[] = {TFT_GREEN, TFT_CYAN, TFT_BLUE, TFT_MAGENTA, TFT_RED, TFT_YELLOW};
  const int num_segments = 6;
  
  // Clear previous spinner
  tft.fillCircle(x, y, size, TFT_BLACK);
  
  // Draw spinner segments as arcs
  for (int i = 0; i < num_segments; i++) {
    // Calculate segment position with rotation based on frame count
    float angle = ((i * 60) + (frame * 15)) % 360;
    
    // Brighten the leading segment
    uint16_t color = colors[(i + frame) % num_segments];
    
    // Draw the segment as a filled circle at the calculated position
    float rad = angle * DEG_TO_RAD;
    int seg_x = x + cos(rad) * (size - 5);
    int seg_y = y + sin(rad) * (size - 5);
    tft.fillCircle(seg_x, seg_y, 5, color);
  }
  
  // Draw center circle
  tft.fillCircle(x, y, size/4, TFT_WHITE);
  #endif
}

void drawVortexVisualization() {
  #if DISPLAY_ENABLED
  // Clear screen
  tft.fillScreen(TFT_BLACK);
  
  // Draw header
  tft.setTextColor(TFT_CYAN, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(10, 10);
  tft.println("Vortex Visualization");
  
  // Draw Tesla nodes and connections
  for (int tier = 0; tier < 3; tier++) {
    // Calculate tier radius
    int radius = 30 + (tier * 30);
    
    // Draw all nodes in this tier
    for (int pos = 0; pos < 9; pos++) {
      // Find the node with this tier and position
      for (int i = 0; i < node_count; i++) {
        if (nodes[i].tier == tier && nodes[i].position == pos) {
          // Calculate node position on circle
          float angle = (pos * 40) * DEG_TO_RAD;
          int x = tft.width() / 2 + cos(angle) * radius;
          int y = tft.height() / 2 + sin(angle) * radius;
          
          // Calculate node size and color based on energy
          int size = 3 + nodes[i].energy * 5;
          uint16_t color;
          
          if (nodes[i].is_tesla_node) {
            // Tesla nodes get special colors
            if (nodes[i].digital_root == 3) {
              color = TFT_BLUE;
            } else if (nodes[i].digital_root == 6) {
              color = TFT_MAGENTA;
            } else {
              color = TFT_RED;
            }
          } else {
            // Non-Tesla nodes get white to green gradient
            color = tft.color565(
              255 - (200 * nodes[i].energy),
              255,
              255 - (200 * nodes[i].energy)
            );
          }
          
          // Draw node
          tft.fillCircle(x, y, size, color);
          
          // Draw connections
          for (int c = 0; c < nodes[i].connection_count; c++) {
            int target_id = nodes[i].connections[c];
            
            // Only draw connections to higher node IDs to avoid duplicates
            if (target_id > i) {
              // Calculate target position
              int target_tier = nodes[target_id].tier;
              int target_pos = nodes[target_id].position;
              
              float target_angle = (target_pos * 40) * DEG_TO_RAD;
              int target_radius = 30 + (target_tier * 30);
              int tx = tft.width() / 2 + cos(target_angle) * target_radius;
              int ty = tft.height() / 2 + sin(target_angle) * target_radius;
              
              // Calculate line color based on connection strength
              float strength = nodes[i].connection_strength[c];
              uint16_t line_color;
              
              if (nodes[i].is_tesla_node && nodes[target_id].is_tesla_node) {
                // Tesla-to-Tesla connections are highlighted
                line_color = TFT_YELLOW;
              } else {
                // Normal connections fade with strength
                line_color = tft.color565(
                  100 + (155 * strength),
                  100 + (155 * strength),
                  100 + (155 * strength)
                );
              }
              
              // Draw connection line
              tft.drawLine(x, y, tx, ty, line_color);
            }
          }
          
          break;
        }
      }
    }
  }
  
  // Draw coherence value
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setCursor(10, tft.height() - 20);
  tft.printf("Coherence: %.2f", system_coherence);
  #endif
}

void drawTonalVisualization() {
  #if DISPLAY_ENABLED
  // Clear screen
  tft.fillScreen(TFT_BLACK);
  
  // Draw header
  tft.setTextColor(TFT_YELLOW, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(10, 10);
  tft.println("Tonal System Visualization");
  
  // Draw each tonal signal as a bar
  int bar_width = tft.width() / 10;
  int bar_height = 100;
  int base_y = tft.height() / 2 + 30;
  
  for (int i = 0; i < 9; i++) {
    // Calculate x position
    int x = bar_width * (i + 1);
    
    // Calculate height based on frequency
    float normalized_freq = (tonal_signals[i].frequency - 440.0) / 1000.0;
    int height = normalized_freq * bar_height;
    
    // Pick color based on Tesla node status
    uint16_t color;
    if (tonal_signals[i].is_tesla_node) {
      if (tonal_signals[i].digital_root == 3) {
        color = TFT_BLUE;
      } else if (tonal_signals[i].digital_root == 6) {
        color = TFT_MAGENTA;
      } else {
        color = TFT_RED;
      }
    } else {
      color = TFT_GREEN;
    }
    
    // Draw bar
    if (height > 0) {
      tft.fillRect(x - bar_width/3, base_y - height, bar_width/2, height, color);
    } else {
      tft.fillRect(x - bar_width/3, base_y, bar_width/2, -height, color);
    }
    
    // Draw digital root number
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.setCursor(x - 3, base_y + 10);
    tft.print(i + 1);
  }
  
  // Animate a sample pattern
  static uint8_t pattern_pos = 0;
  uint8_t sample_pattern[] = {3, 6, 9, 1, 4, 8, 2, 7, 5};
  
  // Highlight current position in pattern
  int current_root = sample_pattern[pattern_pos];
  int x = bar_width * current_root;
  tft.fillCircle(x, base_y + 25, 5, TFT_WHITE);
  
  // Move to next position in pattern
  pattern_pos = (pattern_pos + 1) % 9;
  
  // Show pattern description
  tft.setCursor(10, tft.height() - 30);
  tft.print("Pattern: 3-6-9 1-4-8 2-7-5");
  
  // Show Tesla nodes
  tft.setCursor(10, tft.height() - 15);
  tft.print("Tesla Nodes: 3, 6, 9");
  #endif
}

void updateDisplayMetrics() {
  #if DISPLAY_ENABLED
  // Display key metrics
  tft.fillRect(10, 110, tft.width() - 20, 60, TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setCursor(10, 110);
  tft.printf("SD Card: %s", sd_available ? "OK" : "N/A");
  
  tft.setCursor(10, 120);
  tft.printf("PSRAM: %s", psram_available ? "OK" : "N/A");
  
  tft.setCursor(10, 130);
  tft.printf("Coherence: %.2f", system_coherence);
  
  tft.setCursor(10, 140);
  tft.printf("Uptime: %lu s", millis() / 1000);
  
  tft.setCursor(10, 150);
  tft.printf("Free Heap: %u KB", ESP.getFreeHeap() / 1024);
  
  // Show tesla node info
  tft.setTextColor(TFT_CYAN, TFT_BLACK);
  tft.setCursor(10, 170);
  tft.println("Tesla Node Principles:");
  
  tft.setCursor(10, 185);
  tft.println("3-6-9 is key to the universe");
  #endif
}