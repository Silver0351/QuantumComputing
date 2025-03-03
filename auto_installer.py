import requests
import platform
import subprocess
import zipfile
import os

def download_file(url, file_path):
    """Download a file from a URL and save it locally."""
    response = requests.get(url, verify=True)  # Ensure SSL verification
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"File downloaded to {file_path}")

def remove_untrusted_flag(file_path):
    """Remove the untrusted flag based on the operating system."""
    os_name = platform.system()
    if os_name == "Windows":
        try:
            # Remove the Zone.Identifier ADS using PowerShell
            subprocess.run(['powershell', '-Command', f'Remove-Item -Path "{file_path}:Zone.Identifier"'], check=True)
            print("Untrusted flag removed on Windows.")
        except subprocess.CalledProcessError as e:
            print(f"Failed to remove untrusted flag on Windows: {e}")
            print_manual_instructions(os_name, file_path)
    elif os_name == "Darwin":  # macOS
        try:
            # Remove the quarantine attribute
            subprocess.run(['xattr', '-d', 'com.apple.quarantine', file_path], check=True)
            print("Untrusted flag removed on macOS.")
        except subprocess.CalledProcessError as e:
            print(f"Failed to remove untrusted flag on macOS: {e}")
            print_manual_instructions(os_name, file_path)
    else:
        print("No untrusted flag action needed for this OS (e.g., Linux).")

def print_manual_instructions(os_name, file_path):
    """Provide manual instructions if automatic removal fails."""
    if os_name == "Windows":
        print("To manually unblock the file:")
        print("- Right-click the file > Properties > Check 'Unblock' > Apply > OK.")
    elif os_name == "Darwin":
        print("To manually remove the quarantine attribute:")
        print(f"- Open Terminal and run: xattr -d com.apple.quarantine {file_path}")

def extract_file(file_path, extract_path):
    """Extract a ZIP file to a specified directory."""
    try:
        with zipfile.ZipFile(file_path, "r") as zip_ref:
            zip_ref.extractall(extract_path)
        print(f"File extracted to {extract_path}")
    except zipfile.BadZipFile:
        print("Error: The file is not a valid ZIP or is corrupted.")

if __name__ == "__main__":
    # Create extract directory if it doesn't exist
    extract_path = "extracted_contents"
    os.makedirs(extract_path, exist_ok=True)

    try:
        # Process the file if it exists
        file_path = "QuantumPlatform.exe"
        if os.path.exists(file_path):
            # Step 1: Remove untrusted flag
            remove_untrusted_flag(file_path)
            
            # Step 2: Extract if it's a zip file
            if zipfile.is_zipfile(file_path):
                extract_file(file_path, extract_path)
            else:
                print("File is not a ZIP archive, proceeding with direct execution")
                
            print("\nSetup completed successfully!")
    except Exception as e:
        print(f"Error during setup: {e}")
        print("\nPlease try the manual instructions above if needed.")
