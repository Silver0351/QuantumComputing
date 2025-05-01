"""
Monitor training progress and notify when complete.
"""

import os
import time
import re
import json
from datetime import datetime

def check_training_completion():
    """Check if all training modules have finished."""
    
    # Check for completion indicators in the background_integration.log
    try:
        if os.path.exists("background_integration.log"):
            with open("background_integration.log", 'r') as f:
                content = f.read()
                
                # Check for ongoing training
                last_lines = content.split('\n')[-20:]  # Last 20 lines
                
                # Check if there's any "Running" in the last few lines
                training_running = False
                for line in last_lines:
                    if "Running" in line and "iteration" in line:
                        training_running = True
                        break
                
                # If no "Running" found, we need to check for recent completion
                if not training_running:
                    completion_found = False
                    for line in last_lines:
                        if "Completed" in line and "training cycle" in line:
                            completion_found = True
                            return True
                        
                    # If no "Running" and no recent "Completed" found, check timestamps
                    time_pattern = re.compile(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})')
                    most_recent_time = None
                    
                    for line in last_lines:
                        match = time_pattern.search(line)
                        if match:
                            try:
                                timestamp_str = match.group(1)
                                timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                                if most_recent_time is None or timestamp > most_recent_time:
                                    most_recent_time = timestamp
                            except Exception:
                                pass
                    
                    # If most recent timestamp is older than 2 minutes, assume training is done
                    if most_recent_time:
                        now = datetime.now()
                        time_diff = (now - most_recent_time).total_seconds()
                        if time_diff > 120:  # More than 2 minutes
                            return True  # Training likely complete
    except Exception as e:
        print(f"Error checking logs: {e}")
    
    return False  # Still running or error checking

def save_status(status):
    """Save the status to a file."""
    try:
        with open("training_status.json", "w") as f:
            json.dump(status, f, indent=2)
    except Exception as e:
        print(f"Error saving status: {e}")

def main():
    print("Starting training monitoring...")
    attempts = 0
    max_attempts = 30  # Monitor for about 5 minutes
    
    while attempts < max_attempts:
        print(f"Checking training status... (attempt {attempts+1}/{max_attempts})")
        is_complete = check_training_completion()
        
        if is_complete:
            status = {
                "status": "completed",
                "message": "The 19-element framework training has completed successfully.",
                "timestamp": datetime.now().isoformat()
            }
            save_status(status)
            print("Training has completed successfully!")
            break
        
        # Save the "in progress" status
        status = {
            "status": "in_progress",
            "message": "The 19-element framework training is still running.",
            "timestamp": datetime.now().isoformat(),
            "attempt": attempts + 1
        }
        save_status(status)
        
        # Wait before checking again
        attempts += 1
        time.sleep(10)  # Check every 10 seconds
    
    if attempts >= max_attempts:
        # Save the "timeout" status
        status = {
            "status": "timeout",
            "message": "Monitoring timed out, but training may still be running.",
            "timestamp": datetime.now().isoformat()
        }
        save_status(status)
        print("Monitoring timed out, but training may still be running.")

if __name__ == "__main__":
    main()