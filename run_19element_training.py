"""
Helper script to run 19-Element Framework training in the background
"""

import subprocess
import logging
import time
import sys
import os

# Configure logging
logging.basicConfig(
    filename='19element_training_launcher.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('19element_training_launcher')

def launch_training_in_background():
    """Launch the training process in the background."""
    try:
        logger.info("Launching 19-Element Framework training process in background")
        
        # Use nohup to run the process in the background, independent of shell
        cmd = [
            "nohup", "python", "auto_train_19element_framework.py", 
            ">", "training_output.log", "2>&1", "&"
        ]
        
        # Convert to a string for shell=True
        cmd_str = " ".join(cmd)
        
        logger.info(f"Running command: {cmd_str}")
        
        # Execute the command with shell=True to interpret redirections
        subprocess.Popen(cmd_str, shell=True)
        
        # Give the process time to start
        time.sleep(1)
        
        # Check if the background process is running
        ps_cmd = "ps aux | grep auto_train_19element_framework.py | grep -v grep"
        ps_result = subprocess.run(ps_cmd, shell=True, capture_output=True, text=True)
        
        if ps_result.stdout.strip():
            logger.info("Training process successfully started in background")
            print("Training process successfully started in background.")
            print("Output is being logged to training_output.log and training_19element_framework.log")
            return True
        else:
            logger.error("Failed to start training process in background")
            print("Failed to start training process in background. Check logs for details.")
            return False
            
    except Exception as e:
        logger.exception(f"Error launching training: {str(e)}")
        print(f"Error launching training: {str(e)}")
        return False

if __name__ == "__main__":
    success = launch_training_in_background()
    sys.exit(0 if success else 1)