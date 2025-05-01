"""
Script to check the status of the background training process
"""

import os
import time
import re
from datetime import datetime

def check_training_completion():
    """Check if all training modules have finished."""
    
    # Log files to check
    log_files = [
        "background_integration.log",
        "19element_wave_fusion_training.log",
        "training_19element_framework.log"
    ]
    
    # Completion indicators to look for in logs
    completion_indicators = [
        "Training complete",
        "All training completed successfully",
        "Finished full training cycle"
    ]
    
    # Check if log files exist
    for log_file in log_files:
        if not os.path.exists(log_file):
            print(f"Log file {log_file} does not exist yet.")
            return False
    
    # Check the content of each log file
    all_completed = True
    
    for log_file in log_files:
        try:
            with open(log_file, 'r') as f:
                content = f.read()
                
                # Check for completion indicators
                found_completion = False
                for indicator in completion_indicators:
                    if indicator in content:
                        found_completion = True
                        print(f"Training completion indicator found in {log_file}: {indicator}")
                        break
                
                if not found_completion:
                    # Check for ongoing training indicators
                    last_lines = content.split('\n')[-5:]
                    print(f"Last log entries in {log_file}:")
                    for line in last_lines:
                        if line.strip():
                            print(f"  {line}")
                    
                    # If recent log entries are from the last minute, consider it still running
                    time_pattern = re.compile(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})')
                    for line in last_lines:
                        match = time_pattern.search(line)
                        if match:
                            try:
                                timestamp_str = match.group(1)
                                timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                                now = datetime.now()
                                time_diff = (now - timestamp).total_seconds()
                                if time_diff < 120:  # Less than 2 minutes
                                    print(f"Recent activity detected in {log_file}, training likely still running.")
                                    all_completed = False
                                    break
                            except Exception as e:
                                print(f"Error parsing timestamp: {e}")
                    
                    all_completed = False
        except Exception as e:
            print(f"Error reading log file {log_file}: {e}")
            all_completed = False
    
    # Additional check for ongoing training in background_integration.log
    try:
        with open("background_integration.log", 'r') as f:
            content = f.read()
            last_lines = content.split('\n')[-10:]
            
            for line in last_lines:
                if "Running" in line and "iteration" in line:
                    print("Training iterations are still running based on recent log entries.")
                    all_completed = False
                    break
    except Exception as e:
        print(f"Error checking background_integration.log: {e}")
    
    return all_completed

if __name__ == "__main__":
    is_complete = check_training_completion()
    
    if is_complete:
        print("\nALL TRAINING HAS COMPLETED SUCCESSFULLY.")
    else:
        print("\nTraining is still in progress.")