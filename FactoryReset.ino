/*
 * LilyGo ESP32 S3 Factory Reset Tool
 * This sketch safely restores the device to factory defaults
 * with progress indication on the built-in display
 */

#include <TFT_eSPI.h>
#include <nvs_flash.h>
#include <esp_partition.h>
#include <esp_system.h>

// Display setup
TFT_eSPI tft = TFT_eSPI();

// Status LED (built into LilyGo ESP32 S3)
const int STATUS_LED = 38;

// Progress tracking
int resetProgress = 0;

void setup() {
  // Initialize serial for debugging
  Serial.begin(115200);
  
  // Initialize display
  tft.init();
  tft.setRotation(1); // Landscape
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(2);
  
  // Initialize LED
  pinMode(STATUS_LED, OUTPUT);
  digitalWrite(STATUS_LED, HIGH);
  
  // Show initial message
  displayMessage("Factory Reset", "Starting...", 0);
  delay(2000);
  
  // Begin reset process
  performFactoryReset();
}

void loop() {
  // Nothing to do in loop
  delay(1000);
}

void displayMessage(const char* title, const char* message, int progress) {
  tft.fillScreen(TFT_BLACK);
  
  // Display title
  tft.setCursor(10, 10);
  tft.setTextColor(TFT_YELLOW, TFT_BLACK);
  tft.println(title);
  
  // Display message
  tft.setCursor(10, 40);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.println(message);
  
  // Display progress bar if applicable
  if (progress > 0) {
    int barWidth = (progress * 220) / 100;
    tft.drawRect(10, 80, 220, 20, TFT_WHITE);
    tft.fillRect(10, 80, barWidth, 20, TFT_GREEN);
  }
}

void performFactoryReset() {
  // Step 1: Clear NVS
  displayMessage("Factory Reset", "Clearing Settings...", 20);
  if (nvs_flash_erase() != ESP_OK) {
    displayError("NVS Erase Failed");
    return;
  }
  if (nvs_flash_init() != ESP_OK) {
    displayError("NVS Init Failed");
    return;
  }
  
  // Step 2: Reset WiFi settings
  displayMessage("Factory Reset", "Resetting WiFi...", 40);
  WiFi.disconnect(true);
  WiFi.mode(WIFI_OFF);
  
  // Step 3: Clear SPIFFS
  displayMessage("Factory Reset", "Clearing Storage...", 60);
  if (!SPIFFS.format()) {
    displayError("Storage Clear Failed");
    return;
  }
  
  // Step 4: Reset system preferences
  displayMessage("Factory Reset", "Resetting Preferences...", 80);
  preferences_t prefs;
  preferences_begin(&prefs, "system", false);
  preferences_clear(&prefs);
  preferences_end(&prefs);
  
  // Final Step: Show completion
  displayMessage("Factory Reset", "Reset Complete!", 100);
  digitalWrite(STATUS_LED, LOW);
  
  // Wait a moment before rebooting
  delay(3000);
  
  // Reboot the device
  displayMessage("Factory Reset", "Rebooting...", 100);
  delay(1000);
  ESP.restart();
}

void displayError(const char* error) {
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_RED, TFT_BLACK);
  tft.setCursor(10, 10);
  tft.println("ERROR");
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setCursor(10, 40);
  tft.println(error);
  tft.setCursor(10, 70);
  tft.println("Please try again");
  
  // Blink LED to indicate error
  while(1) {
    digitalWrite(STATUS_LED, !digitalRead(STATUS_LED));
    delay(500);
  }
}
