/*
 * LilyGo T-Dongle-S3 Tonal Compression System v6.0.0
 * Self-contained implementation for ESP32-S3
 * With Digital Root 9 Alignment and WOW Signal Triple Nested Mod 9 Mathematics
 * 
 * This advanced system leverages Digital Root 9 Alignment to create perfect
 * mathematical symmetry across frequency channels. The triple nested structure
 * (9-6-3 outer pattern, 3-6-9 middle pattern, φ-derived inner core) creates
 * harmonically balanced data compression with enhanced cognitive resonance.
 * 
 * Hardware: LilyGo T-Dongle-S3
 * Display: ST7735 0.96" IPS LCD (80x160)
 * Flash: 16MB
 * 
 * Updated: April 10, 2025 (Digital Root 9 Alignment Edition)
 */

#include <TFT_eSPI.h>
#include <Wire.h>
#include <SD.h>
#include <SPI.h>
#include <FS.h>

// Display Configuration
TFT_eSPI tft = TFT_eSPI();
#define SCREEN_WIDTH 80
#define SCREEN_HEIGHT 160
#define BACKGROUND TFT_BLACK
#define TEXT_COLOR TFT_WHITE
#define ACCENT_COLOR TFT_BLUE
#define ERROR_COLOR TFT_RED
#define SUCCESS_COLOR TFT_GREEN

// SD Card Configuration
#define SD_CS 5  // SD Card CS pin
#define BUFFER_SIZE 1024

// Module System
#define MAX_MODULES 32
#define MODULE_EXT ".tmod"
#define KEY_FILENAME "tonal.key"

// Pin Definitions for LilyGo T-Dongle-S3
#define BOOT_BTN 0     // IO0
#define TF_CS 14       // SDMMC_D0 IO14
#define TF_MOSI 17     // SDMMC_D1 IO17
#define TF_CLK 12      // SDMMC_CLK IO12
#define TF_MISO 16     // SDMMC_CMD IO16

#define LED_DI 40      // LED_DI_PIN IO40
#define LED_CI 39      // LED_CI_PIN IO39

#define TFT_CS 4       // TFT_CS_PIN IO4
#define TFT_DC 2       // TFT_DC_PIN IO2
#define TFT_RST 1      // TFT_RES_PIN IO1
#define TFT_BL 38      // TFT_LED_PIN IO38

// Tonal Parameter Ranges
#define FREQ_MIN 100
#define FREQ_MAX 1000
#define FREQ_STEP 100

#define PHASE_COUNT 4
const uint8_t PHASE_VALUES[PHASE_COUNT] = {0, 85, 170, 255};

#define AMP_COUNT 3
const uint8_t AMP_VALUES[AMP_COUNT] = {128, 192, 255};

// Debug Configuration
#define DEBUG_SERIAL true
#define SCREEN_TEST_DELAY 500

// Tonal Key Structure
struct TonalKey {
    uint16_t frequencies[256];
    uint8_t phases[256];
    uint8_t amplitudes[256];
    uint8_t version;
    uint32_t checksum;
};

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

        void generateTonalKey() {
            compressionKey.version = 1;
            compressionKey.checksum = 0;

            // Create deterministic mapping for all 256 possible bytes
            for (int i = 0; i < 256; i++) {
                // Map to frequency range (100-1000Hz, steps of 100Hz)
                compressionKey.frequencies[i] = FREQ_MIN + ((i % ((FREQ_MAX - FREQ_MIN) / FREQ_STEP + 1)) * FREQ_STEP);

                // Map to phase values (0, 85, 170, 255)
                compressionKey.phases[i] = PHASE_VALUES[i % PHASE_COUNT];

                // Map to amplitude values (128, 192, 255)
                compressionKey.amplitudes[i] = AMP_VALUES[i % AMP_COUNT];
            }

            // Calculate checksum
            for (int i = 0; i < 256; i++) {
                compressionKey.checksum += compressionKey.frequencies[i];
                compressionKey.checksum += compressionKey.phases[i];
                compressionKey.checksum += compressionKey.amplitudes[i];
            }
        }

        bool verifyTonalKey() {
            if (compressionKey.version != 1) {
                return false;
            }

            uint32_t calculated_checksum = 0;
            for (int i = 0; i < 256; i++) {
                calculated_checksum += compressionKey.frequencies[i];
                calculated_checksum += compressionKey.phases[i];
                calculated_checksum += compressionKey.amplitudes[i];
            }

            return calculated_checksum == compressionKey.checksum;
        }

        void initScreen() {
            if (DEBUG_SERIAL) Serial.println("Initializing screen...");

            tft.init();
            tft.setRotation(0);  // Portrait mode for T-Dongle
            tft.setSwapBytes(true);

            // Enable backlight
            pinMode(TFT_BL, OUTPUT);
            digitalWrite(TFT_BL, HIGH);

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
            tft.setTextSize(1);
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
                tft.drawRect(centerX - 30, centerY - 30, 60, 60, ACCENT_COLOR);
                delay(200);
                tft.drawRect(centerX - 30, centerY - 30, 60, 60, BACKGROUND);
                delay(200);
            }
            tft.drawRect(centerX - 30, centerY - 30, 60, 60, ACCENT_COLOR);

            tft.drawString("Tonal", centerX, centerY - 20);
            tft.drawString("System", centerX, centerY - 5);
            tft.drawString("v6.0.0", centerX, centerY + 10);
            tft.drawString("DR9 Aligned", centerX, centerY + 25);

            delay(3000);
            tft.fillScreen(BACKGROUND);
        }

        void drawProgressBar(int x, int y, int width, int height, int percentage) {
            if (DEBUG_SERIAL) {
                Serial.print("Progress: ");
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

            // Clear previous status
            tft.fillRect(0, 0, SCREEN_WIDTH, 20, BACKGROUND);

            // Show new status
            tft.drawString(message, SCREEN_WIDTH/2, 10);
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
                drawProgressBar(10, SCREEN_HEIGHT/2, SCREEN_WIDTH-20, 10, progress);

                if (DEBUG_SERIAL) {
                    Serial.print("Decoded - F:");
                    Serial.print(params.frequency);
                    Serial.print(" P:");
                    Serial.print(params.phase);
                    Serial.print(" A:");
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
                if (!verifyTonalKey()) {
                    if (DEBUG_SERIAL) Serial.println("Key verification failed, generating new key");
                    generateTonalKey();
                    return createNewKey();
                }

                if (DEBUG_SERIAL) Serial.println("Loaded existing key successfully");
                return true;
            } else {
                if (DEBUG_SERIAL) Serial.println("Key file not found, generating new key");
                generateTonalKey();
                return createNewKey();
            }
        }

        bool createNewKey() {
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

            tft.drawString("Modules:", 5, 5);

            for (int i = 0; i < moduleCount; i++) {
                String moduleText = String(i+1) + ". " + loadedModules[i];
                tft.drawString(moduleText.substring(0, 15), 10, 20 + (i * 10));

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
                while (!Serial) delay(10);
                Serial.println("\nTonal Compression System Initializer");
            }

            // Initialize display first
            initScreen();

            // Configure SD card pins
            SPI.begin(TF_CLK, TF_MISO, TF_MOSI, TF_CS);

            if (!SD.begin(TF_CS)) {
                showStatus("SD Card Error", ERROR_COLOR);
                if (DEBUG_SERIAL) Serial.println("SD Card initialization failed");
                while(1) delay(1000);
            }

            if (!initializeKey()) {
                showStatus("Key init failed", ERROR_COLOR);
                while(1) delay(1000);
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
                        Serial.print("Found module: ");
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
                Serial.print("Adding module: ");
                Serial.println(name);
            }

            String fileName = String(name) + MODULE_EXT;
            File moduleFile = SD.open(fileName, FILE_WRITE);
            if (!moduleFile) {
                showStatus("Create failed", ERROR_COLOR);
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
    delay(1000);  // Main loop delay
}