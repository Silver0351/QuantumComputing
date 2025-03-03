def create_native_executable():
    """Creates a native executable package with basic functionality"""
    try:
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED, False) as zf:
            # Create basic directories
            directories = ['components/', '.streamlit/']
            for directory in directories:
                zf.writestr(directory, '')

            # Add essential files
            files_to_include = {
                'main.py': 'main.py',
                'setup.py': 'setup.py',
                '.streamlit/config.toml': '.streamlit/config.toml'
            }

            # Add each file
            for src_path, dest_path in files_to_include.items():
                try:
                    with open(src_path, 'r', encoding='utf-8') as f:
                        zf.writestr(dest_path, f.read())
                except Exception as e:
                    logger.error(f"Error adding {src_path}: {str(e)}")
                    continue

            # Add requirements.txt with basic dependencies
            requirements = """
streamlit>=1.10.0
numpy>=1.21.0
pandas>=1.3.0
            """
            zf.writestr('requirements.txt', requirements.strip())

            # Add basic auto-installer script
            auto_installer = """
import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def install_requirements():
    try:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully")
        return True
    except Exception as e:
        print(f"❌ Error installing packages: {str(e)}")
        return False

def setup_environment():
    try:
        print("Setting up environment...")
        # Basic environment setup 
        os.makedirs('.streamlit', exist_ok=True)
        print("✅ Environment setup complete")
        return True
    except Exception as e:
        print(f"❌ Error setting up environment: {str(e)}")
        return False

def start_application():
    try:
        print("Starting application...")
        # Start Streamlit in a new process
        streamlit_process = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "main.py",
             "--server.port=5000", "--server.address=0.0.0.0"]
        )

        # Wait for server to start
        time.sleep(5)

        # Open web browser
        webbrowser.open('http://localhost:5000')
        return streamlit_process
    except Exception as e:
        print(f"❌ Error starting application: {str(e)}")
        return None

def main():
    try:
        print("🚀 Starting installation process...")
        
        if not install_requirements():
            print("Failed to install requirements")
            return
            
        if not setup_environment():
            print("Failed to setup environment")
            return
            
        process = start_application()
        if process is None:
            print("Failed to start application") 
            return
            
        print("✨ Application started successfully!")
        print("📋 Press Ctrl+C to exit")
        process.wait()
    except KeyboardInterrupt:
        print("\\n👋 Shutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
            """
            zf.writestr('auto_installer.py', auto_installer)

            # Add simple batch launcher
            launcher = """@echo off
echo Starting Application...
python auto_installer.py
            """
            zf.writestr('Launch Application.bat', launcher)

        return zip_buffer.getvalue()
    except Exception as e:
        logger.error(f"Error creating native executable: {str(e)}")
        return None