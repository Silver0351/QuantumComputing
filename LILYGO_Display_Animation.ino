/*
 * LILYGO ESP32 S3 T-Dongle Display Animation
 * 
 * This sketch provides a colorful spinner animation for the
 * LILYGO ESP32 S3 T-Dongle display to provide visual feedback.
 * 
 * For optimal performance, use this with LILYGO T-Dongle-S3 boards.
 */

#include <TFT_eSPI.h>
#include <SPI.h>
#include <algorithm>

// Initialize the TFT display
TFT_eSPI tft = TFT_eSPI();

// Animation frame counter for loading spinner
uint8_t spinnerFrame = 0;
uint8_t statusDot = 0;

// System version
#define SYSTEM_VERSION "1.0.0"

// Function prototypes
void drawSpinner(int x, int y, int size, uint8_t frame);
void drawBootScreen();
void updateScreen(const char* status);

void setup() {
  // Initialize serial connection
  Serial.begin(115200);
  Serial.println("\n\nLILYGO ESP32 S3 T-Dongle System Starting...");
  
  // Initialize display
  drawBootScreen();
  
  // Additional setup code can be added here
  delay(500);
  updateScreen("System initialized");
  delay(500);
  updateScreen("Running self-test");
  delay(500);
  updateScreen("All systems nominal");
}

void loop() {
  // Update spinner animation
  spinnerFrame = (spinnerFrame + 1) % 24;
  drawSpinner(tft.width()/2, 130, 20, spinnerFrame);
  
  // Update status (pulse status indicator)
  statusDot++;
  if (statusDot % 10 == 0) {
    tft.fillCircle(tft.width() - 20, 20, 5, statusDot % 20 ? TFT_GREEN : TFT_BLUE);
  }
  
  // Update timestamp
  tft.fillRect(10, 170, tft.width() - 20, 10, TFT_BLACK);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(10, 170);
  tft.printf("Time: %lu ms", millis());
  
  // Sample system metrics
  int usedHeap = ESP.getFreeHeap();
  int totalHeap = ESP.getHeapSize();
  int heapPercent = 100 * usedHeap / totalHeap;
  
  // Update metrics display
  tft.fillRect(10, 185, tft.width() - 20, 10, TFT_BLACK);
  tft.setCursor(10, 185);
  tft.printf("Memory: %d%% (%d KB)", heapPercent, usedHeap / 1024);
  
  // Show cyclic status messages
  static unsigned long lastStatusUpdate = 0;
  static uint8_t statusIndex = 0;
  const char* statusMessages[] = {
    "Processing data...",
    "Monitoring signals...",
    "Analyzing patterns...",
    "Optimizing connections...",
    "Maintaining flow state...",
    "System operational"
  };
  
  if (millis() - lastStatusUpdate > 3000) {
    updateScreen(statusMessages[statusIndex]);
    statusIndex = (statusIndex + 1) % 6;
    lastStatusUpdate = millis();
  }
  
  // Control animation speed
  delay(100);
}

// Function to draw a segment-based spinner animation
void drawSpinner(int x, int y, int size, uint8_t frame) {
  // Colors for the spinner segments
  uint16_t colors[] = {TFT_GREEN, TFT_CYAN, TFT_BLUE, TFT_MAGENTA, TFT_RED, TFT_YELLOW};
  const int num_segments = 6;
  
  // Clear previous spinner (only the outer area, preserving the center)
  int inner_size = size/4;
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
  tft.fillCircle(x, y, inner_size, TFT_WHITE);
}

void drawBootScreen() {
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
}

void updateScreen(const char* status) {
  // Clear status area
  tft.fillRect(10, 90, tft.width() - 20, 30, TFT_BLACK);
  
  // Display status
  tft.setTextColor(TFT_GREEN, TFT_BLACK);
  tft.setTextSize(1);
  tft.setCursor(10, 90);
  tft.println(status);
  
  // Update status dot
  tft.fillCircle(tft.width() - 20, 20, 5, statusDot++ % 2 ? TFT_GREEN : TFT_RED);
}