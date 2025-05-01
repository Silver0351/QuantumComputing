"""
Monitor training and return result when complete.
This is a simpler version that just returns the current status.
"""

import os
import subprocess
import json
from datetime import datetime

def check_most_recent_log_entries(num_lines=50):
    """Get the most recent log entries"""
    if not os.path.exists("background_integration.log"):
        return "No log file found"
    
    try:
        result = subprocess.run(
            ["tail", "-n", str(num_lines), "background_integration.log"], 
            capture_output=True, 
            text=True
        )
        return result.stdout
    except Exception as e:
        return f"Error reading logs: {e}"

def check_training_status():
    """Check if training is completed or still running"""
    log_entries = check_most_recent_log_entries(100)
    
    # Check for completion indicators
    if "Training completed" in log_entries or "All training completed successfully" in log_entries:
        return {
            "status": "completed",
            "message": "The 19-element framework training has completed successfully."
        }
    
    # Check for active training indicators
    if "Running" in log_entries and "iteration" in log_entries:
        # Extract current iterations
        import re
        iterations = re.findall(r"Running ([a-z_]+) iteration (\d+)", log_entries)
        current_tasks = [f"{task} (iteration {iter_num})" for task, iter_num in iterations]
        
        return {
            "status": "in_progress",
            "message": "The 19-element framework training is still running.",
            "current_tasks": current_tasks if current_tasks else ["Unknown tasks"]
        }
    
    # If no clear indicators, check timestamps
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
                    "message": "No recent training activity detected. Training may have completed.",
                    "last_activity": most_recent.isoformat()
                }
            else:
                return {
                    "status": "active",
                    "message": "Training appears to be active based on recent log timestamps.",
                    "last_activity": most_recent.isoformat()
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error analyzing timestamps: {e}"
            }
    
    return {
        "status": "unknown",
        "message": "Training status could not be determined."
    }

if __name__ == "__main__":
    status = check_training_status()
    print(json.dumps(status, indent=2))