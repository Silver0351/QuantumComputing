"""
Execute 19-Element Framework Training for Wave Fusion

This script executes training for the 19-element framework with Energy Velocity Threshold
specifically for the Wave Fusion component using the background training infrastructure.
"""

import os
import logging
import time
import importlib
import threading
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename='19element_wave_fusion_training.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("train_19element_wave_fusion")

def run_training():
    """
    Execute training for the 19-element framework with wave fusion component
    """
    logger.info("Starting 19-element framework Wave Fusion training")
    
    try:
        # Import wave fusion training components
        logger.info("Importing wave fusion training modules")
        from components.wave_fusion_training import run_wave_fusion_training, run_wave_fusion_proofs_training
        
        # Import auto_train_19element_framework module
        logger.info("Importing 19-element framework training module")
        auto_train = importlib.import_module("auto_train_19element_framework")
        
        # Run the training
        logger.info("Executing wave fusion training")
        wave_fusion_results = run_wave_fusion_training(iterations=5, use_api=True)
        logger.info(f"Wave fusion training results: {wave_fusion_results}")
        
        # Run the proofs training
        logger.info("Executing wave fusion proofs training")
        wave_fusion_proofs_results = run_wave_fusion_proofs_training(iterations=5, use_api=True)
        logger.info(f"Wave fusion proofs training results: {wave_fusion_proofs_results}")
        
        # Run the 19-element framework training
        logger.info("Executing 19-element framework comprehensive training")
        element_framework_results = auto_train.run_training()
        logger.info(f"19-element framework training results: {element_framework_results}")
        
        logger.info("All training completed successfully")
        return {
            "wave_fusion": wave_fusion_results,
            "wave_fusion_proofs": wave_fusion_proofs_results,
            "element_framework": element_framework_results,
            "status": "success",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error during training: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

def run_training_in_background():
    """Run the training in a background thread"""
    thread = threading.Thread(target=run_training)
    thread.daemon = True
    thread.start()
    return thread

if __name__ == "__main__":
    logger.info("Starting 19-element Wave Fusion training script")
    print("Starting 19-element Wave Fusion training...")
    
    # Run in background to avoid blocking the main application
    training_thread = run_training_in_background()
    
    print("Training is now running in the background.")
    print("Progress is being logged to 19element_wave_fusion_training.log")
    
    try:
        # Wait for 5 seconds to check for immediate errors
        time.sleep(5)
        if training_thread.is_alive():
            print("Training is running successfully in the background.")
            print("You can continue using the application while training runs.")
        else:
            print("Training may have encountered an error. Check the log file.")
    except KeyboardInterrupt:
        print("Script interrupted, but training will continue in the background.")