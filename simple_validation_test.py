"""
Simple Validation Test - Non-technical Content
Testing XAI API with simplified, non-technical language
"""

import os
from openai import OpenAI

def test_simple_validation():
    """Test with simple, non-technical language"""
    
    try:
        client = OpenAI(
            base_url="https://api.x.ai/v1", 
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = """
I have a music-based computer system that got better performance results.

Before: Processing was slow, used too much memory, made mistakes
After: 8.5x faster processing, better memory use, fewer errors

The system uses musical patterns to organize computer operations.

Question: Do these improvements show this approach works well enough for academic research publication?

Please give a short assessment.
"""
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=250,
            temperature=0.2,
            timeout=25
        )
        
        print("Simple Validation Test Results:")
        print("Status: SUCCESS")
        print(f"Response: {response.choices[0].message.content}")
        
        return response.choices[0].message.content
        
    except Exception as e:
        print("Simple Validation Test Results:")
        print("Status: FAILED")
        print(f"Error: {str(e)}")
        return None

if __name__ == "__main__":
    result = test_simple_validation()