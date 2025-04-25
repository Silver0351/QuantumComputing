"""
Test Proof Extraction

This script tests the proof extraction mechanism to make sure 
we can properly extract mathematical proofs from the system_verification module.
"""

import sys
import os
from pprint import pprint

# Ensure we can import from the current directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the extraction function
from system_verification_training_coordinator import extract_mathematical_proofs, describe_proofs

def main():
    print("Testing mathematical proof extraction...")
    
    # Extract proofs
    proofs = extract_mathematical_proofs()
    
    # Print the number of proofs found
    print(f"\nFound {len(proofs)} mathematical proofs.")
    
    if not proofs:
        print("Error: No proofs were extracted. Check that system_verification.py exists and contains proof functions.")
        return
    
    # Print a description of the proofs
    print("\nProof summary:")
    print(describe_proofs(proofs))
    
    # Print details of the first proof
    print("\nFirst proof details:")
    pprint(proofs[0])
    
    print("\nExtraction test complete.")

if __name__ == "__main__":
    main()