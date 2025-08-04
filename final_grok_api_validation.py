"""
Final xAI Grok API Validation Call
"""

import os
import json
from datetime import datetime
from openai import OpenAI

def make_grok_api_call():
    """Make the final validation API call to xAI Grok"""
    
    # Check for API key
    api_key = os.environ.get("XAI_API_KEY")
    if not api_key:
        print("ERROR: XAI_API_KEY not found in environment")
        return None
    
    # Load the validation prompt
    try:
        with open("final_validation_prompt.txt", "r") as f:
            prompt = f.read()
    except FileNotFoundError:
        print("ERROR: final_validation_prompt.txt not found")
        return None
    
    print("Making final validation API call to xAI Grok...")
    print(f"Prompt length: {len(prompt)} characters")
    
    # Create OpenAI client with xAI endpoint
    client = OpenAI(
        base_url="https://api.x.ai/v1",
        api_key=api_key
    )
    
    try:
        # Make the API call
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert in quantum computing, mathematical physics, and computational theory. Evaluate the following empirically validated framework revision."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=4000
        )
        
        # Extract response
        grok_response = response.choices[0].message.content
        
        # Save results
        result = {
            'timestamp': datetime.now().isoformat(),
            'model': 'grok-2-1212',
            'prompt_length': len(prompt),
            'response': grok_response
        }
        
        filename = f"final_grok_validation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(result, f, indent=2)
        
        print(f"\nAPI call successful!")
        print(f"Response saved to: {filename}")
        print("\n" + "="*80)
        print("GROK FINAL VALIDATION RESPONSE:")
        print("="*80)
        print(grok_response)
        print("="*80)
        
        return result
        
    except Exception as e:
        print(f"ERROR making API call: {e}")
        return None

if __name__ == "__main__":
    make_grok_api_call()