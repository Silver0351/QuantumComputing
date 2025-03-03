
import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def install_requirements():
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def setup_environment():
    print("Setting up quantum virtual environment...")

    # Import and verify components
    from components.quantum_simulator.state_manager import StateManager
    state_manager = StateManager()

    print("Environment setup complete!")

def start_application():
    print("Starting Quantum Computing Platform...")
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

def main():
    try:
        install_requirements()
        setup_environment()
        process = start_application()
        print("Application started successfully!")
        print("Press Ctrl+C to exit")
        process.wait()
    except KeyboardInterrupt:
        print("\nShutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {str(e)}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
