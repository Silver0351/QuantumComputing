"""
Script to update the AI Training tab file with proper None checks.

This temporary script will fix the ai_training_tab.py file to add proper checks
for None values in tab references.
"""

import os
import re

def add_none_checks_to_file():
    """Add None checks to all the tab with blocks in the AI Training tab file."""
    file_path = "components/ai_training_tab.py"
    
    with open(file_path, "r") as f:
        content = f.read()
    
    # Replace all tab references with proper None checks
    pattern = r"(\s+)with train_tab(\d+):"
    replacement = r"\1if train_tab\2 is not None:\n\1    with train_tab\2:"
    
    new_content = re.sub(pattern, replacement, content)
    
    # Also fix the last part for the E=mc³ tab
    tab11_pattern = r"render_volumetric_fractal_flux_tab\(training_runner, train_tab11\)"
    tab11_replacement = r"if train_tab11 is not None:\n        render_volumetric_fractal_flux_tab(training_runner, train_tab11)"
    
    new_content = new_content.replace(tab11_pattern, tab11_replacement)
    
    # Save the updated file
    with open(file_path, "w") as f:
        f.write(new_content)
    
    print(f"Successfully updated {file_path} with None checks for tab references")

if __name__ == "__main__":
    add_none_checks_to_file()