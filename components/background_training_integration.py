"""
Background Training Integration Module

This module provides integration points to initialize and manage background training
within the main application. It ensures the background training runs without
interfering with the main application's performance.
"""

import os
import logging
import importlib
import sys
import threading
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("background_integration.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("background_training_integration")

# Global variable to track if background training is running
background_training_active = False
background_thread = None

def initialize_background_training(enable=False):
    """
    Initialize the background training system.
    
    Args:
        enable (bool): Whether to enable background training
        
    Returns:
        bool: Whether background training was successfully initialized
    """
    global background_training_active, background_thread
    
    # Force disable all background training to focus on 19-element framework
    logger.info("Background training has been forcibly disabled to focus on 19-element framework")
    return False
    
    # This code below will never run due to the return statement above
    if not enable:
        logger.info("Background training initialization skipped (disabled)")
        return False
    
    try:
        logger.info("Initializing background training...")
        
        # Check if the required API keys are available
        anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
        xai_key = os.environ.get("XAI_API_KEY")
        
        if not anthropic_key and not xai_key:
            logger.warning("No API keys found for background training. Skipping initialization.")
            return False
        
        # Import the background_training module
        try:
            # Add the root directory to the path if needed
            if os.getcwd() not in sys.path:
                sys.path.append(os.getcwd())
                
            # Try to import the background_training module
            background_training = importlib.import_module("background_training")
            
            # Start the background training thread
            background_thread = background_training.start_background_training()
            background_training_active = True
            
            logger.info("Background training initialized successfully")
            return True
            
        except ImportError as e:
            logger.error(f"Could not import background_training module: {str(e)}")
            return False
            
    except Exception as e:
        logger.error(f"Error initializing background training: {str(e)}")
        return False

def check_background_training_status():
    """
    Check the status of background training.
    
    Returns:
        dict: Status information for background training
    """
    global background_training_active, background_thread
    
    status = {
        "active": background_training_active,
        "thread_alive": background_thread is not None and background_thread.is_alive() if background_thread else False,
        "anthropic_key_available": os.environ.get("ANTHROPIC_API_KEY") is not None,
        "xai_key_available": os.environ.get("XAI_API_KEY") is not None
    }
    
    return status

def start_or_restart_background_training():
    """
    Start or restart the background training if it's not running.
    
    Returns:
        bool: Whether background training was successfully started
    """
    global background_training_active, background_thread
    
    # If already active and thread is alive, don't restart
    if background_training_active and background_thread and background_thread.is_alive():
        logger.info("Background training already active, not restarting")
        return True
    
    # Otherwise, initialize it
    return initialize_background_training(enable=True)

def stop_background_training():
    """
    Stop the background training.
    
    Note: This doesn't actually stop the thread (since Python threads can't be forcibly 
    terminated), but it marks the training as inactive which can be checked elsewhere.
    
    Returns:
        bool: Whether background training was successfully marked as inactive
    """
    global background_training_active
    
    background_training_active = False
    logger.info("Background training marked as inactive")
    
    return True