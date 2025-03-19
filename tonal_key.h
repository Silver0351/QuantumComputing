/*
 * Tonal Compression Key Configuration
 * Defines the mapping between data bytes and tonal parameters
 */

#ifndef TONAL_KEY_H
#define TONAL_KEY_H

#include <stdint.h>

// Key Version
#define TONAL_KEY_VERSION 1
#define KEY_FILENAME "tonal.key"

// Tonal Parameter Ranges
#define FREQ_MIN 100
#define FREQ_MAX 1000
#define FREQ_STEP 100

#define PHASE_COUNT 4
const uint8_t PHASE_VALUES[PHASE_COUNT] = {0, 85, 170, 255};  // Changed from {0, 90, 180, 270}

#define AMP_COUNT 3
const uint8_t AMP_VALUES[AMP_COUNT] = {128, 192, 255};  // Changed to direct uint8_t values

// Key structure for storing frequency/phase/amplitude mapping
struct TonalKey {
    uint16_t frequencies[256];
    uint8_t phases[256];
    uint8_t amplitudes[256];
    uint8_t version;
    uint32_t checksum;
};

// Generate a deterministic key mapping
void generateTonalKey(TonalKey* key) {
    key->version = TONAL_KEY_VERSION;
    key->checksum = 0;

    // Create deterministic mapping for all 256 possible bytes
    for (int i = 0; i < 256; i++) {
        // Map to frequency range (100-1000Hz, steps of 100Hz)
        key->frequencies[i] = FREQ_MIN + ((i % ((FREQ_MAX - FREQ_MIN) / FREQ_STEP + 1)) * FREQ_STEP);

        // Map to phase values (0, 85, 170, 255)
        key->phases[i] = PHASE_VALUES[i % PHASE_COUNT];

        // Map to amplitude values (128, 192, 255)
        key->amplitudes[i] = AMP_VALUES[i % AMP_COUNT];
    }

    // Calculate checksum
    for (int i = 0; i < 256; i++) {
        key->checksum += key->frequencies[i];
        key->checksum += key->phases[i];
        key->checksum += key->amplitudes[i];
    }
}

// Verify key integrity
bool verifyTonalKey(const TonalKey* key) {
    if (key->version != TONAL_KEY_VERSION) {
        return false;
    }

    uint32_t calculated_checksum = 0;
    for (int i = 0; i < 256; i++) {
        calculated_checksum += key->frequencies[i];
        calculated_checksum += key->phases[i];
        calculated_checksum += key->amplitudes[i];
    }

    return calculated_checksum == key->checksum;
}

#endif // TONAL_KEY_H