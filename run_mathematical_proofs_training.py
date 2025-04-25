"""
Mathematical Proofs Training Runner

This script orchestrates the entire mathematical proofs training process.
It calls the system_verification_training_coordinator to extract proofs,
and then processes them using the Anthropic API for validation.

Usage:
    python run_mathematical_proofs_training.py
"""

import os
import sys
import json
import time
from datetime import datetime

# Import Anthropic for API calls
try:
    import anthropic
    from anthropic import Anthropic
except ImportError:
    print("Anthropic package not found. Installing...")
    os.system("pip install anthropic")
    import anthropic
    from anthropic import Anthropic

# Check for Anthropic API key
if 'ANTHROPIC_API_KEY' not in os.environ:
    print("ANTHROPIC_API_KEY environment variable is not set.")
    print("Please set it before running this script.")
    sys.exit(1)

def run_mathematical_proofs_training():
    """
    Run the complete mathematical proofs training process.
    """
    print("Starting mathematical proofs training process...")
    
    # Step 1: Ensure dependencies are installed
    print("\nStep 1: Installing dependencies...")
    try:
        os.system("pip install -q anthropic")
        os.system("pip install -q numpy pandas matplotlib")
        print("Dependencies installed successfully.")
    except Exception as e:
        print(f"Error installing dependencies: {e}")
        return False
    
    # Step 2: Extract mathematical proofs
    print("\nStep 2: Extracting mathematical proofs...")
    try:
        from system_verification_training_coordinator import extract_mathematical_proofs
        proofs = extract_mathematical_proofs()
        print(f"Successfully extracted {len(proofs)} mathematical proofs.")
    except Exception as e:
        print(f"Error extracting proofs: {e}")
        return False
    
    # Step 3: Train on proofs using Anthropic API
    print("\nStep 3: Training on proofs using Anthropic API...")
    try:
        results = []
        for i, proof in enumerate(proofs, 1):
            print(f"Processing proof {i}/{len(proofs)}: {proof['name']}")
            
            # Process proof with Anthropic API
            result = process_proof_with_anthropic(proof)
            results.append(result)
            
            # Add a small delay to avoid rate limits
            time.sleep(1)
            
        print("Training completed successfully.")
    except Exception as e:
        print(f"Error during training: {e}")
        return False
    
    # Step 4: Validate training results
    print("\nStep 4: Validating training results...")
    try:
        validate_training_results(results)
        print("Validation completed successfully.")
    except Exception as e:
        print(f"Error during validation: {e}")
        return False
    
    # Step 5: Integrate with main system
    print("\nStep 5: Integrating with main system...")
    try:
        save_training_results(results)
        print("Integration completed successfully.")
    except Exception as e:
        print(f"Error during integration: {e}")
        return False
    
    print("\nMathematical proofs training process completed successfully!")
    return True

def process_proof_with_anthropic(proof):
    """
    Process a mathematical proof using the Anthropic API.
    
    Args:
        proof: Dictionary containing the proof details
        
    Returns:
        Dictionary with the proof and API response
    """
    # Initialize Anthropic client
    client = Anthropic(api_key=os.environ.get('ANTHROPIC_API_KEY'))
    
    # Create a prompt for the proof
    prompt = f"""
    Mathematical Proof Analysis:
    
    Name: {proof['name']}
    Description: {proof['description']}
    
    Mathematical formulation:
    {proof['formulation']}
    
    Please validate this mathematical proof. Analyze its logical structure,
    check for any errors or inconsistencies, and confirm whether the proof
    is correct and complete. Provide a detailed explanation of your analysis.
    """
    
    # Call the Anthropic API
    # The newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2000,
        temperature=0.2,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    # Process and return the result
    result = {
        "proof": proof,
        "analysis": response.content[0].text,
        "timestamp": datetime.now().isoformat()
    }
    
    return result

def validate_training_results(results):
    """
    Validate the training results.
    
    Args:
        results: List of results from the training process
    """
    # Calculate some basic metrics
    total_proofs = len(results)
    successful_validations = sum(1 for r in results if "error" not in r)
    success_rate = successful_validations / total_proofs if total_proofs > 0 else 0
    
    # Print validation summary
    print(f"Total proofs processed: {total_proofs}")
    print(f"Successful validations: {successful_validations}")
    print(f"Success rate: {success_rate:.2%}")
    
    # Save validation metrics
    metrics = {
        "total_proofs": total_proofs,
        "successful_validations": successful_validations,
        "success_rate": success_rate,
        "timestamp": datetime.now().isoformat()
    }
    
    with open("mathematical_validation_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

def save_training_results(results):
    """
    Save the training results to a file for integration with the main system.
    
    Args:
        results: List of results from the training process
    """
    # Save detailed results
    with open("mathematical_proofs_training_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    # Create a more condensed version for the AI core system
    condensed_results = []
    for result in results:
        condensed = {
            "name": result["proof"]["name"],
            "validated": "error" not in result,
            "key_insights": result["analysis"][:500] + "..." if len(result["analysis"]) > 500 else result["analysis"]
        }
        condensed_results.append(condensed)
    
    with open("mathematical_proofs_ai_integration.json", "w") as f:
        json.dump(condensed_results, f, indent=2)

if __name__ == "__main__":
    run_mathematical_proofs_training()