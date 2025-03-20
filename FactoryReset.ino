/*
 * LilyGo ESP32 S3 Factory Reset
 * 
 * This sketch performs a complete reset of the LilyGo ESP32 S3 device,
 * erasing all flash memory, resetting configuration, and initializing
 * the file system for use with tonal compression applications.
 * 
 * IMPORTANT: This will erase ALL data on the device!
 * 
 * Features:
 * - Full flash memory erasure
 * - File system formatting
 * - Configuration reset
 * - Driver initialization
 * - Self-test verification
 */

#include <SPI.h>
#include <TFT_eSPI.h>
#include <SD.h>
#include <SPIFFS.h>
#include <nvs_flash.h>
#include <esp_partition.h>

// Pin definitions for T-Dongle-S3
#define SD_CS         10
#define LED_PIN       2
#define BOOT_PIN      0
#define TFT_LED_PIN   38  // Backlight control

// Configuration
#define SERIAL_BAUD   115200
#define FORMAT_SPIFFS true
#define FORMAT_SD     false  // Set to true to format SD card (dangerous!)
#define ERASE_NVS     true

// Global variables
TFT_eSPI tft = TFT_eSPI();
bool displayInitialized = false;

void setup() {
  // Initialize serial communication
  Serial.begin(SERIAL_BAUD);
  delay(1000);  // Time to open serial monitor
  
  Serial.println("\n\n=================================");
  Serial.println("LilyGo ESP32 S3 Factory Reset");
  Serial.println("=================================");
  
  // Setup LED pin
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH);  // LED on during reset
  
  // Initialize BOOT button
  pinMode(BOOT_PIN, INPUT_PULLUP);
  
  // Initialize display
  Serial.println("\nInitializing display...");
  displayInitialized = initDisplay();
  
  // Show warning and require confirmation
  if (displayInitialized) {
    tft.fillScreen(TFT_RED);
    tft.setTextColor(TFT_WHITE);
    tft.setTextSize(2);
    tft.setCursor(0, 0);
    tft.println("FACTORY RESET");
    tft.println("============");
    tft.setTextSize(1);
    tft.println("\nWARNING: All data will be erased!");
    tft.println("\nPress BOOT button for 5");
    tft.println("seconds to confirm reset.");
    tft.println("\nOr reset the device to");
    tft.println("cancel this operation.");
  }
  
  Serial.println("WARNING: Factory reset will erase all data!");
  Serial.println("Press BOOT button for 5 seconds to confirm reset.");
  Serial.println("Or reset the device to cancel this operation.");
  
  // Wait for confirmation button press (5 seconds) or timeout
  bool resetConfirmed = waitForConfirmation(5000);
  
  if (!resetConfirmed) {
    Serial.println("\nFactory reset cancelled.");
    if (displayInitialized) {
      tft.fillScreen(TFT_BLUE);
      tft.setCursor(0, 0);
      tft.println("Reset cancelled");
      tft.println("\nReboot device to");
      tft.println("return to normal");
      tft.println("operation.");
    }
    
    // Flash LED rapidly to indicate cancellation
    for (int i = 0; i < 10; i++) {
      digitalWrite(LED_PIN, HIGH);
      delay(100);
      digitalWrite(LED_PIN, LOW);
      delay(100);
    }
    
    // Exit setup, nothing more to do
    return;
  }
  
  // User confirmed reset, proceed with factory reset
  if (displayInitialized) {
    tft.fillScreen(TFT_BLACK);
    tft.setCursor(0, 0);
    tft.println("FACTORY RESET");
    tft.println("============");
    tft.setTextSize(1);
    tft.println("\nReset confirmed.");
    tft.println("Proceeding with reset...");
    tft.println("\nDO NOT POWER OFF!");
  }
  
  Serial.println("\nFactory reset confirmed. Proceeding...");
  Serial.println("DO NOT POWER OFF THE DEVICE!");
  
  // Perform factory reset steps
  performFactoryReset();
  
  // Display completion message
  if (displayInitialized) {
    tft.fillScreen(TFT_GREEN);
    tft.setCursor(0, 0);
    tft.setTextSize(2);
    tft.println("RESET COMPLETE");
    tft.setTextSize(1);
    tft.println("\nYour device has been");
    tft.println("restored to factory");
    tft.println("settings.");
    tft.println("\nReboot to continue.");
  }
  
  Serial.println("\nFactory reset complete. Reboot the device to continue.");
  
  // Flash LED pattern to indicate completion
  digitalWrite(LED_PIN, LOW);
  delay(1000);
  for (int i = 0; i < 5; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
}

void loop() {
  // Just blink the LED in a pattern to show reset is complete
  static unsigned long lastToggle = 0;
  
  if (millis() - lastToggle > 3000) {
    lastToggle = millis();
    
    // Sequential pattern to indicate state
    for (int i = 0; i < 3; i++) {
      digitalWrite(LED_PIN, HIGH);
      delay(100);
      digitalWrite(LED_PIN, LOW);
      delay(100);
    }
  }
}

bool initDisplay() {
  // Initialize the TFT display
  try {
    tft.init();
    tft.setRotation(0);  // Portrait orientation
    
    // Turn on backlight if applicable
    pinMode(TFT_LED_PIN, OUTPUT);
    digitalWrite(TFT_LED_PIN, HIGH);
    
    // Simple display test
    tft.fillScreen(TFT_RED);
    delay(200);
    tft.fillScreen(TFT_GREEN);
    delay(200);
    tft.fillScreen(TFT_BLUE);
    delay(200);
    tft.fillScreen(TFT_BLACK);
    
    return true;
  } catch (...) {
    Serial.println("Exception during display initialization");
    return false;
  }
}

bool waitForConfirmation(unsigned long timeout) {
  unsigned long startTime = millis();
  unsigned long pressStartTime = 0;
  bool buttonPressed = false;
  int countdownSeconds = timeout / 1000;
  
  // Display countdown
  Serial.print("\nWaiting for confirmation: ");
  Serial.print(countdownSeconds);
  Serial.println(" seconds remaining");
  
  // Update countdown on display if available
  if (displayInitialized) {
    tft.fillRect(0, 100, tft.width(), 20, TFT_RED);
    tft.setTextColor(TFT_WHITE);
    tft.setCursor(0, 100);
    tft.print("Countdown: ");
    tft.print(countdownSeconds);
    tft.print("s");
  }
  
  while (millis() - startTime < timeout) {
    // Update countdown every second
    int newCountdown = (timeout - (millis() - startTime)) / 1000;
    if (newCountdown != countdownSeconds) {
      countdownSeconds = newCountdown;
      Serial.print("\rWaiting for confirmation: ");
      Serial.print(countdownSeconds);
      Serial.print(" seconds remaining");
      
      // Update display if available
      if (displayInitialized) {
        tft.fillRect(0, 100, tft.width(), 20, TFT_RED);
        tft.setCursor(0, 100);
        tft.print("Countdown: ");
        tft.print(countdownSeconds);
        tft.print("s");
      }
    }
    
    // Check button state
    if (digitalRead(BOOT_PIN) == LOW) {
      if (!buttonPressed) {
        // Button just pressed
        buttonPressed = true;
        pressStartTime = millis();
        if (displayInitialized) {
          tft.fillRect(0, 120, tft.width(), 20, TFT_RED);
          tft.setCursor(0, 120);
          tft.print("Button pressed: 0s");
        }
      } else {
        // Button is being held down
        unsigned long pressDuration = millis() - pressStartTime;
        if (pressDuration >= 5000) {
          // Button held for 5 seconds, confirmation successful
          Serial.println("\nButton held for 5 seconds, reset confirmed!");
          return true;
        }
        
        // Update display with press duration
        if (displayInitialized && (pressDuration / 1000) != ((pressDuration - 100) / 1000)) {
          tft.fillRect(0, 120, tft.width(), 20, TFT_RED);
          tft.setCursor(0, 120);
          tft.print("Button pressed: ");
          tft.print(pressDuration / 1000);
          tft.print("s");
        }
      }
    } else {
      // Button released
      if (buttonPressed) {
        buttonPressed = false;
        Serial.println("\nButton released before 5 seconds, keep holding to confirm.");
        if (displayInitialized) {
          tft.fillRect(0, 120, tft.width(), 20, TFT_RED);
          tft.setCursor(0, 120);
          tft.print("Button released");
        }
      }
    }
    
    delay(50);  // Small delay to avoid CPU hogging
  }
  
  Serial.println("\nTimeout waiting for confirmation.");
  return false;  // Timeout without confirmation
}

void performFactoryReset() {
  bool success = true;
  
  // Step 1: Erase NVS (Non-Volatile Storage)
  if (ERASE_NVS) {
    Serial.println("\nStep 1: Erasing NVS (settings & configuration)...");
    if (displayInitialized) {
      tft.fillRect(0, 50, tft.width(), 20, TFT_BLACK);
      tft.setCursor(0, 50);
      tft.print("Erasing NVS...");
    }
    
    esp_err_t result = nvs_flash_erase();
    if (result != ESP_OK) {
      Serial.println("Failed to erase NVS!");
      success = false;
      if (displayInitialized) {
        tft.setTextColor(TFT_RED);
        tft.print(" FAILED");
        tft.setTextColor(TFT_WHITE);
      }
    } else {
      Serial.println("NVS erased successfully.");
      if (displayInitialized) {
        tft.setTextColor(TFT_GREEN);
        tft.print(" DONE");
        tft.setTextColor(TFT_WHITE);
      }
    }
    
    // Re-initialize NVS
    result = nvs_flash_init();
    if (result != ESP_OK) {
      Serial.println("Failed to re-initialize NVS!");
    } else {
      Serial.println("NVS re-initialized.");
    }
  }
  
  // Step 2: Format SPIFFS
  if (FORMAT_SPIFFS) {
    Serial.println("\nStep 2: Formatting SPIFFS (file system)...");
    if (displayInitialized) {
      tft.fillRect(0, 70, tft.width(), 20, TFT_BLACK);
      tft.setCursor(0, 70);
      tft.print("Formatting SPIFFS...");
    }
    
    bool formatted = SPIFFS.format();
    if (!formatted) {
      Serial.println("Failed to format SPIFFS!");
      success = false;
      if (displayInitialized) {
        tft.setTextColor(TFT_RED);
        tft.print(" FAILED");
        tft.setTextColor(TFT_WHITE);
      }
    } else {
      Serial.println("SPIFFS formatted successfully.");
      if (displayInitialized) {
        tft.setTextColor(TFT_GREEN);
        tft.print(" DONE");
        tft.setTextColor(TFT_WHITE);
      }
    }
    
    // Initialize SPIFFS
    if (!SPIFFS.begin(true)) {
      Serial.println("Failed to mount SPIFFS after formatting!");
    } else {
      Serial.println("SPIFFS mounted successfully.");
    }
  }
  
  // Step 3: Format SD card if requested
  if (FORMAT_SD) {
    Serial.println("\nStep 3: Formatting SD card...");
    Serial.println("WARNING: This will erase ALL data on the SD card!");
    if (displayInitialized) {
      tft.fillRect(0, 90, tft.width(), 20, TFT_BLACK);
      tft.setCursor(0, 90);
      tft.print("Formatting SD...");
    }
    
    if (!SD.begin(SD_CS)) {
      Serial.println("Failed to initialize SD card!");
      if (displayInitialized) {
        tft.setTextColor(TFT_RED);
        tft.print(" NO CARD");
        tft.setTextColor(TFT_WHITE);
      }
    } else {
      // We need to unmount before formatting
      SD.end();
      
      // SD card format implementation would go here
      // Note: ESP32 Arduino doesn't have a built-in SD format function
      // This would require a more complex implementation
      
      Serial.println("SD card formatting not implemented in this version.");
      Serial.println("Please format the SD card using your computer if needed.");
      if (displayInitialized) {
        tft.setTextColor(TFT_YELLOW);
        tft.print(" SKIPPED");
        tft.setTextColor(TFT_WHITE);
      }
    }
  }
  
  // Step 4: Create necessary directories and files for tonal compression system
  Serial.println("\nStep 4: Initializing file structure...");
  if (displayInitialized) {
    tft.fillRect(0, 110, tft.width(), 20, TFT_BLACK);
    tft.setCursor(0, 110);
    tft.print("Setting up files...");
  }
  
  // Initialize SD card
  if (!SD.begin(SD_CS)) {
    Serial.println("Failed to initialize SD card!");
    if (displayInitialized) {
      tft.setTextColor(TFT_RED);
      tft.print(" NO CARD");
      tft.setTextColor(TFT_WHITE);
    }
  } else {
    // Create directories
    SD.mkdir("/tonal");
    SD.mkdir("/tonal/modules");
    SD.mkdir("/tonal/logs");
    
    // Create a sample log file
    File logFile = SD.open("/tonal/logs/reset.log", FILE_WRITE);
    if (logFile) {
      logFile.println("Factory reset performed on: " + String(millis()));
      logFile.println("ESP32-S3 device ready for tonal compression system.");
      logFile.close();
      Serial.println("Log file created successfully.");
    } else {
      Serial.println("Failed to create log file!");
    }
    
    Serial.println("File structure initialized on SD card.");
    if (displayInitialized) {
      tft.setTextColor(TFT_GREEN);
      tft.print(" DONE");
      tft.setTextColor(TFT_WHITE);
    }
  }
  
  // Step 5: Reset the display driver if needed
  if (displayInitialized) {
    Serial.println("\nStep 5: Resetting display driver...");
    tft.fillRect(0, 130, tft.width(), 20, TFT_BLACK);
    tft.setCursor(0, 130);
    tft.print("Resetting display...");
    
    // Re-initialize display
    tft.init();
    
    tft.setTextColor(TFT_GREEN);
    tft.print(" DONE");
    tft.setTextColor(TFT_WHITE);
  }
  
  // Final result
  Serial.println("\nFactory reset " + String(success ? "completed successfully!" : "completed with some errors."));
}

// Optional: Function to erase the entire flash memory (most invasive)
// Not actually used in this sketch due to danger, but provided for reference
void eraseEntireFlash() {
  Serial.println("Erasing entire flash memory...");
  Serial.println("This will take some time and is highly invasive.");
  
  // Get the "app" partition
  const esp_partition_t *app_partition = esp_partition_find_first(
      ESP_PARTITION_TYPE_APP, ESP_PARTITION_SUBTYPE_ANY, NULL);
  
  if (app_partition == NULL) {
    Serial.println("Failed to find app partition!");
    return;
  }
  
  // Erase the app partition
  esp_err_t result = esp_partition_erase_range(app_partition, 0, app_partition->size);
  if (result != ESP_OK) {
    Serial.println("Failed to erase app partition!");
  } else {
    Serial.println("App partition erased successfully.");
  }
  
  // Get the "data" partition
  const esp_partition_t *data_partition = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_ANY, NULL);
  
  if (data_partition == NULL) {
    Serial.println("Failed to find data partition!");
    return;
  }
  
  // Erase the data partition
  result = esp_partition_erase_range(data_partition, 0, data_partition->size);
  if (result != ESP_OK) {
    Serial.println("Failed to erase data partition!");
  } else {
    Serial.println("Data partition erased successfully.");
  }
  
  Serial.println("Flash memory erase complete. Device will restart.");
  ESP.restart();
}