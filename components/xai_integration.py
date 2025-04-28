"""
xAI Integration Module

This module provides integration with xAI's Grok models,
allowing the platform to leverage both xAI and OpenAI models
for specialized research tasks.
"""

import os
import json
from openai import OpenAI

# Create a custom client with the xAI API endpoint
def create_xai_client():
    """Create and return an xAI client instance"""
    xai_api_key = os.environ.get("XAI_API_KEY")
    if not xai_api_key:
        raise ValueError("XAI_API_KEY environment variable not found")
    
    # Create an OpenAI client with the X.AI endpoint
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=xai_api_key)
    return client

def grok_text_completion(prompt, model="grok-2-1212", max_tokens=500, temperature=0.7):
    """
    Get a completion from Grok text model
    
    Args:
        prompt: Text prompt to send
        model: Grok model to use (default: grok-2-1212)
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    try:
        client = create_xai_client()
        
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"Error calling Grok API: {e}")

def grok_vision_analysis(prompt, image_data, model="grok-2-vision-1212", max_tokens=500):
    """
    Analyze an image using Grok vision model
    
    Args:
        prompt: Text prompt to guide the analysis
        image_data: Base64-encoded image data
        model: Grok vision model to use
        max_tokens: Maximum tokens to generate
        
    Returns:
        Analysis of the image
    """
    try:
        client = create_xai_client()
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}
                        }
                    ]
                }
            ],
            max_tokens=max_tokens
        )
        
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"Error calling Grok Vision API: {e}")

def grok_structured_output(prompt, output_schema, model="grok-2-1212", temperature=0.2):
    """
    Get structured JSON output from Grok
    
    Args:
        prompt: Text prompt explaining the desired output
        output_schema: Description of the schema for structuring output
        model: Grok model to use
        temperature: Controls randomness (lower for more deterministic)
        
    Returns:
        JSON-structured response
    """
    try:
        client = create_xai_client()
        
        # Construct a prompt that requests structured JSON
        structured_prompt = f"""
        {prompt}
        
        Please provide your response in the following JSON schema:
        {output_schema}
        
        Return ONLY valid JSON without any additional text, comments, or explanations.
        """
        
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": structured_prompt}],
            temperature=temperature,
            response_format={"type": "json_object"}
        )
        
        # Parse the JSON response
        result = json.loads(response.choices[0].message.content)
        return result
    except json.JSONDecodeError:
        raise Exception("The model did not return valid JSON")
    except Exception as e:
        raise Exception(f"Error calling Grok API for structured output: {e}")

def analyze_tesla_pattern(pattern_description, pattern_type="mathematical"):
    """
    Analyze a Tesla pattern using Grok
    
    Args:
        pattern_description: Description of the pattern to analyze
        pattern_type: Type of pattern (mathematical, energy, resonance)
        
    Returns:
        Analysis of the pattern focusing on Tesla node properties
    """
    try:
        # Construct a specialized prompt for Tesla pattern analysis
        prompt = f"""
        Analyze the following {pattern_type} pattern related to Tesla nodes (3,6,9):
        
        {pattern_description}
        
        Perform a detailed analysis focusing on:
        1. Digital root properties and preservation
        2. Energy efficiency characteristics (particularly the 46.5% difference)
        3. Probabilistic vs deterministic computational properties
        4. Hyperbolic space characteristics
        5. Any self-similarity or fractal properties
        
        Provide specific mathematical insights related to the pattern.
        """
        
        return grok_text_completion(prompt, max_tokens=800, temperature=0.5)
    except Exception as e:
        raise Exception(f"Error analyzing Tesla pattern: {e}")