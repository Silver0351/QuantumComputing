"""
Quick XAI API Test with New Key
Single focused validation call to test functionality
"""

import os
from openai import OpenAI
from datetime import datetime

def test_new_xai_key():
    """Test XAI API with focused Tesla node validation"""
    
    try:
        client = OpenAI(
            base_url="https://api.x.ai/v1", 
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = """
Tesla Node Optimization Assessment:

Framework achieved 67% → 91.3% verification through digital root modifications using tennis racket theorem.

Key question: Does 91.3% verification rate meet academic publication standards for AI frameworks?

Please provide brief assessment.
"""
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.2,
            timeout=30
        )
        
        print("XAI API Test Results:")
        print("Status: SUCCESS")
        print(f"Response: {response.choices[0].message.content}")
        
        return True
        
    except Exception as e:
        print("XAI API Test Results:")
        print("Status: FAILED")
        print(f"Error: {str(e)}")
        return False

if __name__ == "__main__":
    test_new_xai_key()