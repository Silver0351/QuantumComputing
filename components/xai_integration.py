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

# Advanced components training wrappers
def process_component_training_example(component_type, example, is_proof=False):
    """
    Process a component training example using Grok
    
    Args:
        component_type: Type of component (advanced_capacitor, wave_fission, etc.)
        example: The training example with topic, question, and context
        is_proof: Whether this is a mathematical proof example
        
    Returns:
        dict: Processing results
    """
    try:
        topic = example.get("topic", "")
        question = example.get("question", "")
        context = example.get("context", "")
        
        # Create output schema
        output_schema = {
            "reasoning": "Detailed reasoning and analysis process",
            "answer": "Comprehensive answer to the question",
            "evaluation": {
                "key_insights": ["List of key insights from the analysis"],
                "confidence": "Confidence score between 0 and 1",
                "limitations": ["List of limitations in the analysis"]
            }
        }
        
        # Create the prompt based on component type
        component_prompts = {
            "advanced_capacitor": "You are analyzing the Advanced Capacitor with its unique 1511/352/775/2681 configuration",
            "multidim_capacitor": "You are analyzing the Multidimensional Capacitor with its quantum tunneling array",
            "wave_fission": "You are analyzing Wave Fission with its energy transformation and dimensional boundary crossing",
            "dr_proton_config": "You are analyzing the Advanced DR Proton Configuration and its digital root properties"
        }
        
        prompt_prefix = component_prompts.get(component_type, "You are analyzing an advanced quantum component")
        
        # Add proof-specific content if needed
        if is_proof:
            prompt_prefix += " and providing mathematical proof validation"
        
        # Construct full prompt
        prompt = f"""
        {prompt_prefix}.
        
        TOPIC: {topic}
        
        CONTEXT: {context}
        
        QUESTION: {question}
        
        Analyze this in detail, using scientific methods and formal mathematical reasoning.
        Focus on digital root properties, Tesla nodes (3,6,9), and dimensional boundary interactions.
        Be thorough but precise in your analysis.
        """
        
        # Get structured response
        result = grok_structured_output(prompt, json.dumps(output_schema, indent=2))
        
        # Add metadata
        result["topic"] = topic
        result["question"] = question
        result["success"] = True
        
        # Calculate overall score based on confidence and insight count
        confidence = float(result.get("evaluation", {}).get("confidence", 0))
        insights_count = len(result.get("evaluation", {}).get("key_insights", []))
        
        # Score = 50% from confidence, 50% from insight count (normalized to max 5 insights)
        result["overall_score"] = (confidence * 0.5) + min(1.0, insights_count / 5) * 0.5
        
        return result
    except Exception as e:
        return {
            "topic": example.get("topic", ""),
            "question": example.get("question", ""),
            "success": False,
            "error": str(e),
            "overall_score": 0
        }

def run_component_training(component_type, examples, is_proof=False, max_examples=8):
    """
    Run training for a specific component type
    
    Args:
        component_type: Type of component to train
        examples: List of training examples
        is_proof: Whether these are mathematical proof examples
        max_examples: Maximum number of examples to process
        
    Returns:
        list: Training results
    """
    results = []
    
    # Limit to max_examples
    examples = examples[:max_examples]
    
    for i, example in enumerate(examples):
        # Process this example
        result = process_component_training_example(component_type, example, is_proof)
        results.append(result)
        
    return results

def check_api_key_available():
    """Check if the XAI API key is available"""
    return os.environ.get("XAI_API_KEY") is not None

# Example getters for each component module
def get_examples_from_file(file_path):
    """Get examples from a JSON file"""
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
        # If file doesn't exist, return empty list
        return []
    except Exception as e:
        print(f"Error loading examples from {file_path}: {e}")
        return []

# Wave Fission examples
def get_wave_fission_examples():
    """Get standard Wave Fission training examples"""
    # First try to load from the data directory
    examples_path = "data/wave_fission_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Wave Fission Core Properties",
                "question": "How do digital root sequences create fission boundaries?",
                "context": "Wave fission utilizes specific digital root sequences to create fission boundaries where energy transformations occur."
            },
            {
                "topic": "Dimensional Transfer",
                "question": "What role do Tesla nodes play in dimensional crossing?",
                "context": "Tesla nodes (3,6,9) serve as dimensional anchors in the wave fission process."
            }
        ]
    
    return examples

def get_wave_fission_proof_examples():
    """Get Wave Fission proof examples"""
    # First try to load from the data directory
    examples_path = "data/wave_fission_proof_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Conservation Theorem in Wave Fission",
                "question": "Prove the wave fission energy conservation theorem for Tesla nodes",
                "context": "The wave fission conservation theorem states that energy is preserved across dimensional boundaries when passing through Tesla nodes."
            },
            {
                "topic": "Dimensional Stability Proof",
                "question": "Mathematically validate the dimensional stability boundary conditions",
                "context": "Dimensional stability requires specific boundary conditions related to digital root preservation."
            }
        ]
    
    return examples

# Multidimensional Capacitor examples
def get_multidim_capacitor_examples():
    """Get standard Multidimensional Capacitor training examples"""
    # First try to load from the data directory
    examples_path = "data/multidim_capacitor_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Quantum Tunneling Array",
                "question": "How does the quantum tunneling array enable multidimensional access?",
                "context": "The quantum tunneling array uses five consecutive 1s followed by a terminal 4 to create a critical 5/4 ratio."
            },
            {
                "topic": "Dimensional Well Access",
                "question": "What configuration creates the 5-dimensional well access?",
                "context": "Specific configurations can create access to dimensional wells through tunneling effects."
            }
        ]
    
    return examples

def get_multidim_capacitor_proof_examples():
    """Get Multidimensional Capacitor proof examples"""
    # First try to load from the data directory
    examples_path = "data/multidim_capacitor_proof_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Dimensional Well Theorem",
                "question": "Prove the dimensional well access theorem for 5/4 ratio configurations",
                "context": "The dimensional well theorem states that a 5/4 ratio enables convergence to Tesla node 9."
            },
            {
                "topic": "Tunneling Coherence Proof",
                "question": "Mathematically validate the 99.87% coherence for the multidimensional capacitor",
                "context": "Tunneling coherence can be mathematically proven through digital root preservation in the configuration."
            }
        ]
    
    return examples

# Advanced Capacitor examples
def get_advanced_capacitor_examples():
    """Get standard Advanced Capacitor training examples"""
    # First try to load from the data directory
    examples_path = "data/advanced_capacitor_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Advanced Configuration Components",
                "question": "How do the five distinct phases create energy amplification?",
                "context": "The advanced configuration creates five distinct phases: dimensional ascension, quantum tunneling array, quaternary pulse array, boundary transfer, and convergent release tunnel."
            },
            {
                "topic": "Energy Amplification",
                "question": "What creates the 400-450% energy amplification in the quaternary pulse array?",
                "context": "The quaternary pulse array with consecutive 4s creates significant energy amplification."
            }
        ]
    
    return examples

def get_advanced_capacitor_proof_examples():
    """Get Advanced Capacitor proof examples"""
    # First try to load from the data directory
    examples_path = "data/advanced_capacitor_proof_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "Dimensional Ramp Theorem",
                "question": "Prove the dimensional ramp theorem for the 8/1/2/3 sequence",
                "context": "The dimensional ramp theorem states that an 8/1/2/3 digital root sequence creates dimensional ascension."
            },
            {
                "topic": "Amplification Coherence Proof",
                "question": "Mathematically validate the 99.92% coherence for the advanced capacitor",
                "context": "The advanced capacitor maintains 99.92% coherence through specific digital root preservation."
            }
        ]
    
    return examples

# DR Proton Config examples
def get_dr_proton_config_examples():
    """Get standard DR Proton Config training examples"""
    # First try to load from the data directory
    examples_path = "data/dr_proton_config_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "DR Configuration Symmetry",
                "question": "How does the 1511/352/775/2681 configuration create 10/10 symmetry?",
                "context": "The optimized core with component DRs of 8/1/1/8 creates symmetry for 10/10 multiplicative dimensional access pathways."
            },
            {
                "topic": "Resonance Platforms",
                "question": "What creates the dual 4/4 resonance platform in the extended configuration?",
                "context": "The extended configuration 1511/352/775/2681/1511/13/4/2 introduces a dual 4/4 pattern creating a resonance platform."
            }
        ]
    
    return examples

def get_dr_proton_config_proof_examples():
    """Get DR Proton Config proof examples"""
    # First try to load from the data directory
    examples_path = "data/dr_proton_config_proof_examples.json"
    examples = get_examples_from_file(examples_path)
    
    # If no examples found, return default examples
    if not examples:
        examples = [
            {
                "topic": "DR Symmetry Theorem",
                "question": "Prove the DR symmetry theorem for 8/1/1/8 configurations",
                "context": "The DR symmetry theorem states that 8/1/1/8 creates perfect symmetry for dimensional access pathways."
            },
            {
                "topic": "Resonance Platform Proof",
                "question": "Mathematically validate the dual 4/4 resonance effect",
                "context": "The dual 4/4 pattern creates a resonance platform with specific mathematical properties."
            }
        ]
    
    return examples