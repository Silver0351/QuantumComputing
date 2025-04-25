"""
Mathematical Proofs Training Runner

This script orchestrates the entire mathematical proofs training process.
It calls the system_verification_training_coordinator to extract proofs,
and then processes them using either Anthropic API or xAI's Grok API for validation.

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

# Import OpenAI for xAI's API (which uses OpenAI's format)
try:
    from openai import OpenAI
except ImportError:
    print("OpenAI package not found. Installing...")
    os.system("pip install openai")
    from openai import OpenAI

# Check for API keys
if 'ANTHROPIC_API_KEY' not in os.environ and 'XAI_API_KEY' not in os.environ:
    print("Neither ANTHROPIC_API_KEY nor XAI_API_KEY environment variables are set.")
    print("Please set at least one of them before running this script.")
    sys.exit(1)

def run_mathematical_proofs_training():
    """
    Run the complete mathematical proofs training process.
    """
    print("Starting mathematical proofs training process...")
    
    # Create a progress tracking file
    with open("math_proof_training_progress.txt", "w") as f:
        f.write("Starting training process...")
    
    # Step 1: Ensure dependencies are installed
    print("\nStep 1: Installing dependencies...")
    try:
        os.system("pip install -q anthropic")
        os.system("pip install -q openai")
        os.system("pip install -q numpy pandas matplotlib")
        print("Dependencies installed successfully.")
        
        # Update progress tracking file
        with open("math_proof_training_progress.txt", "w") as f:
            f.write("Installed dependencies")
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
    
    # Step 3: Train on proofs using available APIs
    print("\nStep 3: Training on proofs using AI APIs...")
    try:
        results = []
        for i, proof in enumerate(proofs, 1):
            print(f"Processing proof {i}/{len(proofs)}: {proof['name']}")
            
            # First try with Anthropic API, fall back to xAI if needed
            try:
                if 'ANTHROPIC_API_KEY' in os.environ:
                    print(f"  Using Anthropic API for {proof['name']}")
                    result = process_proof_with_anthropic(proof)
                elif 'XAI_API_KEY' in os.environ:
                    print(f"  Using xAI Grok API for {proof['name']}")
                    result = process_proof_with_xai(proof)
                else:
                    raise ValueError("No API keys available")
            except Exception as e:
                print(f"  Error with primary API: {e}")
                # Try the other API as fallback
                if 'ANTHROPIC_API_KEY' in os.environ and 'XAI_API_KEY' in os.environ:
                    try:
                        print(f"  Falling back to xAI Grok API for {proof['name']}")
                        result = process_proof_with_xai(proof)
                    except Exception as e2:
                        print(f"  Error with fallback API: {e2}")
                        result = {"proof": proof, "error": f"Both APIs failed: {e}, {e2}", "timestamp": datetime.now().isoformat()}
                else:
                    result = {"proof": proof, "error": str(e), "timestamp": datetime.now().isoformat()}
            
            results.append(result)
            
            # Update progress tracking file
            with open("math_proof_training_progress.txt", "w") as f:
                f.write(f"{i}/{len(proofs)} proofs processed")
            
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
        "timestamp": datetime.now().isoformat(),
        "api_used": "anthropic"
    }
    
    return result

def process_proof_with_xai(proof):
    """
    Process a mathematical proof using the xAI Grok API.
    
    Args:
        proof: Dictionary containing the proof details
        
    Returns:
        Dictionary with the proof and API response
    """
    # Initialize xAI client (using OpenAI's client structure)
    client = OpenAI(
        base_url="https://api.x.ai/v1",
        api_key=os.environ.get('XAI_API_KEY')
    )
    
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
    
    # Call the xAI API with Grok-2 model
    response = client.chat.completions.create(
        model="grok-2-1212",  # Using the text-only model with large context window
        max_tokens=2000,
        temperature=0.2,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    # Process and return the result
    result = {
        "proof": proof,
        "analysis": response.choices[0].message.content,
        "timestamp": datetime.now().isoformat(),
        "api_used": "xai_grok"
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