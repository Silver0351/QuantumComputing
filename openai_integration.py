"""
OpenAI integration for image and text analysis

This module provides functions for analyzing images and text using OpenAI's GPT-4o model,
which has multimodal capabilities.
"""

import json
import os
import base64
from openai import OpenAI

# Initialize OpenAI client with API key
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
openai_client = OpenAI(api_key=OPENAI_API_KEY)

def analyze_image(image_path, prompt="Analyze this image in detail and describe its key elements, context, and any notable aspects."):
    """
    Analyze an image using OpenAI's GPT-4o vision capabilities
    
    Args:
        image_path: Path to the image file
        prompt: The prompt to send to OpenAI along with the image
        
    Returns:
        str: The analysis of the image
    """
    # Read image and convert to base64
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    
    try:
        # Use the newest OpenAI model "gpt-4o" which was released May 13, 2024
        # Do not change this unless explicitly requested by the user
        response = openai_client.chat.completions.create(
            model="gpt-4o",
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
        return f"Error analyzing image: {str(e)}"

def analyze_text(text, system_prompt="You are a helpful assistant specialized in quantum computing and resonant systems analysis."):
    """
    Analyze text using OpenAI's GPT-4o model
    
    Args:
        text: The text to analyze
        system_prompt: The system prompt to guide the analysis
        
    Returns:
        str: The analysis result
    """
    try:
        # Use the newest OpenAI model "gpt-4o" which was released May 13, 2024
        # Do not change this unless explicitly requested by the user
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            max_tokens=1500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing text: {str(e)}"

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
        # Use the newest OpenAI model "gpt-4o" which was released May 13, 2024
        # Do not change this unless explicitly requested by the user
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": text}
            ],
            response_format={"type": "json_object"},
            max_tokens=1500,
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": f"Error performing structured analysis: {str(e)}"}