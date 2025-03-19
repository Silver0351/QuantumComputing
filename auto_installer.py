import requests
import platform
import subprocess
import zipfile
import os
import json
import sys

def check_python_version():
    """Verify Python version is 3.11 or newer."""
    if sys.version_info < (3, 11):
        print("Error: Python 3.11 or newer is required")
        print("Please install from https://www.python.org/downloads/")
        return False
    return True

def download_file(url, file_path):
    """Download a file from a URL and save it locally."""
    response = requests.get(url, verify=True)  # Ensure SSL verification
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"Downloaded: {file_path}")

def download_arduino_cli():
    """Download and setup Arduino CLI for automated board and library installation."""
    os_type = platform.system().lower()
    if os_type == "windows":
        url = "https://downloads.arduino.cc/arduino-cli/arduino-cli_latest_Windows_64bit.zip"
    elif os_type == "darwin":
        url = "https://downloads.arduino.cc/arduino-cli/arduino-cli_latest_macOS_64bit.tar.gz"
    else:
        url = "https://downloads.arduino.cc/arduino-cli/arduino-cli_latest_Linux_64bit.tar.gz"

    cli_zip = "arduino-cli.zip"
    download_file(url, cli_zip)

    with zipfile.ZipFile(cli_zip, 'r') as zip_ref:
        zip_ref.extractall("arduino-cli")

    os.remove(cli_zip)
    print("Arduino CLI downloaded and extracted")

def setup_esp32_support():
    """Configure ESP32 board support and required libraries."""
    try:
        # Add ESP32 board support
        subprocess.run([
            "arduino-cli", "core", "update-index", "--additional-urls",
            "https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json"
        ], check=True)

        subprocess.run([
            "arduino-cli", "core", "install", "esp32:esp32", "--additional-urls",
            "https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json"
        ], check=True)

        # Install required libraries
        libraries = ["TFT_eSPI", "SD"]
        for lib in libraries:
            subprocess.run(["arduino-cli", "lib", "install", lib], check=True)

        print("ESP32 support and libraries installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error setting up ESP32 support: {e}")
        return False

def configure_tft_library():
    """Configure TFT_eSPI library for T-Dongle-S3."""
    try:
        # Create User_Setup_Select.h configuration
        config = """
#define USER_SETUP_LOADED
#define ST7735_DRIVER
#define TFT_WIDTH 80
#define TFT_HEIGHT 160
#define ST7735_GREENTAB2
#define TFT_MISO 16
#define TFT_MOSI 17
#define TFT_SCLK 12
#define TFT_CS 4
#define TFT_DC 2
#define TFT_RST 1
#define TFT_BL 38
#define TFT_BACKLIGHT_ON HIGH
        """

        # Find TFT_eSPI library path and update configuration
        lib_path = "libraries/TFT_eSPI"
        if os.path.exists(lib_path):
            with open(f"{lib_path}/User_Setup_Select.h", "w") as f:
                f.write(config)
            print("TFT_eSPI configured for T-Dongle-S3")
            return True
    except Exception as e:
        print(f"Error configuring TFT_eSPI: {e}")
        return False

def main():
    print("Starting Tonal Compression System Setup...")

    if not check_python_version():
        return

    try:
        print("\nDownloading Arduino CLI...")
        download_arduino_cli()

        print("\nSetting up ESP32 support...")
        if not setup_esp32_support():
            print("Failed to setup ESP32 support")
            return

        print("\nConfiguring TFT_eSPI library...")
        if not configure_tft_library():
            print("Failed to configure TFT_eSPI")
            return

        print("\nSetup completed successfully!")
        print("You can now upload the tonal compression system to your T-Dongle-S3")

    except Exception as e:
        print(f"\nError during setup: {e}")
        print("Please try again or contact support for assistance")

if __name__ == "__main__":
    main()