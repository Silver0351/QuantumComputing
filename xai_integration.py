"""
xAI integration for image and text analysis using Grok models

This module provides functions for analyzing images and text using Grok's models,
following similar patterns to OpenAI's API for easier interoperability.
"""

import json
import os
import base64
from openai import OpenAI

# Initialize xAI client with API key
XAI_API_KEY = os.environ.get("XAI_API_KEY")
xai_client = OpenAI(base_url="https://api.x.ai/v1", api_key=XAI_API_KEY)

def analyze_image(image_path, prompt="Analyze this image in detail and describe its key elements, context, and any notable aspects."):
    """
    Analyze an image using xAI's Grok vision model
    
    Args:
        image_path: Path to the image file
        prompt: The prompt to send to Grok along with the image
        
    Returns:
        str: The analysis of the image
    """
    # Read image and convert to base64
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-vision-1212",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt,
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"},
                        },
                    ],
                }
            ],
            max_tokens=1000,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image with Grok: {str(e)}"

def analyze_text(text, system_prompt="You are a helpful assistant specialized in quantum computing and resonant systems analysis."):
    """
    Analyze text using xAI's Grok model
    
    Args:
        text: The text to analyze
        system_prompt: The system prompt to guide the analysis
        
    Returns:
        str: The analysis result
    """
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            max_tokens=1500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing text with Grok: {str(e)}"

def structured_analysis(text, analysis_type="technical"):
    """
    Perform structured analysis of text with specific formatting requirements
    
    Args:
        text: The text to analyze
        analysis_type: Type of analysis to perform (technical, summary, etc.)
        
    Returns:
        dict: Structured analysis results
    """
    system_prompts = {
        "technical": "You are a quantum physics expert. Analyze the provided text and return a JSON object with these keys: 'key_concepts', 'mathematical_foundation', 'technical_validity', 'applications', and 'recommendations'.",
        "summary": "You are a research assistant. Summarize the provided text and return a JSON object with these keys: 'summary', 'key_points', and 'notable_elements'.",
        "simulation": "You are a simulation specialist. Analyze the provided text and return a JSON object with these keys: 'simulation_parameters', 'expected_outcomes', 'validation_methods', and 'optimization_suggestions'."
    }
    
    prompt = system_prompts.get(analysis_type, system_prompts["technical"])
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": text}
            ],
            response_format={"type": "json_object"},
            max_tokens=1500,
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": f"Error performing structured analysis with Grok: {str(e)}"}