import os
import json
from openai import OpenAI

# Create a custom OpenAI client with the X.AI endpoint 
def create_xai_client():
    """Create a client for X.AI's Grok API using the OpenAI client library."""
    if not os.environ.get("XAI_API_KEY"):
        return None
    
    return OpenAI(base_url="https://api.x.ai/v1", api_key=os.environ.get("XAI_API_KEY"))

def check_grok_api_key():
    """Check if the Grok API key is available in environment variables."""
    return "XAI_API_KEY" in os.environ and os.environ.get("XAI_API_KEY") is not None

def summarize_quantum_theory(text):
    """
    Summarize quantum theory text using Grok API.
    
    Args:
        text: The quantum theory text to summarize
        
    Returns:
        str: A concise summary of the quantum theory
    """
    client = create_xai_client()
    if not client:
        return "API key not available. Please set the XAI_API_KEY environment variable."
    
    prompt = f"Please summarize the following quantum theory text concisely while maintaining key points:\n\n{text}"
    try:
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Failed to summarize text: {e}"

def analyze_circuit_performance(circuit_description):
    """
    Analyze quantum circuit performance using Grok API.
    
    Args:
        circuit_description: Description of the quantum circuit
        
    Returns:
        dict: Analysis of the circuit's performance including efficiency metrics
    """
    client = create_xai_client()
    if not client:
        return {"error": "API key not available. Please set the XAI_API_KEY environment variable."}
    
    prompt = (
        "You are a quantum computing expert. Analyze the following quantum circuit "
        "description and provide a rating from 1 to 5 stars for efficiency, "
        "coherence preservation, and energy conservation. Respond with JSON in this format: "
        "{'efficiency_rating': number, 'coherence_rating': number, 'energy_conservation_rating': number, "
        "'analysis': 'detailed analysis text'}\n\n"
        f"Circuit: {circuit_description}"
    )
    
    try:
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[{"role": "system", "content": "You are a quantum computing expert."}, 
                      {"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
        )
        
        analysis_text = response.choices[0].message.content
        analysis_json = json.loads(analysis_text)
        return analysis_json
    except Exception as e:
        return {"error": f"Failed to analyze circuit: {e}"}

def generate_plasma_configuration_explanation(config_parameters):
    """
    Generate explanation for plasma configuration parameters using Grok API.
    
    Args:
        config_parameters: Dictionary containing plasma configuration parameters
        
    Returns:
        str: Detailed explanation of the plasma configuration
    """
    client = create_xai_client()
    if not client:
        return "API key not available. Please set the XAI_API_KEY environment variable."
    
    # Convert parameters to formatted string
    params_str = "\n".join([f"- {k}: {v}" for k, v in config_parameters.items()])
    
    prompt = (
        "As a quantum plasma physicist, explain the following plasma configuration "
        "parameters in detail, including expected energy levels, coherence factors, "
        "and dimensional interaction effects:\n\n"
        f"{params_str}"
    )
    
    try:
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": "You are a quantum plasma physicist."},
                {"role": "user", "content": prompt}
            ],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Failed to generate explanation: {e}"

def analyze_image_for_quantum_patterns(base64_image):
    """
    Analyze an image for quantum patterns using Grok Vision API.
    
    Args:
        base64_image: Base64-encoded image data
        
    Returns:
        str: Analysis of quantum patterns in the image
    """
    client = create_xai_client()
    if not client:
        return "API key not available. Please set the XAI_API_KEY environment variable."
    
    try:
        response = client.chat.completions.create(
            model="grok-2-vision-1212",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Analyze this image for quantum patterns. Look for evidence of "
                                   "Tesla nodes (3,6,9), vortex formations, dimensional boundaries, "
                                   "and any other quantum-related patterns. Provide a detailed analysis."
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                        }
                    ]
                }
            ],
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Failed to analyze image: {e}"