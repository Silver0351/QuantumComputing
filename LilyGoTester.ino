/*
 * LilyGo ESP32 S3 Hardware Diagnostic Tool
 * Performs comprehensive hardware tests with visual feedback
 */

#include <TFT_eSPI.h>
#include <Wire.h>
#include <esp_partition.h>
#include <WiFi.h>
#include <SPIFFS.h>
#include <SD.h> // Added for SD card support

// Display setup
TFT_eSPI tft = TFT_eSPI();

// Status LED
const int STATUS_LED = 38;

// Battery monitoring pin
const int BATT_PIN = 4;

// Button pins
const int BUTTON1 = 0;  // Boot button
const int BUTTON2 = 14; // User button


// Test results structure
struct TestResult {
    bool passed;
    String message;
};

class DiagnosticTester {
private:
    // Test counters
    int totalTests = 0;
    int passedTests = 0;

    void displayResult(const char* testName, TestResult result, unsigned long duration) {
        tft.setTextColor(result.passed ? TFT_GREEN : TFT_RED, TFT_BLACK);
        tft.printf("%s: %s\n", testName, result.passed ? "PASS" : "FAIL");
        tft.setTextColor(TFT_WHITE, TFT_BLACK);
        tft.println(result.message);
        tft.printf("Time: %ldms\n", duration);

        // Enhanced serial output
        Serial.printf("Test: %s\n", testName);
        Serial.printf("Status: %s\n", result.passed ? "PASS" : "FAIL");
        Serial.printf("Message: %s\n", result.message.c_str());
        Serial.printf("Duration: %ldms\n", duration);
        Serial.println("------------------------");

        totalTests++;
        if (result.passed) passedTests++;

        delay(1000);  // Allow time to read result
    }

public:
    DiagnosticTester() {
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
    }

    TestResult testDisplay() {
        TestResult result;

        tft.fillScreen(TFT_RED);
        delay(500);
        tft.fillScreen(TFT_GREEN);
        delay(500);
        tft.fillScreen(TFT_BLUE);
        delay(500);
        tft.fillScreen(TFT_BLACK);

        result.passed = true;
        result.message = "Color cycle complete";
        return result;
    }

    TestResult testMemory() {
        TestResult result;

        // Allocate and test memory
        const size_t testSize = 32768;
        uint8_t* testBuffer = (uint8_t*)malloc(testSize);

        if (testBuffer == NULL) {
            result.passed = false;
            result.message = "Memory allocation failed";
            return result;
        }

        // Write pattern
        for (size_t i = 0; i < testSize; i++) {
            testBuffer[i] = i & 0xFF;
        }

        // Verify pattern
        bool patternCorrect = true;
        for (size_t i = 0; i < testSize; i++) {
            if (testBuffer[i] != (i & 0xFF)) {
                patternCorrect = false;
                break;
            }
        }

        free(testBuffer);

        result.passed = patternCorrect;
        result.message = patternCorrect ? "32KB test passed" : "Pattern mismatch";
        return result;
    }

    TestResult testWiFi() {
        TestResult result;

        WiFi.mode(WIFI_STA);
        WiFi.disconnect();
        delay(100);

        int networks = WiFi.scanNetworks();

        result.passed = networks > 0;
        result.message = String(networks) + " networks found";
        return result;
    }

    TestResult testStorage() {
        TestResult result;

        if (!SPIFFS.begin(true)) {
            result.passed = false;
            result.message = "SPIFFS mount failed";
            return result;
        }

        // Create test file
        File testFile = SPIFFS.open("/test.txt", "w");
        if (!testFile) {
            result.passed = false;
            result.message = "File creation failed";
            return result;
        }

        testFile.println("Test data");
        testFile.close();

        // Verify file
        testFile = SPIFFS.open("/test.txt", "r");
        String content = testFile.readStringUntil('\n');
        testFile.close();

        SPIFFS.remove("/test.txt");

        result.passed = content == "Test data";
        result.message = result.passed ? "R/W test passed" : "Data mismatch";
        return result;
    }

    TestResult testGPIO() {
        TestResult result;

        // Test STATUS_LED
        digitalWrite(STATUS_LED, HIGH);
        delay(500);
        digitalWrite(STATUS_LED, LOW);

        result.passed = true;
        result.message = "LED cycle complete";
        return result;
    }

    TestResult testBatteryVoltage() {
        TestResult result;
        const int NUM_SAMPLES = 10;
        float voltageSum = 0;

        // Configure ADC
        analogSetWidth(12);
        analogSetAttenuation(ADC_11db);

        // Take multiple readings for better accuracy
        for(int i = 0; i < NUM_SAMPLES; i++) {
            int raw = analogRead(BATT_PIN);
            float voltage = (raw / 4095.0) * 3.3 * 2;  // Voltage divider
            voltageSum += voltage;
            delay(10);  // Short delay between readings
        }

        float avgVoltage = voltageSum / NUM_SAMPLES;
        result.passed = avgVoltage > 3.0;  // Minimum operating voltage

        // More detailed status message
        String status;
        if (avgVoltage > 4.0) status = "Excellent";
        else if (avgVoltage > 3.7) status = "Good";
        else if (avgVoltage > 3.3) status = "Fair";
        else status = "Low";

        result.message = "Battery: " + String(avgVoltage, 2) + "V (" + status + ")";
        return result;
    }

    TestResult testButtons() {
        TestResult result;

        pinMode(BUTTON1, INPUT);
        pinMode(BUTTON2, INPUT);

        tft.fillScreen(TFT_BLACK);
        tft.setCursor(0, 0);
        tft.println("Press both buttons");
        tft.println("within 5 seconds");

        unsigned long startTime = millis();
        bool button1Pressed = false;
        bool button2Pressed = false;

        while (millis() - startTime < 5000) {
            if (digitalRead(BUTTON1) == LOW) button1Pressed = true;
            if (digitalRead(BUTTON2) == LOW) button2Pressed = true;
            delay(100);
        }

        result.passed = button1Pressed && button2Pressed;
        result.message = button1Pressed && button2Pressed ?
                        "Both buttons work" :
                        "Button test failed";
        return result;
    }
    
    // Add SD card test if present
    TestResult testSDCard() {
        TestResult result;

        // LilyGo ESP32 S3 SD card pins
        const int SD_CS = 5;    // Chip select
        const int SD_SCK = 18;  // Clock
        const int SD_MISO = 19; // MISO
        const int SD_MOSI = 23; // MOSI

        SPI.begin(SD_SCK, SD_MISO, SD_MOSI, SD_CS);

        if (!SD.begin(SD_CS)) {
            result.passed = false;
            result.message = "SD init failed";
            return result;
        }

        // Create test file
        File testFile = SD.open("/test.txt", FILE_WRITE);
        if (!testFile) {
            result.passed = false;
            result.message = "File create failed";
            return result;
        }

        testFile.println("SD Test");
        testFile.close();

        // Verify file
        testFile = SD.open("/test.txt");
        String content = testFile.readStringUntil('\n');
        testFile.close();

        // Clean up
        SD.remove("/test.txt");

        result.passed = content == "SD Test";
        result.message = result.passed ? "SD card working" : "SD verify failed";
        return result;
    }

    void runAllTests() {
        tft.fillScreen(TFT_BLACK);
        tft.setCursor(0, 0);
        tft.println("Starting Tests...\n");

        unsigned long startTime;
        TestResult result;

        // Run each test with timing
        startTime = millis();
        result = testDisplay();
        displayResult("Display", result, millis() - startTime);

        startTime = millis();
        result = testMemory();
        displayResult("Memory", result, millis() - startTime);

        startTime = millis();
        result = testWiFi();
        displayResult("WiFi", result, millis() - startTime);

        startTime = millis();
        result = testStorage();
        displayResult("Storage", result, millis() - startTime);

        startTime = millis();
        result = testGPIO();
        displayResult("GPIO", result, millis() - startTime);

        startTime = millis();
        result = testBatteryVoltage();
        displayResult("Battery", result, millis() - startTime);

        startTime = millis();
        result = testButtons();
        displayResult("Buttons", result, millis() - startTime);

        startTime = millis();
        result = testSDCard();
        displayResult("SD Card", result, millis() - startTime);

        // Show enhanced summary
        tft.println("\nTest Summary:");
        tft.printf("Passed: %d/%d (%.1f%%)\n", passedTests, totalTests, 
                   (passedTests * 100.0) / totalTests);

        // Serial summary
        Serial.println("\n=== Test Summary ===");
        Serial.printf("Total Tests: %d\n", totalTests);
        Serial.printf("Passed: %d\n", passedTests);
        Serial.printf("Failed: %d\n", totalTests - passedTests);
        Serial.printf("Success Rate: %.1f%%\n", (passedTests * 100.0) / totalTests);
        Serial.println("==================");

        // Indicate overall status with LED pattern
        if (passedTests == totalTests) {
            // Success pattern - solid on
            digitalWrite(STATUS_LED, HIGH);
        } else if (passedTests == 0) {
            // Complete failure pattern - fast blink
            while(1) {
                digitalWrite(STATUS_LED, !digitalRead(STATUS_LED));
                delay(200);
            }
        } else {
            // Partial success pattern - slow blink
            while(1) {
                digitalWrite(STATUS_LED, !digitalRead(STATUS_LED));
                delay(1000);
            }
        }
    }
};

DiagnosticTester tester;

void setup() {
    tester.runAllTests();
}

void loop() {
    // Nothing to do in loop
    delay(1000);
}