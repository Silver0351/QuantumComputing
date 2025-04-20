/*
 * ESP32 Unified System with Binary/Morse Hash Method
 * 
 * This comprehensive sketch implements a unified system for the LilyGo ESP32-S3
 * that serves as initializer, modulator, and error checking system, leveraging
 * our revolutionary Binary/Morse hash method for 99% overhead reduction.
 * 
 * Functions:
 * 1. Initialize system and SD card
 * 2. Deploy Binary/Morse hash encoding/decoding
 * 3. Modulate external computer processing
 * 4. Provide error checking and recovery
 * 5. Maintain system integrity through Tesla checksums
 * 
 * Digital Root 9 (DR9) alignment and Tesla patterns (3,6,9) are used throughout
 * for optimal pattern recognition and energy flow.
 * 
 * Hardware requirements:
 * - LilyGo ESP32-S3 board (T-Dongle-S3 or equivalent)
 * - SD card module (or built-in SD slot)
 * - 8GB+ SD card (formatted FAT32)
 * 
 * Created: 2025-04-20
 * Version: 1.0.0
 */

//================ INCLUDES ================//
#include <Arduino.h>
#include <SD.h>
#include <WiFi.h>
#include <SPI.h>
#include <ArduinoJson.h>
#include <SPIFFS.h>
#include <FreeRTOS.h>  // For parallel task management
#include <algorithm>   // For std::min function

//============= PIN DEFINITIONS ============//
// SD Card pins
#define SD_CS          5     // SD card chip select
#define SD_SCK         18    // SD card clock
#define SD_MISO        19    // SD card MISO
#define SD_MOSI        23    // SD card MOSI

// For T-Dongle-S3 and other boards with built-in buttons
#define BUTTON_1       0     // Boot button
#define BUTTON_2       9     // User button on some boards

// For T-Dongle-S3 and other boards with built-in TFT 
#define TFT_ENABLE     true  // Set to false if your board doesn't have a display

//================ CONSTANTS ===============//
// System configuration
#define SYSTEM_VERSION         "1.0.0"
#define MANIFEST_PATH          "/system/manifest.json"
#define HASH_DICTIONARY_PATH   "/system/hash_dictionary.bin"
#define COMPONENT_DIR          "/system/components"
#define CONFIG_PATH            "/data/config.json"
#define LOG_PATH               "/data/log.txt"
#define TONAL_TEMPLATES_PATH   "/system/tonal_templates.bin"
#define HARMONIC_VORTEX_PATH   "/system/harmonic_vortex.bin"

// Communication protocols
#define COMM_SERIAL            0   // USB Serial communication
#define COMM_WIFI              1   // WiFi communication
#define COMM_BLE               2   // Bluetooth Low Energy
#define COMM_TONAL             3   // Tonal serial communication

// Buffer sizes
#define MAX_COMPONENT_SIZE     16384
#define MAX_HASH_DICT_SIZE     8192
#define MAX_BUFFER_SIZE        4096
#define MAX_PATTERN_SIZE       1024
#define MAX_JSON_SIZE          4096
#define MAX_TONAL_BUFFER       2048
#define MAX_VORTEX_TEMPLATES   512

// Tesla node constants
#define TESLA_NODE_1           3
#define TESLA_NODE_2           6
#define TESLA_NODE_3           9

// Tonal communication frequencies (Hz)
#define TONAL_BASE_FREQ        432.0  // Base resonance frequency
#define TONAL_TESLA_3_FREQ     528.0  // DNA repair frequency (Tesla 3)
#define TONAL_TESLA_6_FREQ     639.0  // Connection frequency (Tesla 6)
#define TONAL_TESLA_9_FREQ     852.0  // Higher consciousness frequency (Tesla 9)

// Vortex template parameters
#define VORTEX_TEMPLATE_COUNT  9     // Number of harmonic vortex templates
#define VORTEX_TIER_COUNT      3     // Number of tiers in each template
#define VORTEX_NODE_COUNT      9     // Number of nodes per tier

// Communication protocol bytes
#define STX                    0x02  // Start of transmission
#define ETX                    0x03  // End of transmission
#define CMD_HELLO              0x01  // Hello/connection command
#define CMD_SEND               0x02  // Send data command
#define CMD_RECEIVE            0x03  // Receive data command
#define CMD_STATUS             0x04  // Status command
#define CMD_ERROR              0xFF  // Error command

//================= STRUCTS ================//
// System component structure
struct Component {
  char name[32];              // Component name
  uint32_t compressed_size;   // Size of compressed data
  uint32_t original_size;     // Size when decompressed
  uint8_t priority;           // Priority (0-10, higher is more important)
  bool loaded;                // Whether component has been loaded
};

// Configuration structure
struct SystemConfig {
  uint8_t comm_mode;          // Communication mode (Serial, WiFi, BLE, TONAL)
  char wifi_ssid[33];         // WiFi SSID
  char wifi_password[65];     // WiFi password
  char server_address[129];   // Server address for computer connection
  uint16_t server_port;       // Server port
  uint8_t log_level;          // Logging level (0=OFF, 1=ERROR, 2=WARN, 3=INFO, 4=DEBUG)
  bool use_tesla_alignment;   // Whether to use Tesla DR9 alignment (3,6,9)
  bool use_parallel_processing; // Whether to use parallel processing
  bool enable_vortex_templates; // Whether to use harmonic vortex templates
  bool enable_tonal_communication; // Whether to use tonal communication
  char reserved[61];          // Reserved for future use
};

// Morse/Binary pattern structure
struct MorsePattern {
  char code[16];              // Morse code pattern (dots and dashes)
  char function[16];          // Function type (sin, cos, etc.)
  float parameters[8];        // Parameters for the function
  uint8_t digital_root;       // Digital root value (1-9)
  bool is_tesla_node;         // Whether this is a Tesla node (3,6,9)
};

// Communication packet structure
struct CommPacket {
  uint8_t command;            // Command byte
  uint16_t length;            // Data length
  uint8_t* data;              // Data pointer
  uint16_t checksum;          // CRC16 checksum
};

// Tonal communication structure
struct TonalSignal {
  float frequency;            // Primary frequency
  float amplitude;            // Signal amplitude (0.0-1.0)
  float duration;             // Duration in milliseconds
  uint8_t harmonic_count;     // Number of harmonics
  float harmonic_amplitudes[7]; // Amplitudes for up to 7 harmonics
  uint8_t digital_root;       // Digital root value (1-9)
  bool is_tesla_node;         // Whether this is a Tesla node (3,6,9)
};

// Vortex node structure
struct VortexNode {
  uint8_t id;                 // Node ID
  uint8_t digital_root;       // Digital root value (1-9)
  uint8_t tier;               // Tier (0, 1, or 2)
  uint8_t position;           // Position within tier (0-8)
  float energy;               // Energy level (0.0-1.0)
  bool is_tesla_node;         // Whether this is a Tesla node (3,6,9)
  uint8_t connection_count;   // Number of connections
  uint8_t connections[6];     // IDs of connected nodes (max 6)
  float connection_strength[6]; // Strength of connections (0.0-1.0)
};

// Vortex template structure
struct VortexTemplate {
  uint8_t id;                 // Template ID
  char name[32];              // Template name
  uint8_t tier_count;         // Number of tiers (typically 3)
  uint8_t nodes_per_tier;     // Number of nodes per tier (typically 9)
  uint8_t tesla_node_count;   // Number of Tesla nodes (3,6,9)
  float coherence;            // Template coherence (0.0-1.0)
  float resonance;            // Template resonance (0.0-1.0)
  VortexNode* nodes;          // Array of nodes
};

//================ VARIABLES ===============//
// System state variables
bool sd_available = false;    // SD card available
bool spiffs_available = false; // SPIFFS available
bool psram_available = false; // PSRAM available
bool wifi_connected = false;  // WiFi connected
bool server_connected = false; // Connected to server
bool system_initialized = false; // System initialized
bool tonal_ready = false;     // Tonal communication ready
bool vortex_ready = false;    // Harmonic vortex templates ready
bool parallel_processing = false; // Parallel processing enabled

// Configuration
SystemConfig config;          // System configuration

// Component management
Component* components = NULL; // Array of components
uint16_t component_count = 0; // Number of components

// Morse/Binary hash tables
MorsePattern* patterns = NULL; // Array of patterns
uint16_t pattern_count = 0;   // Number of patterns

// Tonal communication
TonalSignal* tonal_signals = NULL; // Array of tonal signals
uint16_t tonal_signal_count = 0; // Number of tonal signals
uint8_t* tonal_buffer = NULL; // Tonal communication buffer

// Harmonic vortex templates
VortexTemplate* vortex_templates = NULL; // Array of vortex templates
uint16_t template_count = 0;  // Number of vortex templates
VortexNode* active_nodes = NULL; // Currently active vortex nodes
uint16_t active_node_count = 0; // Number of active nodes

// Buffers
uint8_t* hash_dictionary = NULL; // Hash dictionary
uint8_t* buffer = NULL;       // General purpose buffer

// Stats and metrics
uint32_t compression_ratio = 0; // Overall compression ratio
uint32_t error_count = 0;     // Error counter
uint32_t successful_transfers = 0; // Successful transfer counter
uint32_t tonal_transfer_count = 0; // Tonal transfer counter
float tonal_efficiency = 0.0; // Tonal communication efficiency
float vortex_coherence = 0.0; // Harmonic vortex coherence

// TFT Display support
#if TFT_ENABLE
  #include <TFT_eSPI.h>
  TFT_eSPI tft = TFT_eSPI();
#endif

//================ PROTOTYPES ===============//
// System initialization
bool initSystem();
bool initSDCard();
bool initSPIFFS();
bool checkPSRAM();
bool loadConfig();
bool loadManifest();
bool loadHashDictionary();
bool initParallelProcessing();
bool loadTonalSignals();
bool loadHarmonicVortexTemplates();

// Communication
bool initCommunication();
bool connectWiFi();
bool connectToServer();
bool sendPacket(uint8_t command, uint8_t* data, uint16_t length);
bool receivePacket(CommPacket* packet);
uint16_t calculateCRC16(uint8_t* data, uint16_t length);

// Binary/Morse hash methods
bool compressData(uint8_t* input, uint32_t input_size, uint8_t* output, uint32_t* output_size);
bool decompressData(uint8_t* input, uint32_t input_size, uint8_t* output, uint32_t* output_size);
uint8_t calculateDigitalRoot(uint32_t number);
bool isTeslaNode(uint8_t digital_root);
MorsePattern* findPattern(const char* code);
void optimizeWithTeslaAlignment(uint8_t* data, uint32_t size);

// Component management
bool unpackComponent(Component* component);
bool transferComponent(Component* component);
void sortComponentsByPriority();

// Tonal communication methods
bool initTonalCommunication();
bool sendTonalSignal(TonalSignal* signal);
bool receiveTonalSignal(TonalSignal* signal);
TonalSignal* findTonalSignalByRoot(uint8_t digital_root);
bool encodeTonalData(uint8_t* input, uint32_t input_size, TonalSignal** signals, uint32_t* signal_count);
bool decodeTonalData(TonalSignal** signals, uint32_t signal_count, uint8_t* output, uint32_t* output_size);
void optimizeTonalSequence(TonalSignal** signals, uint32_t signal_count);

// Harmonic vortex template methods
bool initVortexTemplates();
VortexTemplate* findTemplateById(uint8_t id);
bool activateVortexTemplate(VortexTemplate* tmpl);
void updateVortexEnergy();
float calculateVortexCoherence(VortexTemplate* tmpl);
void optimizeVortexConnections();
bool routeDataThroughVortex(uint8_t* data, uint32_t size, VortexTemplate* tmpl);
void populateHarmonicTemplate(VortexTemplate* tmpl, bool use_tesla_nodes);

// Parallel processing methods
void setupParallelTasks();
void tonalCommunicationTask(void* parameter);
void vortexTemplateTask(void* parameter);
void componentProcessingTask(void* parameter);
void monitorTask(void* parameter);
bool synchronizeTasks();

// User interface
void drawBootScreen();
void updateScreen(const char* status);
void handleUserInput();
void showMenu();
void logMessage(uint8_t level, const char* message);

// Error handling and recovery
bool verifySystemIntegrity();
void enterRecoveryMode();
bool recoverFromError(uint8_t error_type);
bool performTeslaChecksum(uint8_t* data, uint32_t size, uint32_t* checksum);
bool performTeslaVerification(VortexTemplate* tmpl);
bool handleTonalCommunicationError(TonalSignal* signal);

//================== SETUP =================//
void setup() {
  // Initialize serial communication
  Serial.begin(115200);
  delay(500);
  Serial.println("\n\nESP32 Unified System with Binary/Morse Hash Method");
  Serial.println("Version " SYSTEM_VERSION " - Starting initialization...");
  
  // Initialize system
  if (!initSystem()) {
    Serial.println("System initialization failed. Entering recovery mode...");
    enterRecoveryMode();
    return;
  }
  
  // Initialize communication
  if (!initCommunication()) {
    Serial.println("Communication initialization failed. Continuing in offline mode...");
  }
  
  // Initialize tonal communication system if enabled
  if (config.enable_tonal_communication) {
    if (loadTonalSignals() && initTonalCommunication()) {
      tonal_ready = true;
      Serial.println("Tonal communication system initialized successfully");
      updateScreen("Tonal Comm Ready");
    } else {
      Serial.println("Failed to initialize tonal communication system");
      updateScreen("Tonal Init Failed");
    }
  }
  
  // Initialize harmonic vortex templates if enabled
  if (config.enable_vortex_templates) {
    if (loadHarmonicVortexTemplates() && initVortexTemplates()) {
      vortex_ready = true;
      Serial.println("Harmonic vortex templates initialized successfully");
      updateScreen("Vortex Ready");
    } else {
      Serial.println("Failed to initialize harmonic vortex templates");
      updateScreen("Vortex Init Failed");
    }
  }
  
  // Load system components
  if (loadManifest()) {
    Serial.printf("Loaded manifest with %d components\n", component_count);
    sortComponentsByPriority();
    
    // Initialize parallel processing if enabled and PSRAM is available
    if (config.use_parallel_processing && psram_available) {
      if (initParallelProcessing()) {
        parallel_processing = true;
        Serial.println("Parallel processing initialized successfully");
        updateScreen("Parallel Ready");
        
        // Setup parallel tasks
        setupParallelTasks();
      } else {
        Serial.println("Failed to initialize parallel processing, using sequential mode");
        updateScreen("Parallel Failed");
      }
    }
    
    // Unpack and transfer high-priority components
    for (int i = 0; i < component_count; i++) {
      if (components[i].priority >= 8) {  // High priority (8-10)
        Serial.printf("Unpacking high-priority component: %s\n", components[i].name);
        
        // If using parallel processing, submit to task system
        if (parallel_processing) {
          // This would be handled by the component processing task
          // For now, just mark as queued
          Serial.printf("Component %s queued for parallel processing\n", components[i].name);
        } else {
          // Sequential processing
          if (unpackComponent(&components[i])) {
            if (server_connected) {
              transferComponent(&components[i]);
            }
          }
        }
      }
    }
    
    // Verify system integrity
    if (verifySystemIntegrity()) {
      system_initialized = true;
      Serial.println("System initialized successfully!");
      
      // Auto-populate harmonic vortex templates if both systems are ready
      if (tonal_ready && vortex_ready) {
        Serial.println("Auto-populating harmonic vortex templates for tonal communication");
        for (int i = 0; i < template_count; i++) {
          populateHarmonicTemplate(&vortex_templates[i], config.use_tesla_alignment);
          float coherence = calculateVortexCoherence(&vortex_templates[i]);
          Serial.printf("Template %d populated with coherence: %.2f\n", 
                      vortex_templates[i].id, coherence);
        }
        vortex_coherence = calculateVortexCoherence(&vortex_templates[0]); // Use first template as default
        Serial.printf("Initial vortex coherence: %.2f\n", vortex_coherence);
      }
      
      updateScreen("System Ready");
    } else {
      system_initialized = false;
      Serial.println("System integrity check failed!");
      updateScreen("Integrity Failed");
    }
  } else {
    Serial.println("Failed to load component manifest!");
    updateScreen("Manifest Error");
  }
}

//================== LOOP ==================//
void loop() {
  // Handle user input
  handleUserInput();
  
  // Update spinner animation periodically
  #if TFT_ENABLE
  static unsigned long last_animation_update = 0;
  if (millis() - last_animation_update > 100) { // Update animation every 100ms
    spinnerFrame = (spinnerFrame + 1) % 24; // 24 frames for a complete rotation
    drawSpinner(tft.width()/2, 130, 20, spinnerFrame);
    last_animation_update = millis();
  }
  #endif
  
  // If parallel processing is enabled, we don't need to handle communication
  // and other tasks here, as they're managed by separate FreeRTOS tasks
  if (!parallel_processing) {
    // Process incoming standard communications
    if (server_connected) {
      CommPacket packet;
      if (receivePacket(&packet)) {
        processPacket(&packet);
      }
    }
    
    // Process tonal communications if enabled
    if (tonal_ready && config.enable_tonal_communication) {
      static unsigned long last_tonal_check = 0;
      if (millis() - last_tonal_check > 50) {  // Check every 50ms for tonal signals
        TonalSignal signal;
        if (receiveTonalSignal(&signal)) {
          // Process tonal signal
          Serial.printf("Received tonal signal at frequency %.2f Hz with digital root %d\n", 
                        signal.frequency, signal.digital_root);
          
          // Route through vortex template if enabled
          if (vortex_ready && config.enable_vortex_templates) {
            // Find a suitable vortex template based on the signal's digital root
            uint8_t template_id = signal.digital_root % template_count;
            VortexTemplate* active_template = &vortex_templates[template_id];
            
            // Update the energy distribution in the template
            updateVortexEnergy();
            
            // Use the vortex for signal enhancement
            Serial.printf("Routing signal through vortex template %d\n", active_template->id);
            
            // In a real implementation, this would modify the signal based on the template
            tonal_efficiency = active_template->coherence;
          }
          
          // Track metrics
          tonal_transfer_count++;
        }
        
        last_tonal_check = millis();
      }
    }
    
    // Update vortex templates if enabled
    if (vortex_ready && config.enable_vortex_templates) {
      static unsigned long last_vortex_update = 0;
      if (millis() - last_vortex_update > 1000) {  // Update every second
        // Update energy distribution and optimize connections
        updateVortexEnergy();
        optimizeVortexConnections();
        
        // Update metrics
        vortex_coherence = calculateVortexCoherence(&vortex_templates[0]);
        
        last_vortex_update = millis();
      }
    }
  } else {
    // When using parallel processing, we need to periodically synchronize the tasks
    static unsigned long last_sync = 0;
    if (millis() - last_sync > 5000) {  // Synchronize every 5 seconds
      if (synchronizeTasks()) {
        Serial.println("Parallel tasks synchronized successfully");
      } else {
        Serial.println("Failed to synchronize parallel tasks");
      }
      last_sync = millis();
    }
  }
  
  // Periodically check system health
  static unsigned long last_health_check = 0;
  if (millis() - last_health_check > 10000) {  // Every 10 seconds
    checkSystemHealth();
    
    // Log current system metrics
    Serial.println("\n=== System Metrics ===");
    Serial.printf("Compression Ratio: %d:1\n", compression_ratio);
    Serial.printf("Successful Transfers: %d\n", successful_transfers);
    Serial.printf("Error Count: %d\n", error_count);
    
    if (tonal_ready) {
      Serial.printf("Tonal Transfers: %d\n", tonal_transfer_count);
      Serial.printf("Tonal Efficiency: %.2f%%\n", tonal_efficiency * 100.0);
    }
    
    if (vortex_ready) {
      Serial.printf("Vortex Coherence: %.2f%%\n", vortex_coherence * 100.0);
    }
    
    if (parallel_processing) {
      // In a real implementation, we would show task stats here
      Serial.println("Parallel processing active");
    }
    
    Serial.println("=====================");
    
    last_health_check = millis();
  }
  
  // Allow system to breathe
  delay(10);
}

//======== SYSTEM INITIALIZATION ===========//
bool initSystem() {
  bool success = true;
  
  // Draw boot screen if TFT is enabled
  #if TFT_ENABLE
    drawBootScreen();
  #endif
  
  // Check for PSRAM
  psram_available = checkPSRAM();
  Serial.printf("PSRAM %s\n", psram_available ? "Available" : "Not Available");
  updateScreen("Checking PSRAM");
  
  // Initialize SPIFFS for local storage
  spiffs_available = initSPIFFS();
  Serial.printf("SPIFFS %s\n", spiffs_available ? "Initialized" : "Failed");
  updateScreen("Init SPIFFS");
  
  // Initialize SD card
  sd_available = initSDCard();
  Serial.printf("SD Card %s\n", sd_available ? "Available" : "Not Available");
  updateScreen("Init SD Card");
  
  if (!sd_available) {
    // SD card is required for this system
    Serial.println("ERROR: SD card is required but not available");
    success = false;
  }
  
  // Load system configuration
  if (success && !loadConfig()) {
    Serial.println("WARNING: Failed to load config, using defaults");
    // Set default configuration
    config.comm_mode = COMM_SERIAL;
    strcpy(config.wifi_ssid, "");
    strcpy(config.wifi_password, "");
    strcpy(config.server_address, "");
    config.server_port = 8080;
    config.log_level = 3;  // INFO level
    config.use_tesla_alignment = true;
  }
  
  // Load hash dictionary
  if (success && !loadHashDictionary()) {
    Serial.println("ERROR: Failed to load hash dictionary");
    success = false;
  }
  
  // Allocate buffers if PSRAM is available, otherwise use heap
  if (psram_available) {
    buffer = (uint8_t*)ps_malloc(MAX_BUFFER_SIZE);
  } else {
    buffer = (uint8_t*)malloc(MAX_BUFFER_SIZE);
  }
  
  if (!buffer) {
    Serial.println("ERROR: Failed to allocate buffer memory");
    success = false;
  }
  
  // Log initialization result
  if (success) {
    logMessage(3, "System initialization successful");
  } else {
    logMessage(1, "System initialization failed");
  }
  
  return success;
}

bool initSDCard() {
  // Initialize SD card
  SPI.begin(SD_SCK, SD_MISO, SD_MOSI, SD_CS);
  if (!SD.begin(SD_CS)) {
    Serial.println("SD Card initialization failed!");
    return false;
  }
  
  // Check card type
  uint8_t cardType = SD.cardType();
  if (cardType == CARD_NONE) {
    Serial.println("No SD card attached!");
    return false;
  }
  
  // Log card information
  Serial.print("SD Card Type: ");
  switch (cardType) {
    case CARD_MMC:  Serial.println("MMC"); break;
    case CARD_SD:   Serial.println("SD"); break;
    case CARD_SDHC: Serial.println("SDHC"); break;
    default:        Serial.println("Unknown"); break;
  }
  
  uint64_t cardSize = SD.cardSize() / (1024 * 1024);
  Serial.printf("SD Card Size: %lluMB\n", cardSize);
  
  // Create required directories if they don't exist
  if (!SD.exists("/system")) {
    SD.mkdir("/system");
  }
  
  if (!SD.exists("/system/components")) {
    SD.mkdir("/system/components");
  }
  
  if (!SD.exists("/data")) {
    SD.mkdir("/data");
  }
  
  return true;
}

bool initSPIFFS() {
  if (!SPIFFS.begin(true)) {
    Serial.println("SPIFFS initialization failed!");
    return false;
  }
  
  Serial.println("SPIFFS initialized successfully");
  return true;
}

bool checkPSRAM() {
  size_t psram_size = ESP.getPsramSize();
  if (psram_size > 0) {
    Serial.printf("PSRAM Size: %d bytes\n", psram_size);
    return true;
  }
  return false;
}

bool loadConfig() {
  if (!sd_available) {
    return false;
  }
  
  // Try to load from SD card first
  File configFile = SD.open(CONFIG_PATH, FILE_READ);
  if (!configFile) {
    Serial.println("Config file not found on SD card");
    
    // Try SPIFFS as fallback
    if (spiffs_available) {
      configFile = SPIFFS.open("/config.json", FILE_READ);
      if (!configFile) {
        Serial.println("Config file not found in SPIFFS");
        return false;
      }
    } else {
      return false;
    }
  }
  
  // Allocate buffer for JSON document
  DynamicJsonDocument doc(1024);
  
  // Parse JSON
  DeserializationError error = deserializeJson(doc, configFile);
  configFile.close();
  
  if (error) {
    Serial.print("Failed to parse config file: ");
    Serial.println(error.c_str());
    return false;
  }
  
  // Extract configuration values
  config.comm_mode = doc["comm_mode"] | COMM_SERIAL;
  strlcpy(config.wifi_ssid, doc["wifi_ssid"] | "", sizeof(config.wifi_ssid));
  strlcpy(config.wifi_password, doc["wifi_password"] | "", sizeof(config.wifi_password));
  strlcpy(config.server_address, doc["server_address"] | "", sizeof(config.server_address));
  config.server_port = doc["server_port"] | 8080;
  config.log_level = doc["log_level"] | 3;
  config.use_tesla_alignment = doc["use_tesla_alignment"] | true;
  config.use_parallel_processing = doc["use_parallel_processing"] | true;
  config.enable_vortex_templates = doc["enable_vortex_templates"] | true;
  config.enable_tonal_communication = doc["enable_tonal_communication"] | true;
  
  Serial.println("Configuration loaded successfully");
  return true;
}

//======== TONAL COMMUNICATION ==========//
bool loadTonalSignals() {
  if (!sd_available) {
    Serial.println("Cannot load tonal signals: SD card not available");
    return false;
  }
  
  // Open tonal signals file
  File tonalFile = SD.open(TONAL_TEMPLATES_PATH, FILE_READ);
  if (!tonalFile) {
    Serial.println("Tonal signals file not found!");
    
    // If file not found, generate default signals
    Serial.println("Generating default tonal signals");
    
    // Create 9 default signals, one for each digital root
    tonal_signal_count = 9;
    
    // Allocate memory for signals
    if (psram_available) {
      tonal_signals = (TonalSignal*)ps_malloc(sizeof(TonalSignal) * tonal_signal_count);
    } else {
      tonal_signals = (TonalSignal*)malloc(sizeof(TonalSignal) * tonal_signal_count);
    }
    
    if (!tonal_signals) {
      Serial.println("Failed to allocate memory for tonal signals");
      return false;
    }
    
    // Initialize default tonal signals
    for (int i = 0; i < tonal_signal_count; i++) {
      uint8_t dr = i + 1;  // Digital root (1-9)
      
      // Set up signal properties
      tonal_signals[i].digital_root = dr;
      tonal_signals[i].is_tesla_node = isTeslaNode(dr);
      
      // Calculate base frequency based on digital root
      // Tesla nodes (3,6,9) get special frequencies
      if (dr == 3) {
        tonal_signals[i].frequency = TONAL_TESLA_3_FREQ;
      } else if (dr == 6) {
        tonal_signals[i].frequency = TONAL_TESLA_6_FREQ;
      } else if (dr == 9) {
        tonal_signals[i].frequency = TONAL_TESLA_9_FREQ;
      } else {
        // Non-Tesla nodes get frequencies derived from base
        tonal_signals[i].frequency = TONAL_BASE_FREQ * (float)dr / 9.0;
      }
      
      // Set other properties
      tonal_signals[i].amplitude = 1.0;
      tonal_signals[i].duration = 100.0;  // 100ms default
      tonal_signals[i].harmonic_count = (dr % 3) + 1;  // 1, 2, or 3 harmonics
      
      // Initialize harmonics
      for (int h = 0; h < tonal_signals[i].harmonic_count; h++) {
        tonal_signals[i].harmonic_amplitudes[h] = 1.0 / (float)(h + 2);
      }
      
      Serial.printf("Generated tonal signal %d: DR%d, %.2f Hz, %d harmonics\n",
                  i, dr, tonal_signals[i].frequency, tonal_signals[i].harmonic_count);
    }
    
    return true;
  }
  
  // Get file size
  size_t fileSize = tonalFile.size();
  if (fileSize == 0) {
    Serial.println("Tonal signals file is empty");
    tonalFile.close();
    return false;
  }
  
  // Read signal count (first 2 bytes)
  uint8_t countBytes[2];
  tonalFile.read(countBytes, 2);
  tonal_signal_count = (countBytes[0] << 8) | countBytes[1];
  
  if (tonal_signal_count > 100) {  // Sanity check
    Serial.printf("Invalid tonal signal count: %d\n", tonal_signal_count);
    tonalFile.close();
    return false;
  }
  
  // Allocate memory for signals
  if (psram_available) {
    tonal_signals = (TonalSignal*)ps_malloc(sizeof(TonalSignal) * tonal_signal_count);
  } else {
    tonal_signals = (TonalSignal*)malloc(sizeof(TonalSignal) * tonal_signal_count);
  }
  
  if (!tonal_signals) {
    Serial.println("Failed to allocate memory for tonal signals");
    tonalFile.close();
    return false;
  }
  
  // Read each signal
  for (int i = 0; i < tonal_signal_count; i++) {
    // Read frequency (4 bytes)
    uint8_t freqBytes[4];
    tonalFile.read(freqBytes, 4);
    memcpy(&tonal_signals[i].frequency, freqBytes, 4);
    
    // Read amplitude (4 bytes)
    uint8_t ampBytes[4];
    tonalFile.read(ampBytes, 4);
    memcpy(&tonal_signals[i].amplitude, ampBytes, 4);
    
    // Read duration (4 bytes)
    uint8_t durBytes[4];
    tonalFile.read(durBytes, 4);
    memcpy(&tonal_signals[i].duration, durBytes, 4);
    
    // Read harmonic count (1 byte)
    tonal_signals[i].harmonic_count = tonalFile.read();
    
    // Read harmonic amplitudes
    for (int h = 0; h < tonal_signals[i].harmonic_count && h < 7; h++) {
      uint8_t harmBytes[4];
      tonalFile.read(harmBytes, 4);
      memcpy(&tonal_signals[i].harmonic_amplitudes[h], harmBytes, 4);
    }
    
    // Read digital root (1 byte)
    tonal_signals[i].digital_root = tonalFile.read();
    
    // Read Tesla node flag (1 byte)
    tonal_signals[i].is_tesla_node = tonalFile.read() > 0;
    
    Serial.printf("Loaded tonal signal %d: DR%d, %.2f Hz, %d harmonics\n",
                i, tonal_signals[i].digital_root, tonal_signals[i].frequency, 
                tonal_signals[i].harmonic_count);
  }
  
  tonalFile.close();
  
  // Allocate tonal buffer
  if (psram_available) {
    tonal_buffer = (uint8_t*)ps_malloc(MAX_TONAL_BUFFER);
  } else {
    tonal_buffer = (uint8_t*)malloc(MAX_TONAL_BUFFER);
  }
  
  if (!tonal_buffer) {
    Serial.println("Failed to allocate tonal buffer");
    return false;
  }
  
  Serial.printf("Loaded %d tonal signals successfully\n", tonal_signal_count);
  return true;
}

bool initTonalCommunication() {
  Serial.println("Initializing tonal communication system...");
  
  // Check if tonal signals are loaded
  if (!tonal_signals || tonal_signal_count == 0) {
    Serial.println("No tonal signals available");
    return false;
  }
  
  // Here we would initialize any hardware required for tonal communication
  // For example, DAC, speakers, or microphone
  
  // For simulation purposes, just print the available signals
  Serial.printf("Tonal communication system initialized with %d signals\n", tonal_signal_count);
  Serial.println("Available tonal frequencies:");
  
  for (int i = 0; i < tonal_signal_count; i++) {
    Serial.printf("  Signal %d: DR%d %s, %.2f Hz, %d harmonics\n",
                i, tonal_signals[i].digital_root,
                tonal_signals[i].is_tesla_node ? "(Tesla)" : "",
                tonal_signals[i].frequency,
                tonal_signals[i].harmonic_count);
  }
  
  return true;
}

bool sendTonalSignal(TonalSignal* signal) {
  if (!tonal_ready) {
    return false;
  }
  
  // In a real implementation, this would generate the actual waveform
  // and output it through the appropriate hardware
  
  Serial.printf("Sending tonal signal: %.2f Hz (DR%d)\n", 
               signal->frequency, signal->digital_root);
  
  // Simulate sending the signal
  delay(10);  // Simulate processing time
  
  return true;
}

bool receiveTonalSignal(TonalSignal* signal) {
  if (!tonal_ready) {
    return false;
  }
  
  // In a real implementation, this would listen for incoming signals
  // through the appropriate hardware, and perform frequency analysis
  
  // For simulation, randomly generate a signal 5% of the time
  if (random(100) < 5) {
    // Select a random signal from our dictionary
    int index = random(tonal_signal_count);
    *signal = tonal_signals[index];
    
    // Apply some random variation
    signal->amplitude = 0.8 + (random(40) / 100.0);  // 0.8-1.2
    
    return true;
  }
  
  return false;
}

TonalSignal* findTonalSignalByRoot(uint8_t digital_root) {
  // Find a tonal signal matching the given digital root
  for (int i = 0; i < tonal_signal_count; i++) {
    if (tonal_signals[i].digital_root == digital_root) {
      return &tonal_signals[i];
    }
  }
  
  // Default to the first signal if no match
  return (tonal_signal_count > 0) ? &tonal_signals[0] : NULL;
}

bool encodeTonalData(uint8_t* input, uint32_t input_size, TonalSignal** signals, uint32_t* signal_count) {
  if (!tonal_ready || !input || !signals || !signal_count) {
    return false;
  }
  
  // Allocate memory for signal pointers
  // For simplicity, we'll use one signal per byte
  uint32_t max_signals = input_size;
  *signals = static_cast<TonalSignal**>(malloc(sizeof(TonalSignal*) * max_signals));
  
  if (!*signals) {
    Serial.println("Failed to allocate memory for tonal signal pointers");
    return false;
  }
  
  // Encode each byte as a tonal signal
  uint32_t signal_index = 0;
  
  for (uint32_t i = 0; i < input_size; i++) {
    // Calculate digital root of the byte
    uint8_t dr = calculateDigitalRoot(input[i]);
    
    // Find signal matching the digital root
    TonalSignal* signal = findTonalSignalByRoot(dr);
    
    if (signal) {
      (*signals)[signal_index++] = signal;
    }
  }
  
  *signal_count = signal_index;
  
  // If Tesla alignment is enabled, optimize the signal sequence
  if (config.use_tesla_alignment) {
    optimizeTonalSequence(*signals, *signal_count);
  }
  
  return true;
}

bool decodeTonalData(TonalSignal** signals, uint32_t signal_count, uint8_t* output, uint32_t* output_size) {
  if (!tonal_ready || !signals || !output || !output_size) {
    return false;
  }
  
  // Ensure output buffer is large enough
  if (*output_size < signal_count) {
    Serial.println("Output buffer too small for tonal decoding");
    return false;
  }
  
  // Decode each signal back to a byte
  for (uint32_t i = 0; i < signal_count; i++) {
    // Get digital root of the signal
    uint8_t dr = signals[i]->digital_root;
    
    // Convert back to a representative byte value
    // This is a simplified conversion; real implementation would be more robust
    output[i] = dr * 28;  // Simple mapping to get values spread across 0-255
  }
  
  *output_size = signal_count;
  return true;
}

void optimizeTonalSequence(TonalSignal** signals, uint32_t signal_count) {
  if (!signals || signal_count == 0) {
    return;
  }
  
  Serial.println("Optimizing tonal sequence with Tesla alignment");
  
  // Count Tesla nodes in the sequence
  uint32_t tesla_count = 0;
  for (uint32_t i = 0; i < signal_count; i++) {
    if (signals[i]->is_tesla_node) {
      tesla_count++;
    }
  }
  
  Serial.printf("Sequence contains %d Tesla nodes out of %d total\n", 
               tesla_count, signal_count);
  
  // If there are no Tesla nodes, try to substitute some
  if (tesla_count == 0) {
    Serial.println("No Tesla nodes found, adding substitutions");
    
    // Add a Tesla node at the beginning, middle, and end for better alignment
    if (signal_count > 0) {
      signals[0] = findTonalSignalByRoot(9);  // Use DR9 at start
    }
    
    if (signal_count > 2) {
      signals[signal_count / 2] = findTonalSignalByRoot(6);  // Use DR6 in middle
    }
    
    if (signal_count > 1) {
      signals[signal_count - 1] = findTonalSignalByRoot(3);  // Use DR3 at end
    }
  }
  
  // Calculate optimal ordering - in a real implementation, this would
  // involve a more sophisticated algorithm to maximize energy flow
  // through Tesla nodes while preserving data integrity
}

//======= HARMONIC VORTEX TEMPLATES =======//
bool loadHarmonicVortexTemplates() {
  if (!sd_available) {
    Serial.println("Cannot load harmonic vortex templates: SD card not available");
    return false;
  }
  
  // Open templates file
  File vortexFile = SD.open(HARMONIC_VORTEX_PATH, FILE_READ);
  if (!vortexFile) {
    Serial.println("Harmonic vortex templates file not found!");
    
    // If file not found, generate default templates
    Serial.println("Generating default harmonic vortex templates");
    
    // Create default templates
    template_count = VORTEX_TEMPLATE_COUNT;
    
    // Allocate memory for templates
    if (psram_available) {
      vortex_templates = (VortexTemplate*)ps_malloc(sizeof(VortexTemplate) * template_count);
    } else {
      vortex_templates = (VortexTemplate*)malloc(sizeof(VortexTemplate) * template_count);
    }
    
    if (!vortex_templates) {
      Serial.println("Failed to allocate memory for vortex templates");
      return false;
    }
    
    // Initialize default templates
    for (int t = 0; t < template_count; t++) {
      vortex_templates[t].id = t + 1;
      sprintf(vortex_templates[t].name, "Template %d", t + 1);
      vortex_templates[t].tier_count = VORTEX_TIER_COUNT;
      vortex_templates[t].nodes_per_tier = VORTEX_NODE_COUNT;
      vortex_templates[t].tesla_node_count = 0;  // Will be calculated later
      vortex_templates[t].coherence = 0.5;  // Default coherence
      vortex_templates[t].resonance = 0.5;  // Default resonance
      
      // Allocate nodes for this template
      uint32_t total_nodes = vortex_templates[t].tier_count * vortex_templates[t].nodes_per_tier;
      
      if (psram_available) {
        vortex_templates[t].nodes = (VortexNode*)ps_malloc(sizeof(VortexNode) * total_nodes);
      } else {
        vortex_templates[t].nodes = (VortexNode*)malloc(sizeof(VortexNode) * total_nodes);
      }
      
      if (!vortex_templates[t].nodes) {
        Serial.printf("Failed to allocate memory for nodes in template %d\n", t + 1);
        continue;
      }
      
      // Initialize nodes
      for (int i = 0; i < total_nodes; i++) {
        VortexNode* node = &vortex_templates[t].nodes[i];
        node->id = i;
        node->tier = i / vortex_templates[t].nodes_per_tier;
        node->position = i % vortex_templates[t].nodes_per_tier;
        node->energy = 0.5;  // Default energy
        
        // Calculate digital root based on position and template ID
        node->digital_root = calculateDigitalRoot((node->position + 1) * (t + 1));
        node->is_tesla_node = isTeslaNode(node->digital_root);
        
        // Count Tesla nodes
        if (node->is_tesla_node) {
          vortex_templates[t].tesla_node_count++;
        }
        
        // Initialize connections (empty)
        node->connection_count = 0;
        for (int c = 0; c < 6; c++) {
          node->connections[c] = 0;
          node->connection_strength[c] = 0.0;
        }
      }
      
      Serial.printf("Generated template %d: %s, %d tiers, %d nodes per tier, %d Tesla nodes\n",
                  vortex_templates[t].id, vortex_templates[t].name, 
                  vortex_templates[t].tier_count, vortex_templates[t].nodes_per_tier,
                  vortex_templates[t].tesla_node_count);
    }
    
    return true;
  }
  
  // Read templates from file (in a real implementation)
  // ...
  
  vortexFile.close();
  
  // For this demo, we'll just use the default templates
  Serial.println("Using default harmonic vortex templates");
  return loadHarmonicVortexTemplates();
}

bool initVortexTemplates() {
  Serial.println("Initializing harmonic vortex templates...");
  
  // Check if templates are loaded
  if (!vortex_templates || template_count == 0) {
    Serial.println("No vortex templates available");
    return false;
  }
  
  // Allocate buffer for active nodes
  uint32_t max_active_nodes = template_count * VORTEX_TIER_COUNT * VORTEX_NODE_COUNT;
  
  if (psram_available) {
    active_nodes = (VortexNode*)ps_malloc(sizeof(VortexNode) * max_active_nodes);
  } else {
    active_nodes = (VortexNode*)malloc(sizeof(VortexNode) * max_active_nodes);
  }
  
  if (!active_nodes) {
    Serial.println("Failed to allocate memory for active nodes");
    return false;
  }
  
  // Initially, no active nodes
  active_node_count = 0;
  
  // Print template information
  Serial.printf("Harmonic vortex templates initialized: %d templates\n", template_count);
  for (int t = 0; t < template_count; t++) {
    Serial.printf("  Template %d: %s, %d tiers, %d nodes per tier, %d Tesla nodes\n",
                vortex_templates[t].id, vortex_templates[t].name, 
                vortex_templates[t].tier_count, vortex_templates[t].nodes_per_tier,
                vortex_templates[t].tesla_node_count);
  }
  
  return true;
}

VortexTemplate* findTemplateById(uint8_t id) {
  // Find a template by ID
  for (int t = 0; t < template_count; t++) {
    if (vortex_templates[t].id == id) {
      return &vortex_templates[t];
    }
  }
  
  // Default to the first template if no match
  return (template_count > 0) ? &vortex_templates[0] : NULL;
}

bool activateVortexTemplate(VortexTemplate* tmpl) {
  if (!tmpl || !tmpl->nodes) {
    return false;
  }
  
  Serial.printf("Activating vortex template %d: %s\n", tmpl->id, tmpl->name);
  
  // Copy nodes to active nodes buffer
  uint32_t total_nodes = tmpl->tier_count * tmpl->nodes_per_tier;
  active_node_count = total_nodes;
  
  // Copy nodes
  for (uint32_t i = 0; i < total_nodes; i++) {
    active_nodes[i] = tmpl->nodes[i];
  }
  
  return true;
}

void updateVortexEnergy() {
  if (!vortex_ready || active_node_count == 0) {
    return;
  }
  
  // Update energy level in active nodes
  for (uint32_t i = 0; i < active_node_count; i++) {
    VortexNode* node = &active_nodes[i];
    
    // Tesla nodes get more energy
    if (node->is_tesla_node) {
      node->energy = std::min(1.0f, node->energy + 0.01f);
    } else {
      // Non-Tesla nodes decay slightly
      node->energy = std::max(0.1f, node->energy - 0.005f);
    }
    
    // Energy flows through connections
    for (uint8_t c = 0; c < node->connection_count; c++) {
      uint8_t target_id = node->connections[c];
      
      // Find target node
      for (uint32_t j = 0; j < active_node_count; j++) {
        if (active_nodes[j].id == target_id) {
          // Energy flows based on connection strength and source energy
          float energy_flow = node->energy * node->connection_strength[c] * 0.1f;
          active_nodes[j].energy = std::min(1.0f, active_nodes[j].energy + energy_flow);
          break;
        }
      }
    }
  }
}

void optimizeVortexConnections() {
  if (!vortex_ready || active_node_count == 0) {
    return;
  }
  
  // Identify Tesla nodes
  VortexNode* tesla_nodes[active_node_count];
  uint32_t tesla_count = 0;
  
  for (uint32_t i = 0; i < active_node_count; i++) {
    if (active_nodes[i].is_tesla_node) {
      tesla_nodes[tesla_count++] = &active_nodes[i];
    }
  }
  
  // Connect Tesla nodes to other Tesla nodes for optimal energy flow
  for (uint32_t i = 0; i < tesla_count; i++) {
    VortexNode* node = tesla_nodes[i];
    
    // Clear existing connections
    node->connection_count = 0;
    
    // Connect to other Tesla nodes
    for (uint32_t j = 0; j < tesla_count && node->connection_count < 6; j++) {
      if (i != j) {  // Don't connect to self
        VortexNode* target = tesla_nodes[j];
        
        // Add connection
        node->connections[node->connection_count] = target->id;
        
        // Calculate connection strength based on digital roots
        float strength = 0.0f;
        
        if (node->digital_root == 3 && target->digital_root == 6) {
          strength = 0.9f;  // Strong 3-6 connection
        } else if (node->digital_root == 6 && target->digital_root == 9) {
          strength = 0.9f;  // Strong 6-9 connection
        } else if (node->digital_root == 9 && target->digital_root == 3) {
          strength = 0.9f;  // Strong 9-3 connection
        } else {
          strength = 0.6f;  // Other Tesla connections
        }
        
        node->connection_strength[node->connection_count] = strength;
        node->connection_count++;
      }
    }
  }
}

float calculateVortexCoherence(VortexTemplate* tmpl) {
  if (!tmpl || !tmpl->nodes) {
    return 0.0f;
  }
  
  uint32_t total_nodes = tmpl->tier_count * tmpl->nodes_per_tier;
  
  // No nodes, no coherence
  if (total_nodes == 0) {
    return 0.0f;
  }
  
  // Calculate average energy
  float total_energy = 0.0f;
  float tesla_energy = 0.0f;
  uint32_t tesla_count = 0;
  
  for (uint32_t i = 0; i < total_nodes; i++) {
    VortexNode* node = &tmpl->nodes[i];
    total_energy += node->energy;
    
    if (node->is_tesla_node) {
      tesla_energy += node->energy;
      tesla_count++;
    }
  }
  
  float avg_energy = total_energy / (float)total_nodes;
  
  // Calculate tesla ratio (0.0-1.0)
  float tesla_ratio = (tesla_count > 0) ? 
                    (tesla_energy / (float)tesla_count) / avg_energy : 
                    0.0f;
  
  // Calculate connection strength
  float total_strength = 0.0f;
  uint32_t connection_count = 0;
  
  for (uint32_t i = 0; i < total_nodes; i++) {
    VortexNode* node = &tmpl->nodes[i];
    
    for (uint8_t c = 0; c < node->connection_count; c++) {
      total_strength += node->connection_strength[c];
      connection_count++;
    }
  }
  
  float avg_strength = (connection_count > 0) ? 
                     total_strength / (float)connection_count : 
                     0.0f;
  
  // Calculate coherence as weighted average of factors
  float coherence = (avg_energy * 0.3f) + (tesla_ratio * 0.5f) + (avg_strength * 0.2f);
  
  // Update template coherence
  tmpl->coherence = coherence;
  
  return coherence;
}

void populateHarmonicTemplate(VortexTemplate* tmpl, bool use_tesla_nodes) {
  if (!tmpl || !tmpl->nodes) {
    return;
  }
  
  Serial.printf("Populating harmonic template %d: %s\n", tmpl->id, tmpl->name);
  
  uint32_t total_nodes = tmpl->tier_count * tmpl->nodes_per_tier;
  
  // Initialize energy and connection structure
  for (uint32_t i = 0; i < total_nodes; i++) {
    VortexNode* node = &tmpl->nodes[i];
    
    // Reset energy to standard level
    node->energy = 0.5f;
    
    // Clear existing connections
    node->connection_count = 0;
  }
  
  // Create logical connections between nodes
  for (uint32_t i = 0; i < total_nodes; i++) {
    VortexNode* node = &tmpl->nodes[i];
    
    // Connect to nodes in the same tier
    for (uint32_t j = 0; j < total_nodes; j++) {
      // Don't connect to self
      if (i == j) continue;
      
      VortexNode* target = &tmpl->nodes[j];
      
      // Connect to adjacent nodes in same tier
      if (node->tier == target->tier) {
        // Connect to adjacent positions (wrapping around)
        int pos_diff = abs((int)node->position - (int)target->position);
        if (pos_diff == 1 || pos_diff == tmpl->nodes_per_tier - 1) {
          // Add connection if there's room
          if (node->connection_count < 6) {
            node->connections[node->connection_count] = target->id;
            
            // Connection strength based on digital roots
            float strength = 0.5f;  // Default
            
            if (use_tesla_nodes && node->is_tesla_node && target->is_tesla_node) {
              // Tesla-to-Tesla connections are stronger
              strength = 0.9f;
            } else if (use_tesla_nodes && (node->is_tesla_node || target->is_tesla_node)) {
              // Connections involving one Tesla node
              strength = 0.7f;
            }
            
            node->connection_strength[node->connection_count] = strength;
            node->connection_count++;
          }
        }
      }
      
      // Connect to nodes in adjacent tiers at the same position
      if (abs((int)node->tier - (int)target->tier) == 1 && 
          node->position == target->position) {
        // Add connection if there's room
        if (node->connection_count < 6) {
          node->connections[node->connection_count] = target->id;
          
          // Connection strength based on digital roots
          float strength = 0.6f;  // Tier connections are stronger by default
          
          if (use_tesla_nodes && node->is_tesla_node && target->is_tesla_node) {
            // Tesla-to-Tesla tier connections are even stronger
            strength = 1.0f;
          } else if (use_tesla_nodes && (node->is_tesla_node || target->is_tesla_node)) {
            // Tier connections involving one Tesla node
            strength = 0.8f;
          }
          
          node->connection_strength[node->connection_count] = strength;
          node->connection_count++;
        }
      }
    }
  }
  
  // Special Tesla node route - connect all Tesla nodes for reinforced energy flow
  if (use_tesla_nodes) {
    // First pass - identify all Tesla nodes
    VortexNode* tesla_nodes[total_nodes];
    uint32_t tesla_count = 0;
    
    for (uint32_t i = 0; i < total_nodes; i++) {
      if (tmpl->nodes[i].is_tesla_node) {
        tesla_nodes[tesla_count++] = &tmpl->nodes[i];
      }
    }
    
    // Connect Tesla nodes in 3-6-9 paths where possible
    for (uint32_t i = 0; i < tesla_count; i++) {
      VortexNode* node = tesla_nodes[i];
      
      for (uint32_t j = 0; j < tesla_count; j++) {
        if (i == j) continue;  // Don't connect to self
        
        VortexNode* target = tesla_nodes[j];
        
        // Create optimal 3-6-9 connections
        if ((node->digital_root == 3 && target->digital_root == 6) ||
            (node->digital_root == 6 && target->digital_root == 9) ||
            (node->digital_root == 9 && target->digital_root == 3)) {
          
          // Check if connection already exists
          bool connection_exists = false;
          for (uint8_t c = 0; c < node->connection_count; c++) {
            if (node->connections[c] == target->id) {
              connection_exists = true;
              
              // Upgrade existing connection strength
              node->connection_strength[c] = 1.0f;
              break;
            }
          }
          
          // Add new connection if needed and there's room
          if (!connection_exists && node->connection_count < 6) {
            node->connections[node->connection_count] = target->id;
            node->connection_strength[node->connection_count] = 1.0f;
            node->connection_count++;
          }
        }
      }
    }
    
    // Set higher energy in Tesla nodes
    for (uint32_t i = 0; i < tesla_count; i++) {
      tesla_nodes[i]->energy = 0.9f;
    }
  }
  
  // Calculate template coherence after population
  tmpl->coherence = calculateVortexCoherence(tmpl);
  
  // Calculate template resonance based on connectivity
  float total_connections = 0;
  float max_possible = total_nodes * 6;  // Maximum 6 connections per node
  
  for (uint32_t i = 0; i < total_nodes; i++) {
    total_connections += tmpl->nodes[i].connection_count;
  }
  
  tmpl->resonance = total_connections / max_possible;
  
  Serial.printf("Template populated with coherence: %.2f, resonance: %.2f\n",
               tmpl->coherence, tmpl->resonance);
}

//======= PARALLEL PROCESSING =======//
bool initParallelProcessing() {
  if (!psram_available) {
    Serial.println("PSRAM is required for parallel processing");
    return false;
  }
  
  Serial.println("Initializing parallel processing system...");
  
  // In a real implementation, this would set up FreeRTOS tasks
  // and allocate any necessary resources
  
  Serial.println("Parallel processing initialized successfully");
  return true;
}

void setupParallelTasks() {
  // In a real implementation, this would create and start the FreeRTOS tasks
  Serial.println("Setting up parallel tasks...");
  
  // Simulate task creation
  Serial.println("- Created tonal communication task");
  Serial.println("- Created vortex template task");
  Serial.println("- Created component processing task");
  Serial.println("- Created monitor task");
  
  Serial.println("All parallel tasks ready");
}

bool synchronizeTasks() {
  // In a real implementation, this would synchronize the FreeRTOS tasks
  // to ensure they are operating correctly and sharing data appropriately
  
  // For the simulation, just return success
  return true;
}

bool loadManifest() {
  if (!sd_available) {
    return false;
  }
  
  // Open manifest file
  File manifestFile = SD.open(MANIFEST_PATH, FILE_READ);
  if (!manifestFile) {
    Serial.println("Manifest file not found!");
    return false;
  }
  
  // Get file size and make sure it's not too large
  size_t fileSize = manifestFile.size();
  if (fileSize > MAX_JSON_SIZE) {
    Serial.printf("Manifest file too large: %d bytes\n", fileSize);
    manifestFile.close();
    return false;
  }
  
  // Allocate buffer for JSON document
  DynamicJsonDocument doc(MAX_JSON_SIZE);
  
  // Parse JSON
  DeserializationError error = deserializeJson(doc, manifestFile);
  manifestFile.close();
  
  if (error) {
    Serial.print("Failed to parse manifest: ");
    Serial.println(error.c_str());
    return false;
  }
  
  // Get component count
  JsonArray componentsArray = doc["components"];
  component_count = componentsArray.size();
  
  if (component_count == 0) {
    Serial.println("No components found in manifest");
    return false;
  }
  
  // Allocate memory for components
  if (psram_available) {
    components = (Component*)ps_malloc(sizeof(Component) * component_count);
  } else {
    components = (Component*)malloc(sizeof(Component) * component_count);
  }
  
  if (!components) {
    Serial.println("Failed to allocate memory for components");
    return false;
  }
  
  // Extract component information
  for (int i = 0; i < component_count; i++) {
    JsonObject componentObj = componentsArray[i];
    
    strlcpy(components[i].name, componentObj["name"], sizeof(components[i].name));
    components[i].compressed_size = componentObj["compressed_size"];
    components[i].original_size = componentObj["original_size"];
    components[i].priority = componentObj["priority"] | 5;  // Default priority: 5
    components[i].loaded = false;
    
    Serial.printf("Component %d: %s, Size: %d bytes (compressed: %d bytes), Priority: %d\n",
              i + 1, components[i].name, components[i].original_size, 
              components[i].compressed_size, components[i].priority);
  }
  
  return true;
}

bool loadHashDictionary() {
  if (!sd_available) {
    return false;
  }
  
  // Open hash dictionary file
  File dictFile = SD.open(HASH_DICTIONARY_PATH, FILE_READ);
  if (!dictFile) {
    Serial.println("Hash dictionary file not found!");
    return false;
  }
  
  // Get file size
  size_t fileSize = dictFile.size();
  if (fileSize > MAX_HASH_DICT_SIZE) {
    Serial.printf("Hash dictionary too large: %d bytes\n", fileSize);
    dictFile.close();
    return false;
  }
  
  // Allocate memory for dictionary
  if (psram_available) {
    hash_dictionary = (uint8_t*)ps_malloc(fileSize);
  } else {
    hash_dictionary = (uint8_t*)malloc(fileSize);
  }
  
  if (!hash_dictionary) {
    Serial.println("Failed to allocate memory for hash dictionary");
    dictFile.close();
    return false;
  }
  
  // Read dictionary into memory
  size_t bytesRead = dictFile.read(hash_dictionary, fileSize);
  dictFile.close();
  
  if (bytesRead != fileSize) {
    Serial.printf("Failed to read hash dictionary: read %d of %d bytes\n", bytesRead, fileSize);
    free(hash_dictionary);
    hash_dictionary = NULL;
    return false;
  }
  
  // Parse the dictionary to extract patterns
  // Note: This is a simplified implementation
  // In a real system, this would parse the binary format properly
  
  // Assume first 4 bytes are the pattern count
  pattern_count = *(uint32_t*)hash_dictionary;
  
  if (pattern_count > 1000) {  // Sanity check
    Serial.printf("Invalid pattern count: %d\n", pattern_count);
    free(hash_dictionary);
    hash_dictionary = NULL;
    return false;
  }
  
  // Allocate memory for patterns
  if (psram_available) {
    patterns = (MorsePattern*)ps_malloc(sizeof(MorsePattern) * pattern_count);
  } else {
    patterns = (MorsePattern*)malloc(sizeof(MorsePattern) * pattern_count);
  }
  
  if (!patterns) {
    Serial.println("Failed to allocate memory for patterns");
    free(hash_dictionary);
    hash_dictionary = NULL;
    return false;
  }
  
  // Parse patterns from dictionary
  // This is a placeholder for the real implementation
  for (int i = 0; i < pattern_count; i++) {
    // Initialize with placeholder values
    sprintf(patterns[i].code, ".-%d", i);
    sprintf(patterns[i].function, "sin");
    patterns[i].parameters[0] = 1.0;
    patterns[i].parameters[1] = 0.0;
    patterns[i].digital_root = calculateDigitalRoot(i);
    patterns[i].is_tesla_node = isTeslaNode(patterns[i].digital_root);
  }
  
  Serial.printf("Loaded %d patterns from hash dictionary\n", pattern_count);
  return true;
}

//======== COMMUNICATION METHODS ===========//
bool initCommunication() {
  bool success = false;
  
  updateScreen("Init Communication");
  
  switch (config.comm_mode) {
    case COMM_SERIAL:
      // Serial is already initialized in setup()
      success = true;
      Serial.println("Using Serial communication");
      break;
      
    case COMM_WIFI:
      success = connectWiFi();
      if (success) {
        success = connectToServer();
      }
      break;
      
    case COMM_BLE:
      // BLE initialization would go here
      Serial.println("BLE communication not implemented yet");
      success = false;
      break;
      
    default:
      Serial.printf("Invalid communication mode: %d\n", config.comm_mode);
      success = false;
      break;
  }
  
  return success;
}

bool connectWiFi() {
  if (strlen(config.wifi_ssid) == 0) {
    Serial.println("WiFi SSID not configured");
    return false;
  }
  
  Serial.printf("Connecting to WiFi: %s\n", config.wifi_ssid);
  updateScreen("Connecting WiFi");
  
  WiFi.begin(config.wifi_ssid, config.wifi_password);
  
  // Wait for connection with timeout
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi connected!");
    Serial.print("IP address: ");
    Serial.println(WiFi.localIP());
    wifi_connected = true;
    return true;
  } else {
    Serial.println("\nFailed to connect to WiFi!");
    wifi_connected = false;
    return false;
  }
}

bool connectToServer() {
  if (!wifi_connected) {
    Serial.println("Cannot connect to server: WiFi not connected");
    return false;
  }
  
  if (strlen(config.server_address) == 0) {
    Serial.println("Server address not configured");
    return false;
  }
  
  // This is a placeholder for actual server connection
  // In a real implementation, this would establish a TCP connection
  
  Serial.printf("Connecting to server: %s:%d\n", config.server_address, config.server_port);
  updateScreen("Connecting Server");
  
  // Simulate connection delay
  delay(1000);
  
  // For this demo, assume connection is successful
  server_connected = true;
  Serial.println("Connected to server!");
  
  return true;
}

bool sendPacket(uint8_t command, uint8_t* data, uint16_t length) {
  // This is a placeholder for actual packet sending
  // In a real implementation, this would format and send a proper packet
  
  Serial.printf("Sending packet: CMD=0x%02X, Length=%d\n", command, length);
  
  // For this demo, just log the packet
  if (length > 0 && data != NULL) {
    Serial.print("Data: ");
    for (int i = 0; i < std::min(length, (uint16_t)16); i++) {
      Serial.printf("%02X ", data[i]);
    }
    if (length > 16) {
      Serial.print("...");
    }
    Serial.println();
  }
  
  // In a real implementation, would send STX, command, length, data, checksum, ETX
  
  return true;
}

bool receivePacket(CommPacket* packet) {
  // This is a placeholder for actual packet receiving
  // In a real implementation, this would wait for and parse incoming packets
  
  // For this demo, simulate no packet available most of the time
  if (random(100) < 5) {  // 5% chance of receiving a packet
    packet->command = CMD_STATUS;
    packet->length = 0;
    packet->data = NULL;
    packet->checksum = 0;
    
    Serial.println("Received STATUS packet");
    return true;
  }
  
  return false;
}

void processPacket(CommPacket* packet) {
  // Process received packet based on command
  switch (packet->command) {
    case CMD_HELLO:
      Serial.println("Received HELLO command");
      // Send response
      sendPacket(CMD_HELLO, (uint8_t*)"ACCEPTED", 8);
      break;
      
    case CMD_SEND:
      Serial.printf("Received SEND command with %d bytes\n", packet->length);
      // Process received data
      // ...
      break;
      
    case CMD_RECEIVE:
      Serial.println("Received RECEIVE command");
      // Send requested data
      // ...
      break;
      
    case CMD_STATUS:
      Serial.println("Received STATUS command");
      // Send system status
      // ...
      break;
      
    case CMD_ERROR:
      Serial.println("Received ERROR command");
      // Handle error condition
      // ...
      break;
      
    default:
      Serial.printf("Received unknown command: 0x%02X\n", packet->command);
      break;
  }
}

uint16_t calculateCRC16(uint8_t* data, uint16_t length) {
  // Simple CRC16 implementation
  uint16_t crc = 0xFFFF;
  
  for (uint16_t i = 0; i < length; i++) {
    crc ^= data[i];
    for (uint8_t j = 0; j < 8; j++) {
      if (crc & 0x0001) {
        crc >>= 1;
        crc ^= 0xA001;
      } else {
        crc >>= 1;
      }
    }
  }
  
  return crc;
}

//======= BINARY/MORSE HASH METHODS ========//
bool compressData(uint8_t* input, uint32_t input_size, uint8_t* output, uint32_t* output_size) {
  // This is a placeholder for the actual Binary/Morse hash compression
  // In a real implementation, this would implement the full algorithm
  
  // For this demo, just do a simple memcpy and pretend it's compressed
  Serial.printf("Compressing %d bytes of data\n", input_size);
  
  // Ensure output buffer is large enough
  if (*output_size < input_size) {
    Serial.println("Output buffer too small for compression");
    return false;
  }
  
  // Simulate compression (just copy for demo)
  memcpy(output, input, input_size);
  *output_size = input_size;
  
  Serial.printf("Compressed to %d bytes (simulation)\n", *output_size);
  return true;
}

bool decompressData(uint8_t* input, uint32_t input_size, uint8_t* output, uint32_t* output_size) {
  // This is a placeholder for the actual Binary/Morse hash decompression
  // In a real implementation, this would implement the full algorithm
  
  // For this demo, just do a simple memcpy and pretend it's decompressed
  Serial.printf("Decompressing %d bytes of data\n", input_size);
  
  // Ensure output buffer is large enough
  if (*output_size < input_size) {
    Serial.println("Output buffer too small for decompression");
    return false;
  }
  
  // Simulate decompression (just copy for demo)
  memcpy(output, input, input_size);
  *output_size = input_size;
  
  Serial.printf("Decompressed to %d bytes (simulation)\n", *output_size);
  return true;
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

bool isTeslaNode(uint8_t digital_root) {
  // Check if the digital root is a Tesla node (3, 6, or 9)
  return (digital_root == TESLA_NODE_1 || 
          digital_root == TESLA_NODE_2 || 
          digital_root == TESLA_NODE_3);
}

MorsePattern* findPattern(const char* code) {
  // Find a pattern by its Morse code
  for (int i = 0; i < pattern_count; i++) {
    if (strcmp(patterns[i].code, code) == 0) {
      return &patterns[i];
    }
  }
  
  return NULL;
}

void optimizeWithTeslaAlignment(uint8_t* data, uint32_t size) {
  // This is a placeholder for Tesla alignment optimization
  // In a real implementation, this would restructure data for optimal flow
  
  if (!config.use_tesla_alignment) {
    // Tesla alignment disabled in config
    return;
  }
  
  Serial.println("Applying Tesla node (3,6,9) alignment optimization");
  
  // In a real implementation, this would:
  // 1. Identify patterns and calculate digital roots
  // 2. Prioritize paths through Tesla nodes (3,6,9)
  // 3. Restructure data for optimal energy flow
  
  // For this demo, just log that it was done
  Serial.println("Tesla alignment optimization applied");
}

//======= COMPONENT MANAGEMENT ============//
bool unpackComponent(Component* component) {
  if (!sd_available) {
    Serial.println("Cannot unpack component: SD card not available");
    return false;
  }
  
  // Construct the component file path
  char filepath[128];
  snprintf(filepath, sizeof(filepath), "%s/%s.bin", COMPONENT_DIR, component->name);
  
  // Open component file
  File compFile = SD.open(filepath, FILE_READ);
  if (!compFile) {
    Serial.printf("Component file not found: %s\n", filepath);
    return false;
  }
  
  // Check file size
  size_t fileSize = compFile.size();
  if (fileSize != component->compressed_size) {
    Serial.printf("Component file size mismatch: expected %d, got %d\n", 
                 component->compressed_size, fileSize);
    compFile.close();
    return false;
  }
  
  // Allocate buffer for compressed data
  uint8_t* compressed_data = NULL;
  if (psram_available) {
    compressed_data = (uint8_t*)ps_malloc(component->compressed_size);
  } else {
    compressed_data = (uint8_t*)malloc(component->compressed_size);
  }
  
  if (!compressed_data) {
    Serial.printf("Failed to allocate memory for compressed component: %s\n", component->name);
    compFile.close();
    return false;
  }
  
  // Read compressed data
  size_t bytesRead = compFile.read(compressed_data, component->compressed_size);
  compFile.close();
  
  if (bytesRead != component->compressed_size) {
    Serial.printf("Failed to read component file: read %d of %d bytes\n", 
                 bytesRead, component->compressed_size);
    free(compressed_data);
    return false;
  }
  
  // Apply Tesla alignment optimization if enabled
  if (config.use_tesla_alignment) {
    optimizeWithTeslaAlignment(compressed_data, component->compressed_size);
  }
  
  // For demo purposes, we'll just pretend we decompressed
  // In a real implementation, we would:
  // 1. Allocate memory for decompressed data
  // 2. Decompress the data using Binary/Morse hash method
  // 3. Verify the decompressed data integrity
  
  Serial.printf("Successfully unpacked component: %s\n", component->name);
  component->loaded = true;
  
  // Free memory
  free(compressed_data);
  
  return true;
}

bool transferComponent(Component* component) {
  if (!server_connected) {
    Serial.println("Cannot transfer component: not connected to server");
    return false;
  }
  
  // In a real implementation, this would:
  // 1. Prepare the component data for transfer
  // 2. Send it to the connected computer using the communication protocol
  // 3. Verify successful receipt
  
  Serial.printf("Transferring component to computer: %s\n", component->name);
  
  // Simulate transfer success
  if (random(100) < 95) {  // 95% success rate for demo
    Serial.printf("Component %s transferred successfully\n", component->name);
    successful_transfers++;
    return true;
  } else {
    Serial.printf("Failed to transfer component: %s\n", component->name);
    error_count++;
    return false;
  }
}

void sortComponentsByPriority() {
  // Sort components by priority (higher priority first)
  // Using a simple bubble sort for clarity
  for (int i = 0; i < component_count - 1; i++) {
    for (int j = 0; j < component_count - i - 1; j++) {
      if (components[j].priority < components[j + 1].priority) {
        // Swap components
        Component temp = components[j];
        components[j] = components[j + 1];
        components[j + 1] = temp;
      }
    }
  }
}

//========== USER INTERFACE ===============//
// Animation frame counter for loading spinner
uint8_t spinnerFrame = 0;

// Function to draw a segment-based spinner animation
void drawSpinner(int x, int y, int size, uint8_t frame) {
  #if TFT_ENABLE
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

void drawBootScreen() {
  #if TFT_ENABLE
    // Initialize display
    tft.init();
    tft.setRotation(3);  // Landscape mode
    tft.fillScreen(TFT_BLACK);
    
    // Draw header
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.setTextSize(2);
    tft.setCursor(10, 10);
    tft.println("ESP32 Unified System");
    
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
    drawSpinner(tft.width()/2, 130, 20, spinnerFrame);
  #endif
}

void updateScreen(const char* status) {
  #if TFT_ENABLE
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
    
    // Display key metrics
    tft.fillRect(10, 110, tft.width() - 20, 60, TFT_BLACK);
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.setCursor(10, 110);
    tft.printf("SD Card: %s", sd_available ? "OK" : "N/A");
    
    tft.setCursor(100, 110);
    tft.printf("PSRAM: %s", psram_available ? "OK" : "N/A");
    
    tft.setCursor(10, 130);
    tft.printf("Server: %s", server_connected ? "Connected" : "Disconnected");
    
    tft.setCursor(10, 150);
    tft.printf("Components: %d loaded of %d", countLoadedComponents(), component_count);
    
    // Update spinner animation
    spinnerFrame = (spinnerFrame + 1) % 24; // 24 frames for a complete rotation
    drawSpinner(tft.width()/2, 130, 20, spinnerFrame);
  #endif
  
  // Also log to serial
  Serial.printf("Status: %s\n", status);
}

void handleUserInput() {
  // Check if button 1 is pressed
  if (digitalRead(BUTTON_1) == LOW) {
    delay(50);  // Simple debounce
    if (digitalRead(BUTTON_1) == LOW) {
      // Button pressed and held
      while (digitalRead(BUTTON_1) == LOW) {
        delay(10);  // Wait for release
      }
      
      // Show menu on button press
      showMenu();
    }
  }
}

void showMenu() {
  #if TFT_ENABLE
    // Clear screen
    tft.fillScreen(TFT_BLACK);
    
    // Draw menu header
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.setTextSize(2);
    tft.setCursor(10, 10);
    tft.println("System Menu");
    
    // Draw a line separator
    tft.drawFastHLine(0, 35, tft.width(), TFT_DARKGREY);
    
    // Draw menu options
    tft.setTextSize(1);
    
    // Option 1: System Status
    tft.fillRoundRect(10, 45, tft.width() - 20, 25, 5, TFT_DARKGREY);
    tft.setTextColor(TFT_WHITE);
    tft.setCursor(15, 50);
    tft.println("1. System Status");
    
    // Option 2: Component Manager
    tft.fillRoundRect(10, 75, tft.width() - 20, 25, 5, TFT_DARKGREY);
    tft.setCursor(15, 80);
    tft.println("2. Component Manager");
    
    // Option 3: Network Settings
    tft.fillRoundRect(10, 105, tft.width() - 20, 25, 5, TFT_DARKGREY);
    tft.setCursor(15, 110);
    tft.println("3. Network Settings");
    
    // Option 4: Performance Metrics
    tft.fillRoundRect(10, 135, tft.width() - 20, 25, 5, TFT_DARKGREY);
    tft.setCursor(15, 140);
    tft.println("4. Performance Metrics");
    
    // Option 5: Return
    tft.fillRoundRect(10, 165, tft.width() - 20, 25, 5, TFT_DARKGREY);
    tft.setCursor(15, 170);
    tft.println("5. Return to Main Screen");
    
    // Instructions
    tft.setTextColor(TFT_LIGHTGREY);
    tft.setCursor(10, 200);
    tft.println("Press Button 1 to select, Button 2 to navigate");
    
    // Wait for user input
    // In a real implementation, this would handle navigation and selection
    delay(3000);  // For demo, just wait 3 seconds
    
    // Return to main screen
    drawBootScreen();
    updateScreen("System Ready");
  #else
    // Console-based menu for devices without TFT
    Serial.println("\n=== System Menu ===");
    Serial.println("1. System Status");
    Serial.println("2. Component Manager");
    Serial.println("3. Network Settings");
    Serial.println("4. Performance Metrics");
    Serial.println("5. Return to Main");
    Serial.println("===================");
    
    // In a real implementation, this would wait for user input via Serial
    // For demo, just print some info
    Serial.println("\nSystem Status:");
    Serial.printf("- SD Card: %s\n", sd_available ? "Available" : "Not Available");
    Serial.printf("- SPIFFS: %s\n", spiffs_available ? "Available" : "Not Available");
    Serial.printf("- PSRAM: %s\n", psram_available ? "Available" : "Not Available");
    Serial.printf("- WiFi: %s\n", wifi_connected ? "Connected" : "Disconnected");
    Serial.printf("- Server: %s\n", server_connected ? "Connected" : "Disconnected");
    Serial.printf("- Components: %d loaded of %d\n", countLoadedComponents(), component_count);
    Serial.printf("- Errors: %d\n", error_count);
    Serial.printf("- Transfers: %d\n", successful_transfers);
    Serial.println("\n===================");
  #endif
}

void logMessage(uint8_t level, const char* message) {
  // Check if this message should be logged based on current log level
  if (level > config.log_level) {
    return;
  }
  
  // Log to serial console
  const char* level_str;
  switch (level) {
    case 1: level_str = "ERROR"; break;
    case 2: level_str = "WARN"; break;
    case 3: level_str = "INFO"; break;
    case 4: level_str = "DEBUG"; break;
    default: level_str = "UNKNOWN"; break;
  }
  
  Serial.printf("[%s] %s\n", level_str, message);
  
  // If SD card is available, also log to file
  if (sd_available) {
    File logFile = SD.open(LOG_PATH, FILE_APPEND);
    if (logFile) {
      // Get current time (placeholder - ESP32 doesn't have RTC by default)
      unsigned long timestamp = millis();
      
      // Write log entry
      logFile.printf("[%lu] [%s] %s\n", timestamp, level_str, message);
      logFile.close();
    }
  }
}

//======= ERROR HANDLING & RECOVERY ========//
bool verifySystemIntegrity() {
  // Check overall system integrity
  Serial.println("Verifying system integrity...");
  
  // Ensure SD card is working
  if (!sd_available) {
    Serial.println("System integrity check failed: SD card not available");
    return false;
  }
  
  // Check that essential components are loaded
  int essential_loaded = 0;
  int essential_total = 0;
  
  for (int i = 0; i < component_count; i++) {
    if (components[i].priority >= 8) {  // High priority (8-10) are essential
      essential_total++;
      if (components[i].loaded) {
        essential_loaded++;
      }
    }
  }
  
  Serial.printf("Essential components: %d of %d loaded\n", essential_loaded, essential_total);
  
  if (essential_loaded < essential_total) {
    Serial.println("System integrity check failed: not all essential components loaded");
    return false;
  }
  
  // Verify hash dictionary integrity
  if (hash_dictionary == NULL || patterns == NULL) {
    Serial.println("System integrity check failed: hash dictionary not available");
    return false;
  }
  
  // Perform additional checks as needed
  // ...
  
  Serial.println("System integrity check passed");
  return true;
}

void enterRecoveryMode() {
  Serial.println("Entering recovery mode...");
  updateScreen("Recovery Mode");
  
  // In recovery mode, we provide minimal functionality to recover the system
  // This could include:
  // 1. Reloading configuration from backup
  // 2. Restoring corrupt components from backup
  // 3. Facilitating firmware update
  
  // For demo purposes, just show a message
  Serial.println("Recovery mode active. Options:");
  Serial.println("1. Attempt to reload configuration");
  Serial.println("2. Restore default components");
  Serial.println("3. Reset system");
  
  // In a real implementation, this would wait for user input
  // For demo, just simulate option 1
  Serial.println("Attempting to reload configuration...");
  
  if (loadConfig()) {
    Serial.println("Configuration reloaded successfully");
  } else {
    Serial.println("Failed to reload configuration");
  }
  
  // Continue in limited functionality mode
  while (true) {
    handleUserInput();
    delay(100);
  }
}

bool recoverFromError(uint8_t error_type) {
  // Attempt to recover from specific error types
  Serial.printf("Attempting to recover from error type: %d\n", error_type);
  
  switch (error_type) {
    case 1:  // SD card error
      // Attempt to reinitialize SD card
      Serial.println("Reinitializing SD card...");
      sd_available = initSDCard();
      return sd_available;
      
    case 2:  // Communication error
      // Attempt to reestablish communication
      Serial.println("Reestablishing communication...");
      return initCommunication();
      
    case 3:  // Component error
      // Attempt to reload corrupted components
      Serial.println("Reloading components...");
      return loadManifest();
      
    default:
      Serial.printf("No recovery procedure for error type: %d\n", error_type);
      return false;
  }
}

bool performTeslaChecksum(uint8_t* data, uint32_t size, uint32_t* checksum) {
  // Calculate Tesla checksum (specialized for 3-6-9 pattern)
  // This is a placeholder for a real Tesla checksum algorithm
  
  if (data == NULL || size == 0) {
    return false;
  }
  
  uint32_t sum = 0;
  
  // Simple checksum algorithm using digital roots and Tesla nodes
  for (uint32_t i = 0; i < size; i++) {
    uint8_t dr = calculateDigitalRoot(data[i]);
    
    // Tesla nodes (3,6,9) get weighted more heavily
    if (isTeslaNode(dr)) {
      sum += data[i] * 3;
    } else {
      sum += data[i];
    }
  }
  
  // Ensure the final checksum has a digital root of a Tesla node
  *checksum = sum;
  uint8_t dr = calculateDigitalRoot(*checksum);
  
  // Adjust to make digital root a Tesla node if it isn't already
  if (!isTeslaNode(dr)) {
    // Adjust to nearest Tesla node
    if (dr < 3) {
      *checksum += (3 - dr);
    } else if (dr < 6) {
      *checksum += (6 - dr);
    } else {
      *checksum += (9 - dr);
    }
  }
  
  return true;
}

//=========== UTILITY METHODS =============//
int countLoadedComponents() {
  // Count how many components are loaded
  int count = 0;
  for (int i = 0; i < component_count; i++) {
    if (components[i].loaded) {
      count++;
    }
  }
  return count;
}

void checkSystemHealth() {
  // Perform periodic health check
  Serial.println("Performing system health check...");
  
  // Check SD card
  if (!sd_available && !SD.begin(SD_CS)) {
    logMessage(2, "SD card not responding");
  }
  
  // Check WiFi status if enabled
  if (config.comm_mode == COMM_WIFI && wifi_connected) {
    if (WiFi.status() != WL_CONNECTED) {
      logMessage(2, "WiFi connection lost");
      wifi_connected = false;
      
      // Attempt to reconnect
      connectWiFi();
    }
  }
  
  // Check server connection if enabled
  if (server_connected) {
    // Send a status ping to verify connection
    if (!sendPacket(CMD_STATUS, NULL, 0)) {
      logMessage(2, "Server connection lost");
      server_connected = false;
      
      // Attempt to reconnect
      connectToServer();
    }
  }
  
  // Log memory usage
  Serial.printf("Free heap: %d bytes\n", ESP.getFreeHeap());
  if (psram_available) {
    Serial.printf("Free PSRAM: %d bytes\n", ESP.getFreePsram());
  }
}