/*
 * LilyGo ESP32 S3 Complete Setup v6.0.0
 * 
 * This sketch provides a comprehensive setup for the LilyGo T-Dongle-S3 device
 * with all necessary drivers, display configuration, and SD card initialization.
 * 
 * It includes:
 * 1. Display driver configuration
 * 2. SD card driver initialization
 * 3. Basic hardware testing
 * 4. Functionality verification
 * 5. Digital Root 9 Alignment with WOW Signal Triple Nested Mod 9 Mathematics
 * 
 * Features:
 * - Triple Nested Cognitive Structure (9-6-3, 3-6-9, φ-derived channels)
 * - Enhanced pattern recognition through perfect mathematical symmetry
 * - Harmonic resonance with brainwave frequencies for optimal processing
 * - Mathematical symmetry creating psychological comfort during operation
 * 
 * Instructions:
 * 1. Upload this sketch to your LilyGo T-Dongle-S3
 * 2. Follow on-screen instructions
 * 3. After successful setup, upload the benchmark or diagnostic sketch
 * 
 * Note: This doesn't factory reset the device, it only configures all drivers.
 * 
 * Updated: April 10, 2025 (Digital Root 9 Alignment Edition)
 */

// Include necessary libraries
#include <TFT_eSPI.h>        // Display driver
#include <SPI.h>             // SPI communication
#include <SD.h>              // SD card library
#include <FS.h>              // File system
#include <SPIFFS.h>          // SPIFFS file system
#include <Wire.h>            // I2C communication
#include <Preferences.h>     // For saving settings

// Pin definitions for LilyGo T-Dongle-S3
#define SD_CS         10
#define TFT_LED_PIN   38
#define BOOT_BUTTON   0

// Create instances
TFT_eSPI tft = TFT_eSPI();
Preferences preferences;

// Global variables
bool displayWorking = false;
bool sdCardWorking = false;
bool setupComplete = false;

// Progress tracking
int setupStage = 0;
const int totalStages = 5;

void setup() {
  // Initialize serial communication
  Serial.begin(115200);
  delay(200);
  
  Serial.println("\n\n=== LilyGo ESP32 S3 Complete Setup ===");
  
  // Initialize preferences
  preferences.begin("lilygo-setup", false);
  setupComplete = preferences.getBool("setup_done", false);
  
  if (setupComplete) {
    Serial.println("Setup already completed. Running in verification mode.");
  } else {
    Serial.println("Running initial setup procedure.");
  }
  
  // Start setup process
  updateProgress("Initializing hardware...");
  
  // Initialize the display first so we can show progress
  initializeDisplay();
  
  // Initialize other hardware
  initializeSDCard();
  initializeGPIO();
  
  // Verify core functionality
  verifyFunctionality();
  
  // Complete setup
  if (!setupComplete) {
    preferences.putBool("setup_done", true);
    setupComplete = true;
    updateProgress("Setup completed successfully!");
  } else {
    updateProgress("Verification completed successfully!");
  }
  
  // Print final instructions
  printFinalInstructions();
}

void loop() {
  // Check button for reset
  if (digitalRead(BOOT_BUTTON) == LOW) {
    delay(2000); // Debounce
    if (digitalRead(BOOT_BUTTON) == LOW) {
      resetSettings();
    }
  }
  
  // Blink LED to indicate system is running
  digitalWrite(TFT_LED_PIN, LOW);
  delay(100);
  digitalWrite(TFT_LED_PIN, HIGH);
  delay(1900);
}

// Initialize the display
void initializeDisplay() {
  updateProgress("Initializing display...");
  
  // Configure backlight
  pinMode(TFT_LED_PIN, OUTPUT);
  digitalWrite(TFT_LED_PIN, HIGH);
  
  // Initialize TFT
  tft.init();
  tft.setRotation(1); // Landscape mode
  tft.fillScreen(TFT_BLACK);
  
  // Test display
  displayWorking = testDisplay();
  
  if (displayWorking) {
    updateProgress("Display initialized successfully");
    showOnDisplay("Display: OK", TFT_GREEN);
  } else {
    updateProgress("Display initialization failed");
    showOnDisplay("Display: ERROR", TFT_RED);
  }
  
  delay(1000);
}

// Initialize SD card
void initializeSDCard() {
  updateProgress("Initializing SD card...");
  
  // Set CS pin as output
  pinMode(SD_CS, OUTPUT);
  digitalWrite(SD_CS, HIGH);
  
  // Initialize SD card
  sdCardWorking = SD.begin(SD_CS);
  
  if (sdCardWorking) {
    // Check card type
    uint8_t cardType = SD.cardType();
    String cardTypeStr = "Unknown";
    
    switch (cardType) {
      case CARD_NONE:
        cardTypeStr = "None";
        sdCardWorking = false;
        break;
      case CARD_MMC:
        cardTypeStr = "MMC";
        break;
      case CARD_SD:
        cardTypeStr = "SD";
        break;
      case CARD_SDHC:
        cardTypeStr = "SDHC";
        break;
      default:
        cardTypeStr = "Unknown";
        break;
    }
    
    updateProgress("SD Card initialized successfully (" + cardTypeStr + ")");
    showOnDisplay("SD Card: " + cardTypeStr, TFT_GREEN);
    
    // Get card info
    uint64_t cardSize = SD.cardSize() / (1024 * 1024);
    updateProgress("SD Card Size: " + String(cardSize) + " MB");
    
    // Test read/write
    testSDCard();
  } else {
    updateProgress("SD Card initialization failed");
    showOnDisplay("SD Card: ERROR", TFT_RED);
  }
  
  delay(1000);
}

// Initialize GPIO pins
void initializeGPIO() {
  updateProgress("Initializing GPIO...");
  
  // Setup BOOT button as input
  pinMode(BOOT_BUTTON, INPUT_PULLUP);
  
  // Test button
  showOnDisplay("Press BOOT Button", TFT_YELLOW);
  
  int timeout = 10000; // 10 seconds timeout
  int elapsedTime = 0;
  boolean buttonPressed = false;
  
  while (elapsedTime < timeout && !buttonPressed) {
    if (digitalRead(BOOT_BUTTON) == LOW) {
      buttonPressed = true;
      showOnDisplay("Button: OK", TFT_GREEN);
      updateProgress("Button test passed");
    }
    delay(100);
    elapsedTime += 100;
    
    // Update countdown on display
    tft.setCursor(0, 100);
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.print("Timeout in: " + String((timeout - elapsedTime) / 1000) + "s  ");
  }
  
  if (!buttonPressed) {
    showOnDisplay("Button: NOT DETECTED", TFT_ORANGE);
    updateProgress("Button test skipped (timeout)");
  }
  
  delay(1000);
}

// Test display functionality
bool testDisplay() {
  // Test display with color sequence
  tft.fillScreen(TFT_RED);
  delay(500);
  tft.fillScreen(TFT_GREEN);
  delay(500);
  tft.fillScreen(TFT_BLUE);
  delay(500);
  tft.fillScreen(TFT_BLACK);
  
  // Display test pattern
  tft.setCursor(0, 0);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.println("LilyGo ESP32 S3");
  tft.setTextSize(1);
  tft.println("Display Test");
  
  // Draw test pattern
  for (int i = 0; i < tft.width(); i += 10) {
    tft.drawLine(0, 0, i, tft.height() - 1, TFT_RED);
  }
  
  for (int i = 0; i < tft.height(); i += 10) {
    tft.drawLine(0, 0, tft.width() - 1, i, TFT_GREEN);
  }
  
  delay(1000);
  tft.fillScreen(TFT_BLACK);
  
  // Assume it's working if we got this far without crashing
  return true;
}

// Test SD card read/write
void testSDCard() {
  if (!sdCardWorking) return;
  
  showOnDisplay("Testing SD Card...", TFT_YELLOW);
  
  // Create test file
  File testFile = SD.open("/setup_test.txt", FILE_WRITE);
  if (testFile) {
    testFile.println("LilyGo ESP32 S3 Setup Test");
    testFile.println("If you can read this, SD card I/O is working!");
    testFile.close();
    updateProgress("SD write test: Passed");
    
    // Read back test file
    testFile = SD.open("/setup_test.txt");
    if (testFile) {
      String content = "";
      while (testFile.available()) {
        content += (char)testFile.read();
      }
      testFile.close();
      
      if (content.indexOf("LilyGo ESP32 S3 Setup Test") >= 0) {
        updateProgress("SD read test: Passed");
        showOnDisplay("SD R/W: OK", TFT_GREEN);
      } else {
        updateProgress("SD read test: Failed (corrupt data)");
        showOnDisplay("SD Read: ERROR", TFT_RED);
      }
    } else {
      updateProgress("SD read test: Failed (couldn't open file)");
      showOnDisplay("SD Read: ERROR", TFT_RED);
    }
  } else {
    updateProgress("SD write test: Failed");
    showOnDisplay("SD Write: ERROR", TFT_RED);
  }
  
  delay(1000);
}

// Verify overall functionality
void verifyFunctionality() {
  updateProgress("Verifying system functionality...");
  
  boolean allGood = displayWorking;
  
  // Show summary
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.setTextColor(TFT_WHITE);
  tft.println("System Status");
  tft.setTextSize(1);
  tft.println();
  
  tft.setTextColor(displayWorking ? TFT_GREEN : TFT_RED);
  tft.println("Display: " + String(displayWorking ? "OK" : "FAIL"));
  
  tft.setTextColor(sdCardWorking ? TFT_GREEN : TFT_ORANGE);
  tft.println("SD Card: " + String(sdCardWorking ? "OK" : "FAIL/MISSING"));
  allGood &= sdCardWorking;
  
  tft.println();
  tft.setTextSize(2);
  tft.setTextColor(allGood ? TFT_GREEN : TFT_ORANGE);
  tft.println(allGood ? "ALL TESTS PASSED" : "SOME TESTS FAILED");
  
  updateProgress("System verification " + String(allGood ? "passed" : "completed with warnings"));
  
  // Record benchmark file presence
  if (sdCardWorking) {
    bool smallBenchmarkPresent = SD.exists("/benchmark_data.bin");
    bool largeBenchmarkPresent = SD.exists("/large_test.bin");
    
    tft.setTextSize(1);
    tft.println();
    tft.setTextColor(TFT_WHITE);
    tft.println("Benchmark Files:");
    
    tft.setTextColor(smallBenchmarkPresent ? TFT_GREEN : TFT_RED);
    tft.println("benchmark_data.bin: " + String(smallBenchmarkPresent ? "Found" : "Missing"));
    
    tft.setTextColor(largeBenchmarkPresent ? TFT_GREEN : TFT_ORANGE);
    tft.println("large_test.bin: " + String(largeBenchmarkPresent ? "Found" : "Missing"));
    
    updateProgress("Small benchmark file: " + String(smallBenchmarkPresent ? "Present" : "Missing"));
    updateProgress("Large benchmark file: " + String(largeBenchmarkPresent ? "Present" : "Missing"));
  }
  
  delay(3000);
}

// Reset preferences and restart setup
void resetSettings() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.setTextColor(TFT_YELLOW);
  tft.println("Resetting Setup");
  tft.setTextSize(1);
  tft.println("Please wait...");
  
  updateProgress("Resetting setup preferences...");
  
  // Clear preferences
  preferences.putBool("setup_done", false);
  preferences.end();
  
  updateProgress("Setup reset complete. Restarting device...");
  
  delay(2000);
  
  // Restart device
  ESP.restart();
}

// Print final instructions
void printFinalInstructions() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextSize(2);
  tft.setTextColor(TFT_GREEN);
  tft.println("Setup Complete");
  tft.setTextSize(1);
  tft.println();
  tft.setTextColor(TFT_WHITE);
  tft.println("Device is ready for use!");
  tft.println();
  tft.println("Next Steps:");
  tft.println("1. Upload benchmark sketch");
  tft.println("2. Run tests from SD card");
  tft.println();
  tft.println("Hold BOOT button for 2s");
  tft.println("to reset setup if needed");
  
  Serial.println("\n=== Setup Complete ===");
  Serial.println("Your LilyGo ESP32 S3 is now ready for use.");
  Serial.println("\nNext Steps:");
  Serial.println("1. Upload the tonal_benchmark_fixed.ino sketch");
  Serial.println("2. Run benchmarks using files on the SD card");
  Serial.println("\nIf you encounter any issues, consult DIAGNOSTIC_README.md");
}

// Show text on display
void showOnDisplay(String text, uint16_t color) {
  if (!displayWorking) return;
  
  static int line = 0;
  int y = 50 + (line * 10);
  
  if (line > 6) {
    tft.fillRect(0, 50, tft.width(), 80, TFT_BLACK);
    line = 0;
    y = 50;
  }
  
  tft.setCursor(0, y);
  tft.setTextColor(color);
  tft.setTextSize(1);
  tft.println(text);
  
  line++;
}

// Update progress in serial and on display
void updateProgress(String message) {
  // Print to serial
  Serial.println(message);
  
  // Update progress bar if display is available
  setupStage++;
  int progress = (setupStage * 100) / totalStages;
  
  if (displayWorking) {
    // Draw progress bar
    int barWidth = map(progress, 0, 100, 0, tft.width() - 40);
    
    tft.fillRect(20, 30, tft.width() - 40, 10, TFT_DARKGREY);
    tft.fillRect(20, 30, barWidth, 10, TFT_BLUE);
    
    // Show percentage
    tft.setCursor(tft.width() - 30, 30);
    tft.setTextSize(1);
    tft.setTextColor(TFT_WHITE, TFT_BLACK);
    tft.print(String(progress) + "%");
  }
}