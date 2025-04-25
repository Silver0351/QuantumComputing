"""
Test script for extracting mathematical proofs from the system verification component.

This script tests the proof extraction functionality to ensure we can properly
extract all mathematical proofs from the system verification component.
"""

import re
import os
import sys

def extract_proof_titles():
    """
    Extract proof titles from the system_verification.py file.
    
    Returns:
        List of proof titles and their line numbers
    """
    proof_data = []
    try:
        with open("components/system_verification.py", "r") as f:
            content = f.read()
            
        # Use regex to find all proof expanders
        proof_pattern = r'with st\.expander\("(Proof \d+: [^"]+)"\):'
        matches = re.finditer(proof_pattern, content)
        
        for match in matches:
            proof_title = match.group(1)
            line_number = content[:match.start()].count('\n') + 1
            proof_data.append({"title": proof_title, "line_number": line_number})
            
        return proof_data
    except Exception as e:
        print(f"Error extracting proof titles: {e}")
        return []

def extract_proof_content(proof_line_number):
    """
    Extract the content of a proof based on its starting line number.
    
    Args:
        proof_line_number: The line number where the proof starts
        
    Returns:
        The full text of the proof
    """
    try:
        with open("components/system_verification.py", "r") as f:
            lines = f.readlines()
            
        # Start from the proof line
        proof_lines = []
        i = proof_line_number
        indent_level = None
        in_proof = False
        
        # Skip the first line (with st.expander)
        i += 1
        
        # Look for "st.markdown("""" line
        while i < len(lines) and "st.markdown(\"\"\"" not in lines[i]:
            i += 1
            
        if i < len(lines):
            # Found the start of the proof content
            in_proof = True
            i += 1  # Move to first content line
            
            # Collect lines until the closing """
            while i < len(lines) and "\"\"\")" not in lines[i]:
                proof_lines.append(lines[i])
                i += 1
        
        return "".join(proof_lines)
    except Exception as e:
        print(f"Error extracting proof content: {e}")
        return ""

def main():
    """Test the proof extraction functionality"""
    print("Testing proof extraction from system_verification.py...")
    
    # Extract proof titles
    proofs = extract_proof_titles()
    
    if not proofs:
        print("ERROR: No proofs found in system_verification.py")
        return
    
    print(f"Found {len(proofs)} mathematical proofs:")
    
    # Display proof titles
    for i, proof_data in enumerate(proofs):
        print(f"{i+1}. {proof_data['title']} (line {proof_data['line_number']})")
    
    print("\nExtracting content for first 2 proofs as a sample:")
    
    # Extract and display the first 2 proofs' content
    for i, proof_data in enumerate(proofs[:2]):
        proof_title = proof_data["title"]
        line_number = proof_data["line_number"]
        
        print(f"\n--- {proof_title} ---")
        
        content = extract_proof_content(line_number)
        if content:
            # Print first 200 characters of the proof
            print(f"{content[:200]}...")
        else:
            print("ERROR: Could not extract content for this proof")

if __name__ == "__main__":
    main()