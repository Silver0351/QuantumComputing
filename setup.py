import os
import subprocess
import sys
import time

def check_python_version():
    """Verify Python version compatibility"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print("✅ Python version check passed")

def install_requirements():
    """Install required packages"""
    print("\nInstalling required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Package installation complete")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        sys.exit(1)

def verify_quantum_components():
    """Verify quantum simulator components"""
    print("\nVerifying quantum components...")
    try:
        # Import and test key components
        from components.quantum_simulator.state_manager import StateManager
        from components.quantum_simulator.temporal_engine import TemporalEngine
        from components.quantum_simulator.compression_core import CompressionCore
        
        # Test initialization
        state_manager = StateManager()
        temporal_engine = TemporalEngine()
        compression_core = CompressionCore()
        
        print("✅ Quantum components verified")
    except ImportError as e:
        print(f"❌ Failed to import quantum components: {e}")
        sys.exit(1)

def initialize_environment():
    """Set up the virtual environment"""
    print("\nInitializing quantum virtual environment...")
    try:
        os.makedirs('.streamlit', exist_ok=True)
        print("✅ Environment initialized")
    except Exception as e:
        print(f"❌ Failed to initialize environment: {e}")
        sys.exit(1)

def setup_virtual_environment():
    """Main setup function"""
    print("🌌 Setting up Quantum Computing Virtual Environment\n")
    
    check_python_version()
    install_requirements()
    verify_quantum_components()
    initialize_environment()
    
    print("\n✨ Setup complete! You can now run:")
    print("   streamlit run main.py")

if __name__ == "__main__":
    setup_virtual_environment()
