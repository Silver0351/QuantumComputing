def create_native_executable():
    """Creates a native executable package with auto-installer"""
    try:
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED, False) as zf:
            # Create directories
            directories = [
                'components/',
                '.streamlit/',
                'components/quantum_simulator/',
                'components/visualizers/',
                'components/core/'
            ]
            for directory in directories:
                zf.writestr(directory, '')

            # Add core application files
            files_to_include = {
                'main.py': 'main.py',
                'setup.py': 'setup.py',
                'components/quantum_compression.py': 'components/quantum_compression.py',
                'components/bloch_visualizer.py': 'components/bloch_visualizer.py',
                'components/holographic_calc.py': 'components/holographic_calc.py',
                'components/state_indexer.py': 'components/state_indexer.py',
                'components/virtual_environment.py': 'components/virtual_environment.py',
                'components/library_architecture.py': 'components/library_architecture.py',
                '.streamlit/config.toml': '.streamlit/config.toml',
                # Add quantum simulator components
                'components/quantum_simulator/coherence_monitor.py': 'coherence_monitor.py',
                'components/quantum_simulator/matrix_initializer.py': 'matrix_initializer.py',
                'components/quantum_simulator/temporal_math_index.py': 'temporal_math_index.py',
                'components/quantum_simulator/state_manager.py': 'state_manager.py',
                'components/quantum_simulator/temporal_engine.py': 'temporal_engine.py',
                'components/quantum_simulator/compression_core.py': 'compression_core.py'
            }

            # Add each file
            for src_path, dest_path in files_to_include.items():
                try:
                    if dest_path.startswith('components/quantum_simulator/'):
                        # For quantum simulator components, read from attached_assets
                        src_file = os.path.join('attached_assets', os.path.basename(dest_path))
                    else:
                        src_file = src_path
                        
                    with open(src_file, 'r', encoding='utf-8') as f:
                        zf.writestr(src_path, f.read())
                except Exception as e:
                    logger.error(f"Error adding {src_path}: {str(e)}")
                    continue

            # Add auto_installer.py with quantum environment setup
            auto_installer = """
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
    
    try:
        # Import and verify core components
        from components.quantum_simulator.state_manager import StateManager
        from components.quantum_simulator.temporal_engine import TemporalEngine
        from components.quantum_simulator.compression_core import CompressionCore
        from components.quantum_simulator.coherence_monitor import CoherenceMonitor
        from components.quantum_simulator.matrix_initializer import MatrixInitializer
        from components.quantum_simulator.temporal_math_index import TemporalMathIndex
        
        # Initialize quantum environment
        state_manager = StateManager()
        temporal_engine = TemporalEngine()
        compression_core = CompressionCore()
        coherence_monitor = CoherenceMonitor()
        matrix_initializer = MatrixInitializer()
        temporal_math_index = TemporalMathIndex()
        
        print("✅ Quantum environment initialized successfully")
        
    except Exception as e:
        print(f"❌ Error initializing quantum environment: {str(e)}")
        sys.exit(1)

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
        print("\\nShutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {str(e)}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
"""
            zf.writestr('auto_installer.py', auto_installer)

            # Add batch launcher
            launcher = """
@echo off
echo Starting Quantum Computing Platform...
python auto_installer.py
"""
            zf.writestr('Launch Quantum Platform.bat', launcher)

            # Add requirements.txt
            requirements = """
streamlit>=1.10.0
numpy>=1.21.0
pandas>=1.3.0
plotly>=5.3.0
soundfile>=0.10.3
requests>=2.26.0
qutip>=4.7.0
qiskit>=0.39.2
torch>=2.0.0
sympy>=1.11.1
networkx>=3.1
"""
            zf.writestr('requirements.txt', requirements.strip())

        return zip_buffer.getvalue()
    except Exception as e:
        logger.error(f"Error creating native executable: {e}")
        return None