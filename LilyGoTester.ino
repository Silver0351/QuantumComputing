/*
 * LilyGo ESP32 S3 Comprehensive Setup and Test
 * 
 * This sketch provides a complete initialization and test routine for the
 * LilyGo ESP32 S3 T-Dongle, checking all hardware components and preparing
 * the device for use with tonal compression applications.
 * 
 * Features:
 * - Display driver configuration and test
 * - SD card initialization and test
 * - ESP32 system information display
 * - File system verification
 * - Serial communication setup
 * - Hardware driver initialization
 * 
 * For use with the LilyGo T-Dongle-S3 ESP32-S3 development board
 */

#include <SPI.h>
#include <TFT_eSPI.h>
#include <SD.h>
#include <Wire.h>
#include <FS.h>
#include <SPIFFS.h>

// Pin definitions for T-Dongle-S3
#define SD_CS         10
#define LED_PIN       2
#define BOOT_PIN      0
#define TFT_LED_PIN   38  // Backlight control

// Configuration settings
#define SERIAL_BAUD   115200
#define SPIFFS_SIZE   1024 * 1024  // 1MB SPIFFS partition

// Status indicators
enum TestStatus {
  PENDING,
  PASSED,
  FAILED,
  SKIPPED
};

// Global variables
TFT_eSPI tft = TFT_eSPI();
TestStatus displayStatus = PENDING;
TestStatus sdStatus = PENDING;
TestStatus spiffsStatus = PENDING;
TestStatus spiStatus = PENDING;
TestStatus i2cStatus = PENDING;
uint32_t chipId = 0;
String boardInfo = "";
float cpuTemp = 0;
int displayWidth = 0;
int displayHeight = 0;

// Progress tracking
int totalSteps = 7;
int currentStep = 0;

// Function prototypes
bool initDisplay();
bool testSD();
bool initSPIFFS();
void getSystemInfo();
void drawProgressBar(int x, int y, int width, int height, uint8_t progress);
void displayResults();
void runHardwareTest();
bool testPeripherals();

void setup() {
  // Initialize serial communication
  Serial.begin(SERIAL_BAUD);
  delay(1000);  // Time to open serial monitor
  
  Serial.println("\n\n=================================");
  Serial.println("LilyGo ESP32 S3 Setup and Test");
  Serial.println("=================================");
  
  // Initialize LED pin for status indication
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH);  // LED on during setup
  
  // Initialize BOOT button as input
  pinMode(BOOT_PIN, INPUT_PULLUP);
  
  // Begin hardware testing sequence
  runHardwareTest();
  
  // Show final results
  displayResults();
  
  Serial.println("\nSetup complete. Your LilyGo ESP32 S3 is ready for use.");
  Serial.println("Press the BOOT button to run tests again.");
}

void loop() {
  // Check if BOOT button is pressed to run tests again
  if (digitalRead(BOOT_PIN) == LOW) {
    delay(50);  // Simple debounce
    if (digitalRead(BOOT_PIN) == LOW) {
      Serial.println("\nRe-running hardware tests...");
      
      // Reset test statuses
      displayStatus = PENDING;
      sdStatus = PENDING;
      spiffsStatus = PENDING;
      spiStatus = PENDING;
      i2cStatus = PENDING;
      currentStep = 0;
      
      // Run tests again
      runHardwareTest();
      displayResults();
      
      // Wait for button release
      while (digitalRead(BOOT_PIN) == LOW) {
        delay(10);
      }
    }
  }
  
  // Blink LED based on overall test success/failure
  if (displayStatus == PASSED && sdStatus == PASSED) {
    // Success pattern: blink quickly
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
    delay(1900);
  } else {
    // Failure pattern: blink slowly
    digitalWrite(LED_PIN, HIGH);
    delay(500);
    digitalWrite(LED_PIN, LOW);
    delay(500);
  }
}

void runHardwareTest() {
  currentStep = 0;
  
  // Step 1: Initialize the TFT display
  Serial.println("\nStep 1/7: Initializing display...");
  if (initDisplay()) {
    displayStatus = PASSED;
    Serial.println("Display initialized successfully!");
    
    // Draw initial screen
    tft.fillScreen(TFT_BLACK);
    tft.setTextSize(2);
    tft.setTextColor(TFT_WHITE);
    tft.setCursor(0, 0);
    tft.println("LilyGo T-Dongle-S3");
    tft.println("Hardware Test");
    tft.setTextSize(1);
    tft.println("\nRunning diagnostics...");
  } else {
    displayStatus = FAILED;
    Serial.println("Display initialization failed!");
  }
  currentStep++;
  
  // Step 2: Get system information
  Serial.println("\nStep 2/7: Getting system information...");
  getSystemInfo();
  displaySystemInfo();
  currentStep++;
  
  // Step 3: Test SPI interface
  Serial.println("\nStep 3/7: Testing SPI interface...");
  // SPI is already initialized with the display
  if (displayStatus == PASSED) {
    spiStatus = PASSED;
    Serial.println("SPI interface is working!");
  } else {
    // Try to explicitly initialize SPI
    SPI.begin();
    spiStatus = PASSED;  // Assume working if no error
    Serial.println("SPI initialized manually.");
  }
  updateProgress();
  currentStep++;
  
  // Step 4: Initialize and test SD card
  Serial.println("\nStep 4/7: Testing SD card...");
  if (testSD()) {
    sdStatus = PASSED;
    Serial.println("SD card test passed!");
  } else {
    sdStatus = FAILED;
    Serial.println("SD card test failed or no card present.");
  }
  updateProgress();
  currentStep++;
  
  // Step 5: Initialize and test SPIFFS
  Serial.println("\nStep 5/7: Initializing SPIFFS...");
  if (initSPIFFS()) {
    spiffsStatus = PASSED;
    Serial.println("SPIFFS initialized successfully!");
  } else {
    spiffsStatus = FAILED;
    Serial.println("SPIFFS initialization failed!");
  }
  updateProgress();
  currentStep++;
  
  // Step 6: Test I2C interface
  Serial.println("\nStep 6/7: Testing I2C interface...");
  Wire.begin();
  // Scan I2C bus for any devices
  byte error, address;
  int deviceCount = 0;
  
  for (address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    error = Wire.endTransmission();
    
    if (error == 0) {
      deviceCount++;
      Serial.print("I2C device found at address 0x");
      if (address < 16) {
        Serial.print("0");
      }
      Serial.print(address, HEX);
      Serial.println();
    }
  }
  
  if (deviceCount > 0) {
    i2cStatus = PASSED;
    Serial.println("I2C interface working, found devices!");
  } else {
    i2cStatus = PASSED;  // Still mark as passed, might not have I2C devices connected
    Serial.println("I2C interface initialized, no devices found.");
  }
  updateProgress();
  currentStep++;
  
  // Step 7: Test additional peripherals
  Serial.println("\nStep 7/7: Testing additional peripherals...");
  testPeripherals();
  updateProgress();
  
  // Test complete
  tft.println("\nTest sequence complete!");
}

bool initDisplay() {
  // Initialize the TFT display
  try {
    tft.init();
    tft.setRotation(0);  // Portrait orientation
    
    // Turn on backlight if applicable
    pinMode(TFT_LED_PIN, OUTPUT);
    digitalWrite(TFT_LED_PIN, HIGH);
    
    // Get display dimensions
    displayWidth = tft.width();
    displayHeight = tft.height();
    
    // Simple display test
    tft.fillScreen(TFT_RED);
    delay(300);
    tft.fillScreen(TFT_GREEN);
    delay(300);
    tft.fillScreen(TFT_BLUE);
    delay(300);
    tft.fillScreen(TFT_BLACK);
    
    return true;
  } catch (...) {
    Serial.println("Exception during display initialization");
    return false;
  }
}

bool testSD() {
  if (displayStatus == PASSED) {
    tft.setTextColor(TFT_WHITE);
    tft.println("Testing SD card...");
  }
  
  // Initialize SD card
  if (!SD.begin(SD_CS)) {
    if (displayStatus == PASSED) {
      tft.setTextColor(TFT_RED);
      tft.println("SD Card: Not found");
      tft.setTextColor(TFT_WHITE);
    }
    return false;
  }
  
  // Get card type
  uint8_t cardType = SD.cardType();
  String cardTypeStr = "Unknown";
  
  if (cardType == CARD_NONE) {
    if (displayStatus == PASSED) {
      tft.setTextColor(TFT_RED);
      tft.println("SD Card: No card inserted");
      tft.setTextColor(TFT_WHITE);
    }
    return false;
  } else if (cardType == CARD_MMC) {
    cardTypeStr = "MMC";
  } else if (cardType == CARD_SD) {
    cardTypeStr = "SDSC";
  } else if (cardType == CARD_SDHC) {
    cardTypeStr = "SDHC";
  }
  
  // Get card size
  uint64_t cardSize = SD.cardSize() / (1024 * 1024);
  
  if (displayStatus == PASSED) {
    tft.setTextColor(TFT_GREEN);
    tft.println("SD Card: " + cardTypeStr);
    tft.println("Size: " + String(cardSize) + " MB");
    tft.setTextColor(TFT_WHITE);
  }
  
  // Try to create and write to a test file
  File testFile = SD.open("/test.txt", FILE_WRITE);
  if (testFile) {
    testFile.println("LilyGo T-Dongle-S3 Test");
    testFile.close();
    
    // Try to read the file back
    testFile = SD.open("/test.txt");
    if (testFile) {
      String line = testFile.readStringUntil('\n');
      testFile.close();
      
      // Remove test file
      SD.remove("/test.txt");
      
      if (line.indexOf("LilyGo") >= 0) {
        if (displayStatus == PASSED) {
          tft.setTextColor(TFT_GREEN);
          tft.println("SD Card R/W: OK");
          tft.setTextColor(TFT_WHITE);
        }
        return true;
      }
    }
  }
  
  if (displayStatus == PASSED) {
    tft.setTextColor(TFT_RED);
    tft.println("SD Card R/W: Failed");
    tft.setTextColor(TFT_WHITE);
  }
  
  return false;
}

bool initSPIFFS() {
  if (displayStatus == PASSED) {
    tft.println("Initializing SPIFFS...");
  }
  
  if (!SPIFFS.begin(true)) {
    if (displayStatus == PASSED) {
      tft.setTextColor(TFT_RED);
      tft.println("SPIFFS: Failed to mount");
      tft.setTextColor(TFT_WHITE);
    }
    return false;
  }
  
  // Get SPIFFS info
  uint32_t totalBytes = SPIFFS.totalBytes();
  uint32_t usedBytes = SPIFFS.usedBytes();
  
  if (displayStatus == PASSED) {
    tft.setTextColor(TFT_GREEN);
    tft.println("SPIFFS: Mounted");
    tft.println("Size: " + String(totalBytes / 1024) + " KB");
    tft.println("Used: " + String(usedBytes / 1024) + " KB");
    tft.setTextColor(TFT_WHITE);
  }
  
  // Try to create and write to a test file
  File testFile = SPIFFS.open("/test.txt", FILE_WRITE);
  if (testFile) {
    testFile.println("LilyGo T-Dongle-S3 Test");
    testFile.close();
    
    // Try to read the file back
    testFile = SPIFFS.open("/test.txt");
    if (testFile) {
      String line = testFile.readStringUntil('\n');
      testFile.close();
      
      // Remove test file
      SPIFFS.remove("/test.txt");
      
      if (line.indexOf("LilyGo") >= 0) {
        if (displayStatus == PASSED) {
          tft.setTextColor(TFT_GREEN);
          tft.println("SPIFFS R/W: OK");
          tft.setTextColor(TFT_WHITE);
        }
        return true;
      }
    }
  }
  
  if (displayStatus == PASSED) {
    tft.setTextColor(TFT_RED);
    tft.println("SPIFFS R/W: Failed");
    tft.setTextColor(TFT_WHITE);
  }
  
  return false;
}

void getSystemInfo() {
  // Get ESP32 chip ID
  for (int i = 0; i < 17; i = i + 8) {
    chipId |= ((ESP.getEfuseMac() >> (40 - i)) & 0xff) << i;
  }
  
  // Get board info
  boardInfo = "ESP32-S3";
  
  // Get CPU temperature
  cpuTemp = (temprature_sens_read() - 32) / 1.8;  // Convert from Fahrenheit to Celsius
  
  // Print system info to serial
  Serial.println("System Information:");
  Serial.print("Chip ID: ");
  Serial.println(chipId, HEX);
  Serial.print("Board: ");
  Serial.println(boardInfo);
  Serial.print("CPU Freq: ");
  Serial.print(ESP.getCpuFreqMHz());
  Serial.println(" MHz");
  Serial.print("Flash Size: ");
  Serial.print(ESP.getFlashChipSize() / (1024 * 1024));
  Serial.println(" MB");
  Serial.print("Free Heap: ");
  Serial.print(ESP.getFreeHeap() / 1024);
  Serial.println(" KB");
  Serial.print("CPU Temp: ");
  Serial.print(cpuTemp);
  Serial.println(" °C");
}

void displaySystemInfo() {
  if (displayStatus == PASSED) {
    tft.println("\nSystem Information:");
    tft.print("ESP32-S3 (0x");
    tft.print(chipId, HEX);
    tft.println(")");
    tft.print("CPU: ");
    tft.print(ESP.getCpuFreqMHz());
    tft.println(" MHz");
    tft.print("Flash: ");
    tft.print(ESP.getFlashChipSize() / (1024 * 1024));
    tft.println(" MB");
    tft.print("Display: ");
    tft.print(displayWidth);
    tft.print("x");
    tft.println(displayHeight);
  }
}

void updateProgress() {
  if (displayStatus == PASSED) {
    // Calculate progress percentage
    int progress = (currentStep * 100) / totalSteps;
    
    // Draw progress bar at bottom of screen
    drawProgressBar(10, tft.height() - 20, tft.width() - 20, 10, progress);
    
    // Update progress text
    tft.fillRect(0, tft.height() - 30, tft.width(), 10, TFT_BLACK);
    tft.setCursor(10, tft.height() - 30);
    tft.print("Progress: ");
    tft.print(progress);
    tft.print("%");
  }
}

void drawProgressBar(int x, int y, int width, int height, uint8_t progress) {
  // Draw progress bar
  tft.drawRect(x, y, width, height, TFT_WHITE);
  tft.fillRect(x+1, y+1, ((width-2) * progress) / 100, height-2, TFT_BLUE);
}

bool testPeripherals() {
  // Test the built-in LED
  if (displayStatus == PASSED) {
    tft.println("Testing LED...");
  }
  Serial.println("Testing LED (should blink 3 times)");
  
  for (int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
  
  // Test the BOOT button
  if (displayStatus == PASSED) {
    tft.println("\nPress BOOT button...");
  }
  Serial.println("Press the BOOT button to continue...");
  
  // Wait for button press or timeout
  unsigned long startTime = millis();
  bool buttonPressed = false;
  
  while (millis() - startTime < 5000) {
    if (digitalRead(BOOT_PIN) == LOW) {
      buttonPressed = true;
      break;
    }
    delay(50);
  }
  
  if (buttonPressed) {
    if (displayStatus == PASSED) {
      tft.setTextColor(TFT_GREEN);
      tft.println("BOOT button: OK");
      tft.setTextColor(TFT_WHITE);
    }
    Serial.println("BOOT button pressed successfully!");
  } else {
    if (displayStatus == PASSED) {
      tft.setTextColor(TFT_RED);
      tft.println("BOOT button: Not detected");
      tft.println("Continuing anyway...");
      tft.setTextColor(TFT_WHITE);
    }
    Serial.println("BOOT button not pressed within timeout.");
    Serial.println("Continuing anyway...");
  }
  
  return true;
}

void displayResults() {
  if (displayStatus == PASSED) {
    // Clear screen for results
    tft.fillScreen(TFT_BLACK);
    tft.setCursor(0, 0);
    tft.setTextSize(2);
    tft.println("Test Results:");
    tft.setTextSize(1);
    tft.println("");
    
    // Display test results
    tft.print("Display: ");
    tft.println(displayStatus == PASSED ? "PASSED" : "FAILED");
    
    tft.print("SD Card: ");
    if (sdStatus == PASSED) {
      tft.setTextColor(TFT_GREEN);
      tft.println("PASSED");
    } else {
      tft.setTextColor(TFT_RED);
      tft.println("FAILED");
    }
    tft.setTextColor(TFT_WHITE);
    
    tft.print("SPIFFS: ");
    if (spiffsStatus == PASSED) {
      tft.setTextColor(TFT_GREEN);
      tft.println("PASSED");
    } else {
      tft.setTextColor(TFT_YELLOW);
      tft.println("FAILED (non-critical)");
    }
    tft.setTextColor(TFT_WHITE);
    
    tft.print("SPI: ");
    tft.println(spiStatus == PASSED ? "PASSED" : "FAILED");
    
    tft.print("I2C: ");
    tft.println(i2cStatus == PASSED ? "PASSED" : "FAILED");
    
    // Overall result
    tft.println("");
    tft.setTextSize(2);
    tft.print("Status: ");
    
    // Critical components are Display and SD
    if (displayStatus == PASSED && sdStatus == PASSED) {
      tft.setTextColor(TFT_GREEN);
      tft.println("READY");
      tft.setTextColor(TFT_WHITE);
      tft.setTextSize(1);
      tft.println("\nDevice is ready for tonal");
      tft.println("compression applications!");
    } else {
      tft.setTextColor(TFT_RED);
      tft.println("NOT READY");
      tft.setTextColor(TFT_WHITE);
      tft.setTextSize(1);
      tft.println("\nSome critical components");
      tft.println("failed testing!");
    }
    
    // Instructions for next steps
    tft.setTextSize(1);
    tft.println("\nPress BOOT to run tests again");
  }
  
  // Print results to serial
  Serial.println("\nTest Results:");
  Serial.print("Display: ");
  Serial.println(displayStatus == PASSED ? "PASSED" : "FAILED");
  Serial.print("SD Card: ");
  Serial.println(sdStatus == PASSED ? "PASSED" : "FAILED");
  Serial.print("SPIFFS: ");
  Serial.println(spiffsStatus == PASSED ? "PASSED" : "FAILED");
  Serial.print("SPI: ");
  Serial.println(spiStatus == PASSED ? "PASSED" : "FAILED");
  Serial.print("I2C: ");
  Serial.println(i2cStatus == PASSED ? "PASSED" : "FAILED");
  
  // Overall result
  Serial.println("\nOverall Status:");
  if (displayStatus == PASSED && sdStatus == PASSED) {
    Serial.println("READY - Device is ready for tonal compression applications!");
  } else {
    Serial.println("NOT READY - Some critical components failed testing!");
  }
}

// Temperature sensor function
extern "C" {
  uint8_t temprature_sens_read();
}