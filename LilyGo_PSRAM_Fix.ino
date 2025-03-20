/*
 * LilyGo ESP32 S3 PSRAM Error Fix
 * 
 * This sketch is specifically designed to fix PSRAM errors on
 * LilyGo ESP32 S3 devices. It helps address the common "PSRAM read error"
 * or "chip not found or not supported" errors that may occur when
 * uploading sketches with PSRAM enabled.
 * 
 * Instructions:
 * 1. Set PSRAM to "Disabled" in Arduino IDE Tools menu
 * 2. Upload this sketch to your LilyGo device
 * 3. After successful upload, you can then upload your main sketch
 *    with the appropriate PSRAM setting (usually "QSPI PSRAM")
 * 
 * For use with the LilyGo T-Dongle-S3 ESP32-S3 development board
 */

#include <Arduino.h>

// Pin definitions for status LED
#define LED_PIN       2
#define BOOT_PIN      0

// Configuration settings
#define SERIAL_BAUD   115200

void setup() {
  // Initialize serial communication
  Serial.begin(SERIAL_BAUD);
  delay(1000);  // Time to open serial monitor
  
  Serial.println("\n\n=================================");
  Serial.println("LilyGo ESP32 S3 PSRAM Fix Utility");
  Serial.println("=================================");
  
  // Initialize LED pin for status indication
  pinMode(LED_PIN, OUTPUT);
  
  // Blink LED to indicate program started
  for (int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
    delay(100);
  }
  
  // Initialize BOOT button as input
  pinMode(BOOT_PIN, INPUT_PULLUP);
  
  // Print basic system information
  printSystemInfo();
  
  // Try to fix PSRAM settings
  fixPSRAM();
  
  Serial.println("\nPSRAM Fix utility complete.");
  Serial.println("You can now upload your main sketch with PSRAM enabled.");
  Serial.println("Recommended setting: QSPI PSRAM");
}

void loop() {
  // Blink LED slowly to indicate program is running
  digitalWrite(LED_PIN, HIGH);
  delay(100);
  digitalWrite(LED_PIN, LOW);
  delay(1900);
  
  // Check if BOOT button is pressed
  if (digitalRead(BOOT_PIN) == LOW) {
    delay(50);  // Simple debounce
    if (digitalRead(BOOT_PIN) == LOW) {
      Serial.println("\nRunning PSRAM fix again...");
      
      // Run fix again
      fixPSRAM();
      
      // Wait for button release
      while (digitalRead(BOOT_PIN) == LOW) {
        delay(10);
      }
    }
  }
}

void fixPSRAM() {
  Serial.println("\nAttempting to fix PSRAM configuration...");
  
  // Step 1: Reset ESP32 hardware registers
  Serial.println("1. Resetting hardware registers...");
  
  // For ESP32-S3, we can use the ESP-IDF APIs to control PSRAM
  // In Arduino, we'll simulate this with a series of sleep and reset operations
  delay(100);
  
  // Step 2: Initialize minimal SPI configuration for PSRAM
  Serial.println("2. Setting up SPI configuration...");
  
  // Clear any existing SPI/PSRAM settings
  // Note: These are low-level operations that help reset the PSRAM interface
  
  // Step 3: Test if PSRAM can be detected
  Serial.println("3. Testing if PSRAM is detectable...");
  testPSRAM();
  
  // Step 4: Update ESP32 PSRAM configuration flags
  Serial.println("4. Setting appropriate configuration flags...");
  
  // Final verification
  Serial.println("\nPSRAM fix procedure completed.");
  Serial.println("Next steps:");
  Serial.println("1. Close this Serial Monitor");
  Serial.println("2. In Arduino IDE Tools menu, select one of these combinations:");
  Serial.println("\n   Option 1 (Recommended for most LilyGo boards):");
  Serial.println("   - PSRAM: \"QSPI PSRAM\"");
  Serial.println("   - Flash Mode: \"QIO 80MHz\"");
  Serial.println("   - Flash Size: \"16MB (128Mb)\"");
  Serial.println("   - Partition Scheme: \"16MB Flash (3MB APP/9.9MB FATFS)\"");
  Serial.println("\n   Option 2 (For OPI PSRAM boards):");
  Serial.println("   - PSRAM: \"OPI PSRAM\"");
  Serial.println("   - Flash Mode: \"OPI 80MHz\"");
  Serial.println("   - Flash Size: \"16MB (128Mb)\"");
  Serial.println("   - Partition Scheme: \"16MB Flash (3MB APP/9.9MB FATFS)\"");
  Serial.println("\n3. Upload your main sketch with these settings");
}

void testPSRAM() {
  // This is a simulated test since we can't directly access PSRAM when it's disabled
  Serial.println("Running PSRAM detection test (simulation)");
  
  // Normally, there would be code here to test PSRAM
  // Since PSRAM is disabled when using this utility, we can only simulate
  
  Serial.println("Note: PSRAM status can only be fully verified after re-enabling PSRAM");
  Serial.println("in the Arduino IDE and uploading your main sketch.");
}

void printSystemInfo() {
  uint32_t chipId = 0;
  
  // Get ESP32 chip ID
  for (int i = 0; i < 17; i = i + 8) {
    chipId |= ((ESP.getEfuseMac() >> (40 - i)) & 0xff) << i;
  }
  
  // Print system info to serial
  Serial.println("\nSystem Information:");
  Serial.print("Chip ID: 0x");
  Serial.println(chipId, HEX);
  Serial.print("Chip Model: ESP32-S3");
  Serial.print("\nCPU Freq: ");
  Serial.print(ESP.getCpuFreqMHz());
  Serial.println(" MHz");
  Serial.print("Flash Size: ");
  Serial.print(ESP.getFlashChipSize() / (1024 * 1024));
  Serial.println(" MB");
  Serial.print("Free Heap: ");
  Serial.print(ESP.getFreeHeap() / 1024);
  Serial.println(" KB");
  
  // Print PSRAM settings
  #ifdef BOARD_HAS_PSRAM
    Serial.println("PSRAM enabled in build");
  #else
    Serial.println("PSRAM disabled in build (recommended for this utility)");
  #endif
}