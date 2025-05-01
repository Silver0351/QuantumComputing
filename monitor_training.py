"""
Monitor training progress and notify when complete.
"""

import os
import time
import json
from datetime import datetime

def check_training_completion():
    """Check if all training modules have finished."""
    
    # Directly check the logs for specific completion messages
    try:
        # Use tail command to get the last 50 lines of the log file
        import subprocess
        if os.path.exists("background_integration.log"):
            result = subprocess.run(
                ["tail", "-n", "50", "background_integration.log"], 
                capture_output=True, 
                text=True
            )
            last_lines = result.stdout.split('\n')
            
            # Direct check for completion message
            for line in last_lines:
                if "Training completed" in line or "All training completed successfully" in line:
                    return True
                
            # Check if there are still running iterations
            for line in last_lines:
                if "Running" in line and "iteration" in line:
                    # Training is still running
                    return False
            
            # If we didn't find any running iterations, check for completed iterations
            # to see if we're recently active
            latest_time = None
            for line in last_lines:
                if "background_training - INFO" in line:
                    # Extract the timestamp
                    try:
                        timestamp_str = line.split(" - ")[0].strip()
                        timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S,%f')
                        if latest_time is None or timestamp > latest_time:
                            latest_time = timestamp
                    except Exception:
                        pass
            
            # If we found a recent timestamp (within last 5 minutes), assume still running
            if latest_time:
                time_diff = (datetime.now() - latest_time).total_seconds()
                if time_diff < 300:  # Less than 5 minutes
                    return False  # Still running
                else:
                    return True  # No recent activity, assume completed
    except Exception as e:
        print(f"Error checking logs: {e}")
    
    return False  # Default to still running

def save_status(status):
    """Save the status to a file."""
    try:
        with open("training_status.json", "w") as f:
            json.dump(status, f, indent=2)
    except Exception as e:
        print(f"Error saving status: {e}")

def main():
    print("Starting training status check...")
    is_complete = check_training_completion()
    
    if is_complete:
        status = {
            "status": "completed",
            "message": "The 19-element framework training has completed successfully.",
            "timestamp": datetime.now().isoformat()
        }
        save_status(status)
        print("Training has completed successfully!")
    else:
        status = {
            "status": "in_progress",
            "message": "The 19-element framework training is still running.",
            "timestamp": datetime.now().isoformat()
        }
        save_status(status)
        print("Training is still in progress.")

if __name__ == "__main__":
    main()