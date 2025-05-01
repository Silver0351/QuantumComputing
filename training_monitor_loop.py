"""
Script to monitor training and print notification when complete.
Run this in the background with:
nohup python training_monitor_loop.py &
"""

import os
import time
import json
import subprocess
from datetime import datetime

def check_training_status():
    """Check if training is completed or still running"""
    # Check if log file exists
    if not os.path.exists("background_integration.log"):
        return {
            "status": "error",
            "message": "No log file found"
        }
    
    # Get recent log entries
    try:
        result = subprocess.run(
            ["tail", "-n", "100", "background_integration.log"], 
            capture_output=True, 
            text=True
        )
        log_entries = result.stdout
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error reading logs: {e}"
        }
    
    # Check for completion indicators
    if "Training completed" in log_entries or "All training completed successfully" in log_entries:
        return {
            "status": "completed",
            "message": "The 19-element framework training has completed successfully."
        }
    
    # Check for active training indicators
    if "Running" in log_entries and "iteration" in log_entries:
        return {
            "status": "in_progress",
            "message": "The 19-element framework training is still running."
        }
    
    # Check for active timestamps
    import re
    time_pattern = re.compile(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})')
    matches = time_pattern.findall(log_entries)
    
    if matches:
        # Get the most recent timestamp
        try:
            most_recent = max([datetime.strptime(ts, '%Y-%m-%d %H:%M:%S') for ts in matches])
            now = datetime.now()
            time_diff = (now - most_recent).total_seconds()
            
            if time_diff > 300:  # More than 5 minutes
                return {
                    "status": "likely_completed",
                    "message": "No recent training activity detected. Training may have completed."
                }
            else:
                return {
                    "status": "active",
                    "message": "Training appears to be active based on recent log timestamps."
                }
        except Exception:
            pass
    
    return {
        "status": "unknown",
        "message": "Training status could not be determined."
    }

def save_status(status):
    """Save status to a file"""
    status["timestamp"] = datetime.now().isoformat()
    try:
        with open("training_monitor_status.json", "w") as f:
            json.dump(status, f, indent=2)
    except Exception:
        pass

def main():
    print(f"{datetime.now().isoformat()} - Starting training monitor loop")
    
    # Create status file for monitoring
    try:
        with open("training_monitor.log", "a") as f:
            f.write(f"{datetime.now().isoformat()} - Starting training monitor loop\n")
    except Exception:
        pass
    
    last_status = None
    check_count = 0
    
    while True:
        status = check_training_status()
        status_changed = last_status != status["status"]
        
        # Save current status
        save_status(status)
        
        # Log status change or periodic update
        if status_changed or check_count % 10 == 0:
            try:
                with open("training_monitor.log", "a") as f:
                    f.write(f"{datetime.now().isoformat()} - Status: {status['status']} - {status['message']}\n")
            except Exception:
                pass
        
        # If training is complete or likely complete, exit the loop
        if status["status"] in ["completed", "likely_completed"]:
            try:
                # Create notification file
                with open("TRAINING_COMPLETED", "w") as f:
                    f.write(f"{datetime.now().isoformat()} - {status['message']}\n")
                
                # Log completion
                with open("training_monitor.log", "a") as f:
                    f.write(f"{datetime.now().isoformat()} - TRAINING COMPLETED. Monitor exiting.\n")
            except Exception:
                pass
            
            print(f"{datetime.now().isoformat()} - {status['message']}")
            print("Training monitor has detected completion and is exiting.")
            break
        
        # Update tracking variables
        last_status = status["status"]
        check_count += 1
        
        # Sleep before next check
        time.sleep(30)  # Check every 30 seconds

if __name__ == "__main__":
    main()