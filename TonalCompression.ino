/*
 * Advanced Tonal Compression System for ESP32 S3
 * Module-based initializer with LCD TUI support
 * Debug version with screen validation
 */

#include <TFT_eSPI.h>
#include <Wire.h>
#include <SD.h>
#include <SPI.h>
#include <FS.h>
#include "tonal_key.h"

// Display Configuration
TFT_eSPI tft = TFT_eSPI();
#define SCREEN_WIDTH 170
#define SCREEN_HEIGHT 320
#define BACKGROUND TFT_BLACK
#define TEXT_COLOR TFT_WHITE
#define ACCENT_COLOR TFT_BLUE
#define ERROR_COLOR TFT_RED
#define SUCCESS_COLOR TFT_GREEN

// SD Card Configuration
#define SD_CS 5
#define BUFFER_SIZE 1024

// Module System
#define MAX_MODULES 32
#define MODULE_EXT ".tmod"

// Debug Configuration
#define DEBUG_SERIAL true
#define SCREEN_TEST_DELAY 500

// Tonal Parameters Structure
struct TonalParams {
    uint16_t frequency;
    uint8_t phase;
    uint8_t amplitude;
};

class ModuleInitializer {
    private:
        File dataFile;
        uint32_t totalBytes;
        uint32_t processedBytes;
        String loadedModules[MAX_MODULES];
        int moduleCount = 0;
        TonalKey compressionKey;

        // Screen initialization and validation
        void initScreen() {
            if (DEBUG_SERIAL) Serial.println("Initializing screen...");

            tft.init();
            tft.setRotation(1);  // Landscape

            // Screen test pattern
            testScreenDisplay();

            resetScreen();
            if (DEBUG_SERIAL) Serial.println("Screen initialization complete");
        }

        void testScreenDisplay() {
            // Flash screen with different colors to verify display
            uint16_t testColors[] = {TFT_RED, TFT_GREEN, TFT_BLUE, TFT_WHITE};

            for (uint16_t color : testColors) {
                tft.fillScreen(color);
                delay(SCREEN_TEST_DELAY);
                if (DEBUG_SERIAL) {
                    Serial.print("Testing screen color: 0x");
                    Serial.println(color, HEX);
                }
            }
        }

        void resetScreen() {
            if (DEBUG_SERIAL) Serial.println("Resetting screen...");
            tft.fillScreen(BACKGROUND);
            tft.setTextSize(2);
            showSplashScreen();
        }

        void showSplashScreen() {
            if (DEBUG_SERIAL) Serial.println("Showing splash screen");

            tft.setTextColor(TEXT_COLOR, BACKGROUND);
            tft.setTextDatum(MC_DATUM);

            int centerX = SCREEN_WIDTH / 2;
            int centerY = SCREEN_HEIGHT / 2;

            // Animated border
            for (int i = 0; i < 4; i++) {
                tft.drawRect(centerX - 60, centerY - 40, 120, 80, ACCENT_COLOR);
                delay(200);
                tft.drawRect(centerX - 60, centerY - 40, 120, 80, BACKGROUND);
                delay(200);
            }
            tft.drawRect(centerX - 60, centerY - 40, 120, 80, ACCENT_COLOR);

            tft.drawString("Tonal System", centerX, centerY - 20);
            tft.drawString("Initializer", centerX, centerY + 20);

            delay(2000);
            tft.fillScreen(BACKGROUND);
        }

        void drawProgressBar(int x, int y, int width, int height, int percentage) {
            if (DEBUG_SERIAL) {
                Serial.print("Drawing progress bar: ");
                Serial.print(percentage);
                Serial.println("%");
            }

            tft.drawRect(x, y, width, height, TEXT_COLOR);
            int fillWidth = (percentage * (width - 4)) / 100;
            tft.fillRect(x + 2, y + 2, fillWidth, height - 4, ACCENT_COLOR);
        }

        void showStatus(const char* message, uint16_t color = TEXT_COLOR) {
            if (DEBUG_SERIAL) {
                Serial.print("Status: ");
                Serial.println(message);
            }

            tft.setTextColor(color, BACKGROUND);
            tft.setTextDatum(MC_DATUM);
            tft.drawString(message, SCREEN_WIDTH/2, 40);
        }

        bool loadModule(const char* moduleName) {
            if (DEBUG_SERIAL) {
                Serial.print("Loading module: ");
                Serial.println(moduleName);
            }

            String fileName = String(moduleName) + MODULE_EXT;
            if (!SD.exists(fileName)) {
                showStatus("Module not found", ERROR_COLOR);
                return false;
            }

            File moduleFile = SD.open(fileName, FILE_READ);
            if (!moduleFile) {
                showStatus("Failed to open module", ERROR_COLOR);
                return false;
            }

            totalBytes = moduleFile.size();
            processedBytes = 0;
            uint8_t buffer[BUFFER_SIZE];
            size_t bytesRead;

            showStatus("Loading module...");

            while ((bytesRead = moduleFile.read(buffer, BUFFER_SIZE)) > 0) {
                TonalParams params = decodeTonalData(buffer, bytesRead);
                processedBytes += bytesRead;

                int progress = (processedBytes * 100) / totalBytes;
                drawProgressBar(20, SCREEN_HEIGHT/2, SCREEN_WIDTH-40, 20, progress);

                if (DEBUG_SERIAL) {
                    Serial.print("Decoded parameters - Freq: ");
                    Serial.print(params.frequency);
                    Serial.print(", Phase: ");
                    Serial.print(params.phase);
                    Serial.print(", Amp: ");
                    Serial.println(params.amplitude);
                }
            }

            moduleFile.close();

            if (moduleCount < MAX_MODULES) {
                loadedModules[moduleCount++] = moduleName;
                showStatus("Module loaded", SUCCESS_COLOR);
                return true;
            }

            showStatus("Too many modules", ERROR_COLOR);
            return false;
        }

        bool initializeKey() {
            if (DEBUG_SERIAL) Serial.println("Initializing tonal key...");

            // Check if key file exists
            if (SD.exists(KEY_FILENAME)) {
                File keyFile = SD.open(KEY_FILENAME, FILE_READ);
                if (!keyFile) {
                    showStatus("Failed to read key", ERROR_COLOR);
                    return false;
                }

                // Read existing key
                keyFile.read((uint8_t*)&compressionKey, sizeof(TonalKey));
                keyFile.close();

                // Verify key integrity
                if (!verifyTonalKey(&compressionKey)) {
                    if (DEBUG_SERIAL) Serial.println("Key verification failed, generating new key");
                    return createNewKey();
                }

                if (DEBUG_SERIAL) Serial.println("Loaded existing key successfully");
                return true;
            } else {
                if (DEBUG_SERIAL) Serial.println("Key file not found, generating new key");
                return createNewKey();
            }
        }

        bool createNewKey() {
            // Generate new key
            generateTonalKey(&compressionKey);

            // Save key to SD card
            File keyFile = SD.open(KEY_FILENAME, FILE_WRITE);
            if (!keyFile) {
                showStatus("Failed to save key", ERROR_COLOR);
                return false;
            }

            keyFile.write((uint8_t*)&compressionKey, sizeof(TonalKey));
            keyFile.close();

            if (DEBUG_SERIAL) Serial.println("New key generated and saved");
            return true;
        }


        TonalParams decodeTonalData(uint8_t* data, size_t length) {
            TonalParams params;
            uint8_t index = data[0];  // Use first byte as index
            params.frequency = compressionKey.frequencies[index];
            params.phase = compressionKey.phases[index];
            params.amplitude = compressionKey.amplitudes[index];
            return params;
        }

        void displayModuleList() {
            if (DEBUG_SERIAL) {
                Serial.println("Displaying module list");
                Serial.print("Total modules: ");
                Serial.println(moduleCount);
            }

            tft.fillScreen(BACKGROUND);
            tft.setTextColor(TEXT_COLOR, BACKGROUND);
            tft.setTextDatum(TL_DATUM);

            tft.drawString("Loaded Modules:", 10, 10);

            for (int i = 0; i < moduleCount; i++) {
                String moduleText = String(i+1) + ". " + loadedModules[i];
                tft.drawString(moduleText, 20, 40 + (i * 30));

                if (DEBUG_SERIAL) {
                    Serial.print("Module ");
                    Serial.print(i+1);
                    Serial.print(": ");
                    Serial.println(loadedModules[i]);
                }
            }
        }

    public:
        ModuleInitializer() {
            if (DEBUG_SERIAL) {
                Serial.begin(115200);
                Serial.println("\nTonal Compression System Initializer");
            }

            initScreen();

            if (!SD.begin(SD_CS)) {
                showStatus("SD Card Error", ERROR_COLOR);
                if (DEBUG_SERIAL) Serial.println("SD Card initialization failed");
                while(1);
            }

            if (!initializeKey()) {
                showStatus("Key initialization failed", ERROR_COLOR);
                while(1);
            }

            if (DEBUG_SERIAL) Serial.println("System initialized successfully");
            showStatus("System Ready", SUCCESS_COLOR);
        }

        void begin() {
            if (DEBUG_SERIAL) Serial.println("Beginning module scan...");

            File root = SD.open("/");
            while (File entry = root.openNextFile()) {
                String fileName = String(entry.name());
                if (fileName.endsWith(MODULE_EXT)) {
                    if (DEBUG_SERIAL) {
                        Serial.print("Found module file: ");
                        Serial.println(fileName);
                    }
                    loadModule(fileName.substring(0, fileName.length()-5).c_str());
                }
                entry.close();
            }
            root.close();

            displayModuleList();
        }

        bool addModule(const char* name, const uint8_t* data, size_t length) {
            if (DEBUG_SERIAL) {
                Serial.print("Adding new module: ");
                Serial.println(name);
            }

            String fileName = String(name) + MODULE_EXT;
            File moduleFile = SD.open(fileName, FILE_WRITE);
            if (!moduleFile) {
                showStatus("Failed to create module", ERROR_COLOR);
                return false;
            }

            showStatus("Creating module...");
            moduleFile.write(data, length);
            moduleFile.close();

            return loadModule(name);
        }
};

ModuleInitializer initializer;

void setup() {
    Wire.begin();
    initializer.begin();
}

void loop() {
    delay(1000);
}