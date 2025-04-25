"""
Auto-Train Mathematical Proofs

This script automatically extracts mathematical proofs from the system verification
component and trains the AI on them. It uses the Anthropic API for training and validation.

Usage: python auto_train_mathematical_proofs.py
"""

import os
import json
import sys
import time
from datetime import datetime

# Import Anthropic for API calls
import anthropic
from anthropic import Anthropic

# Ensure we have the API key
API_KEY = os.environ.get("ANTHROPIC_API_KEY")
if not API_KEY:
    print("ERROR: ANTHROPIC_API_KEY environment variable not set")
    sys.exit(1)

# the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
MODEL_CONFIG = {
    "model": "claude-3-5-sonnet-20241022",
    "temperature": 0.2,
    "max_tokens": 2000
}

# Initialize Anthropic client
client = Anthropic(api_key=API_KEY)

def extract_proofs_from_verification():
    """
    Extract mathematical proofs from the system verification component
    
    Returns:
        List of proof dictionaries
    """
    # Import the proof extractor from the system verification training coordinator
    from system_verification_training_coordinator import ProofExtractor
    
    # Extract proofs
    extractor = ProofExtractor("components/system_verification.py")
    proofs = extractor.extract_all_proofs()
    
    print(f"Extracted {len(proofs)} mathematical proofs")
    return proofs

def train_on_proof(proof):
    """
    Train the AI on a single mathematical proof
    
    Args:
        proof: Proof dictionary
        
    Returns:
        Training result dictionary
    """
    print(f"Training on: {proof['title']}")
    
    # Create a detailed prompt
    prompt = f"""I'm going to provide you with a mathematical proof from our system verification component.
I want you to study this proof thoroughly and respond with:
1. A detailed understanding of the mathematical concepts involved
2. The logical flow of the proof
3. How this proof relates to our overall mathematical framework
4. Any important implications or applications of this proof

Here's the proof:

{proof['content']}

Please respond in a structured format with clear sections. Focus on the mathematical aspects and theoretical consistency."""

    # Create a system message
    system_message = """You are Claude, an AI assistant for a sophisticated quantum computational research platform. 
You are studying mathematical proofs that form the foundation of the platform's theoretical framework.
These proofs combine concepts from vortex mathematics, quantum principles, and harmonic frameworks.
Your task is to develop a deep understanding of each proof, its mathematical basis, and its implications."""

    try:
        # Call the Anthropic API
        response = client.messages.create(
            system=system_message,
            messages=[
                {"role": "user", "content": prompt}
            ],
            **MODEL_CONFIG
        )
        
        # Extract the response text
        response_text = response.content[0].text
        
        # Save the training result
        result = {
            "proof_id": proof["id"],
            "proof_title": proof["title"],
            "training_response": response_text,
            "timestamp": datetime.now().isoformat(),
            "model": MODEL_CONFIG["model"]
        }
        
        # Create the output directory if it doesn't exist
        os.makedirs("training_data/mathematical_proofs", exist_ok=True)
        
        # Save the result to a JSON file
        output_file = f"training_data/mathematical_proofs/training_result_{proof['id']:02d}.json"
        with open(output_file, "w") as f:
            json.dump(result, f, indent=2)
        
        print(f"Successfully trained on proof {proof['id']}: {proof['title']}")
        print(f"Result saved to: {output_file}")
        
        return result
    
    except Exception as e:
        print(f"Error training on proof {proof['id']}: {e}")
        return None

def train_on_all_proofs():
    """
    Train on all mathematical proofs
    
    Returns:
        Overall training result
    """
    # Extract proofs
    proofs = extract_proofs_from_verification()
    
    if not proofs:
        print("No proofs found")
        return None
    
    # Track successful training
    successful_count = 0
    training_results = []
    
    # Train on each proof
    for proof in proofs:
        result = train_on_proof(proof)
        if result:
            successful_count += 1
            training_results.append(result)
        
        # Wait a bit between API calls
        time.sleep(1)
    
    # Create a summary
    summary = {
        "total_proofs": len(proofs),
        "successful_trainings": successful_count,
        "success_rate": successful_count / len(proofs) if proofs else 0,
        "timestamp": datetime.now().isoformat(),
        "model": MODEL_CONFIG["model"]
    }
    
    # Save the summary
    summary_file = "training_data/mathematical_proofs/training_summary.json"
    with open(summary_file, "w") as f:
        json.dump(summary, f, indent=2)
    
    print(f"\nTraining complete: {successful_count}/{len(proofs)} proofs trained successfully")
    print(f"Success rate: {summary['success_rate'] * 100:.1f}%")
    return summary

if __name__ == "__main__":
    print("Starting auto-training for mathematical proofs")
    print("==============================================")
    print(f"Using model: {MODEL_CONFIG['model']}")
    
    # Train on all proofs
    result = train_on_all_proofs()
    
    if result:
        print("\nAuto-training complete!")
        print(f"Successfully trained on {result['successful_trainings']}/{result['total_proofs']} proofs")
        print("==============================================")
    else:
        print("\nAuto-training failed")
        print("==============================================")