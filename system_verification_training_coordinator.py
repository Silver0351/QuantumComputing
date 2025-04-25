"""
System Verification Training Coordinator

This module extracts mathematical proofs from the system_verification module
and prepares them for training using AI APIs like Anthropic Claude and xAI's Grok.

The coordinator identifies mathematical proofs, extracts their descriptions
and formulations, and formats them for AI training.
"""

import os
import sys
import inspect
from datetime import datetime
import json

# Add the components directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "components"))

def extract_mathematical_proofs():
    """
    Extract mathematical proofs from the system_verification module.
    
    Returns:
        List of dictionaries, each containing proof details:
        - name: Name of the proof function
        - description: Description from docstring
        - formulation: Mathematical formulation from function body
        - timestamp: Extraction timestamp
    """
    try:
        # Import the system_verification module dynamically
        import components.system_verification as system_verification
        
        # Find all functions in the module
        functions = inspect.getmembers(system_verification, inspect.isfunction)
        
        # Extract proofs
        proofs = []
        for name, func in functions:
            # Get the function's docstring
            docstring = inspect.getdoc(func)
            if not docstring:
                continue
                
            # Get the function's source code
            try:
                source_code = inspect.getsource(func)
            except Exception:
                source_code = "Source code not available."
            
            # Extract the mathematical formulation from the source code
            # This is a simple extraction, could be improved with more sophisticated parsing
            lines = source_code.split('\n')
            formulation_lines = []
            in_formulation = False
            
            for line in lines:
                if "def " in line:
                    # Skip the function definition
                    continue
                elif '"""' in line or "'''" in line:
                    # Skip docstring boundaries
                    continue
                elif line.strip().startswith("#"):
                    # This is a comment, likely explaining a formula
                    formulation_lines.append(line)
                elif "return" in line and len(line) < 100:
                    # Skip simple return statements
                    continue
                elif len(line.strip()) > 0:
                    # Add any non-empty lines
                    formulation_lines.append(line)
            
            # Create a proof dictionary
            proof = {
                "name": name,
                "description": docstring,
                "formulation": "\n".join(formulation_lines),
                "timestamp": datetime.now().isoformat()
            }
            
            proofs.append(proof)
        
        # Save proofs to file for persistence
        with open("mathematical_proofs.json", "w") as f:
            json.dump(proofs, f, indent=2)
            
        print(f"Successfully extracted {len(proofs)} proofs.")
        return proofs
        
    except Exception as e:
        print(f"Error extracting proofs: {e}")
        return []

def describe_proofs(proofs):
    """
    Provide a summary description of the extracted proofs.
    
    Args:
        proofs: List of proof dictionaries
    
    Returns:
        String describing the proofs
    """
    if not proofs:
        return "No proofs were extracted."
    
    description = f"Extracted {len(proofs)} mathematical proofs:\n\n"
    
    for i, proof in enumerate(proofs, 1):
        # Extract first paragraph of proof description
        desc = proof["description"].split("\n\n")[0] if proof["description"] else "No description available."
        description += f"{i}. {proof['name']}: {desc}\n"
    
    return description

if __name__ == "__main__":
    proofs = extract_mathematical_proofs()
    print(describe_proofs(proofs))