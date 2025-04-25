"""
Script to update the AI Training tab file with proper indentation and None checks.

This script fixes indentation issues and properly adds None checks for all tab references.
"""

import re

def fix_indentation_in_file():
    """Fix indentation issues in the ai_training_tab.py file and add proper None checks."""
    file_path = "components/ai_training_tab.py"
    
    with open(file_path, "r") as f:
        lines = f.readlines()
    
    fixed_lines = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        
        # Handle potential tab with statement patterns that need fixing
        pattern = r"\s+if train_tab(\d+) is not None:\s*$"
        match = re.match(pattern, line)
        
        if match:
            fixed_lines.append(line)
            i += 1
            
            # Check the next two lines to see if they match the expected pattern
            if i < len(lines) and "with train_tab" in lines[i]:
                fixed_lines.append(lines[i])
                i += 1
                
                # Check for indentation issues in the next line
                if i < len(lines) and not lines[i].startswith(' ' * 12):
                    # Fix indentation
                    fixed_lines.append(" " * 16 + lines[i].lstrip())
                    i += 1
                    
                    # Keep indenting lines until we reach a line with less indentation
                    while i < len(lines) and lines[i].startswith((' ' * 12, '\n')):
                        if lines[i].strip():
                            fixed_lines.append(" " * 16 + lines[i].lstrip())
                        else:
                            fixed_lines.append(lines[i])
                        i += 1
                    
                    continue
            
        # Handle the E=mc³ Volumetric Fractal Flux tab separately
        if "# E=mc³ Volumetric Fractal Flux Training tab" in line:
            fixed_lines.append(line)
            i += 1
            if i < len(lines):
                fixed_lines.append("        if train_tab11 is not None:\n")
                fixed_lines.append("            " + lines[i])
                i += 1
                continue
            
        fixed_lines.append(line)
        i += 1
    
    # Save the fixed file
    with open(file_path, "w") as f:
        f.writelines(fixed_lines)
    
    print(f"Successfully fixed indentation issues in {file_path}")

if __name__ == "__main__":
    fix_indentation_in_file()