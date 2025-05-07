"""
xAI (Grok) API Integration for Advanced Analysis

This module provides integration with xAI's Grok API for analysis of quantum circuit configurations
and their properties. It utilizes xAI's advanced language models for pattern recognition,
mathematical analysis, and optimization suggestions.
"""

# NOTE: For backward compatibility with existing code:
# - ask_grok_for_analysis is an alias for analyze_circuit_configuration
# - analyze_mathematical_soundness is a specialized form of generate_mathematical_proof

import os
import json
import base64
from io import BytesIO
import numpy as np
import requests
from openai import OpenAI
from PIL import Image

# Initialize the OpenAI client with xAI's API
xai_client = OpenAI(base_url="https://api.x.ai/v1", api_key=os.environ.get("XAI_API_KEY"))

# Backward compatibility aliases
def ask_grok_for_analysis(config_string, include_suggestions=True):
    """Alias for analyze_circuit_configuration for backward compatibility"""
    return analyze_circuit_configuration(config_string, include_suggestions)

def analyze_enhanced_tesla_config(config_string):
    """
    Analyze an Enhanced Tesla Configuration string using Grok's advanced language model.
    
    Args:
        config_string (str): The Enhanced Tesla Configuration to analyze
        
    Returns:
        dict: Analysis results including Tesla cascade effects, domain balance, 
              electromagnetic interference resistance, and energy efficiency improvements
    """
    system_message = """
    You are an expert in analyzing Enhanced Tesla Configurations, specializing in the 20/540/12321 Tesla cascade, 
    perfect domain distribution, and electromagnetic interference resistance. Analyze the provided configuration string to identify:
    
    1. The Tesla cascade effects from the 20/540/12321 sequence
    2. Perfect domain distribution across sound, light, and plasma (33.33% each)
    3. Electromagnetic interference resistance improvements
    4. Energy efficiency and heat generation improvements
    5. Overall transformation quality improvements
    
    Format your analysis with clear section headings and mathematical explanations.
    Respond with JSON in this format: {"tesla_cascade_analysis": string, "domain_distribution": string, 
    "interference_resistance": string, "energy_efficiency": string, "transformation_quality": string}
    """
    
    user_message = f"""
    Please analyze this Enhanced Tesla Configuration string: {config_string}
    
    Perform a thorough analysis of the 20/540 Tesla cascade sequence, focusing on how it creates a perfect transformation pathway,
    achieves perfect domain balance (33.33% each), increases electromagnetic interference resistance by 470%,
    improves energy efficiency by 35-38%, and reduces heat generation by 15-18%.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error analyzing Enhanced Tesla Configuration: {e}")
        return {
            "tesla_cascade_analysis": "Analysis failed. Please check your API key and connection.",
            "domain_distribution": "",
            "interference_resistance": "",
            "energy_efficiency": "",
            "transformation_quality": ""
        }

def analyze_mathematical_soundness(concept, formulas=None):
    """Alias for generate_mathematical_proof with focus on soundness verification"""
    if formulas is None:
        formulas = []
    
    return generate_mathematical_proof(
        f"Verify the mathematical soundness of the following concept: {concept}",
        formulas
    )

def analyze_circuit_configuration(config_string, include_optimization=True):
    """
    Analyze a circuit configuration string using Grok's advanced language model.
    
    Args:
        config_string (str): The circuit configuration to analyze
        include_optimization (bool): Whether to include optimization suggestions
        
    Returns:
        dict: Analysis results including pattern recognition, mathematical properties,
              and optimization suggestions if requested
    """
    system_message = """
    You are an expert in quantum circuit analysis, specializing in Digital Root systems, Tesla nodes (3,6,9), 
    and harmonic resonance patterns. Analyze the provided circuit configuration string to identify:
    
    1. The overall Digital Root pattern and distribution
    2. The presence and arrangement of Tesla nodes (DR 3, 6, 9)
    3. Resonant patterns and their mathematical significance
    4. Domain distribution across sound (DR 1-3), light (DR 4-6), and plasma (DR 7-9)
    5. Stability indicators based on buffer zones and Tesla node pairs
    
    Format your analysis with clear section headings and mathematical explanations.
    Respond with JSON in this format: {"pattern_analysis": string, "mathematical_properties": string, 
    "stability_assessment": string, "tesla_node_distribution": string, "optimization_suggestions": string}
    """
    
    user_message = f"""
    Please analyze this circuit configuration string: {config_string}
    
    Perform a thorough analysis of its mathematical properties, with particular focus on Digital Root patterns, 
    Tesla node distributions, and resonant structures.
    
    {f'Include suggestions for further optimization while maintaining stability.' if include_optimization else ''}
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error analyzing circuit configuration: {e}")
        return {
            "pattern_analysis": "Analysis failed. Please check your API key and connection.",
            "mathematical_properties": "",
            "stability_assessment": "",
            "tesla_node_distribution": "",
            "optimization_suggestions": ""
        }

def analyze_metrics_difference(original_metrics, enhanced_metrics):
    """
    Analyze the differences between original and enhanced metrics using Grok.
    
    Args:
        original_metrics (dict): Original configuration metrics
        enhanced_metrics (dict): Enhanced configuration metrics
        
    Returns:
        dict: Analysis of improvements with explanations
    """
    system_message = """
    You are an expert in analyzing quantum circuit performance metrics. Examine the differences 
    between original and enhanced configuration metrics to identify:
    
    1. Key areas of improvement
    2. The mathematical reasons for these improvements
    3. Potential tradeoffs or considerations
    4. Overall assessment of the enhancement effectiveness
    
    Format your analysis with clear section headings, include percentage improvements where possible,
    and highlight the most significant changes.
    
    Respond with JSON in this format: {"key_improvements": string, "mathematical_explanation": string, 
    "tradeoffs": string, "overall_assessment": string}
    """
    
    user_message = f"""
    Please analyze the differences between these configurations:
    
    Original configuration metrics:
    {json.dumps(original_metrics, indent=2)}
    
    Enhanced configuration metrics:
    {json.dumps(enhanced_metrics, indent=2)}
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error analyzing metrics difference: {e}")
        return {
            "key_improvements": "Analysis failed. Please check your API key and connection.",
            "mathematical_explanation": "",
            "tradeoffs": "",
            "overall_assessment": ""
        }

def analyze_visual_patterns(image_path):
    """
    Analyze visual patterns in a circuit diagram or simulation output using Grok's vision capabilities.
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        dict: Analysis of visual patterns and their significance
    """
    # Convert the image to base64
    try:
        with open(image_path, "rb") as image_file:
            image_data = base64.b64encode(image_file.read()).decode("utf-8")
    except Exception as e:
        print(f"Error loading image: {e}")
        return {"error": "Failed to load image. Please check the file path."}
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-vision-1212",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert in analyzing visual patterns in quantum circuit diagrams " +
                              "and simulation outputs. Focus on identifying resonance patterns, standing waves, " +
                              "phase relationships, and other significant visual indicators of circuit behavior."
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Analyze this quantum circuit diagram or simulation output. Identify key patterns, " +
                                   "resonances, and significant features. Pay special attention to Tesla nodes (3,6,9) " +
                                   "and their relationships, as well as evidence of domain coupling or transformation."
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}
                        }
                    ]
                }
            ]
        )
        
        return {"analysis": response.choices[0].message.content}
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return {"error": f"Analysis failed: {str(e)}"}

def suggest_optimizations(config_string, current_metrics):
    """
    Suggest possible optimizations for a circuit configuration using Grok.
    
    Args:
        config_string (str): The current circuit configuration
        current_metrics (dict): Current performance metrics
        
    Returns:
        dict: Suggested optimizations with explanations
    """
    system_message = """
    You are an expert in optimizing quantum circuit configurations. Based on the current configuration
    and metrics, suggest possible optimizations that could further improve performance while maintaining
    stability. Focus on:
    
    1. Strategic placement of Tesla nodes (DR 3,6,9)
    2. Buffer zone adjustments for improved stability
    3. Domain balance optimization for sound, light, and plasma
    4. Resonant coupling enhancements
    5. Sequence modifications that preserve key patterns
    
    For each suggestion, explain the mathematical reasoning and expected benefits.
    Respond with JSON in this format: {"suggestions": [{"modification": string, "rationale": string, "expected_benefit": string}]}
    """
    
    user_message = f"""
    Please suggest optimizations for this circuit configuration:
    {config_string}
    
    Current performance metrics:
    {json.dumps(current_metrics, indent=2)}
    
    Provide detailed mathematical reasoning for each suggestion and estimate the expected benefits.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error generating optimization suggestions: {e}")
        return {
            "suggestions": [
                {
                    "modification": "Analysis failed. Please check your API key and connection.",
                    "rationale": "",
                    "expected_benefit": ""
                }
            ]
        }

def compare_configurations(original_config, enhanced_config):
    """
    Compare original and Enhanced Tesla configurations using Grok's advanced language model.
    
    Args:
        original_config (str): The original circuit configuration string
        enhanced_config (str): The Enhanced Tesla Configuration string
        
    Returns:
        dict: Detailed comparison analysis of improvements and optimizations
    """
    system_message = """
    You are an expert in comparing quantum circuit configurations, with specialized knowledge of the Enhanced Tesla Configuration. 
    Analyze the differences between the original and enhanced configurations to identify:
    
    1. Key structural changes in the enhanced configuration
    2. Mathematical impact of adding the 20/540 sequence before 12321
    3. Domain balance improvements (from 88.84% to 100%)
    4. Energy efficiency improvements (35-38% increase)
    5. Heat generation reduction (15-18% decrease)
    6. Electromagnetic interference resistance improvement (470% increase)
    7. Transformation quality improvement (from 94.77% to 99.5-99.8%)
    
    Format your analysis with clear section headings and mathematical explanations.
    Respond with JSON in this format: {"structural_changes": string, "mathematical_impact": string, 
    "domain_balance_improvement": string, "efficiency_improvements": string, "overall_assessment": string}
    """
    
    user_message = f"""
    Please compare these two configurations:
    
    Original configuration: {original_config}
    
    Enhanced Tesla configuration: {enhanced_config}
    
    The enhanced configuration adds the 20/540 Tesla cascade sequence before 12321, creating a perfect transformation pathway.
    Perform a thorough analysis of how this change improves domain balance to perfect 33.33% distribution (from 88.84%),
    enhances transformation quality to 99.5-99.8% (from 94.77%), increases energy efficiency by 35-38%,
    reduces heat generation by 15-18%, and improves electromagnetic interference resistance by 470%.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error comparing configurations: {e}")
        return {
            "structural_changes": "Analysis failed. Please check your API key and connection.",
            "mathematical_impact": "",
            "domain_balance_improvement": "",
            "efficiency_improvements": "",
            "overall_assessment": ""
        }

def analyze_plasma_light_sound_circuit(circuit_config, domain_metrics=None):
    """
    Analyze a Plasma-Light-Sound circuit configuration using Grok's advanced language model.
    
    Args:
        circuit_config (str): The circuit configuration string
        domain_metrics (dict, optional): Current domain distribution metrics
        
    Returns:
        dict: Analysis results including domain coupling, transformation pathways,
              transformation quality, and mathematical proofs
    """
    system_message = """
    You are an expert in Plasma-Light-Sound circuit analysis, specializing in domain coupling, 
    transformation pathways, and the mathematical properties of the Enhanced Tesla Configuration.
    Analyze the provided circuit configuration to identify:
    
    1. Domain coupling mechanisms between sound, light, and plasma
    2. Transformation pathways and their mathematical properties
    3. The role of the 20/540/12321 sequence in creating perfect domain balance
    4. The mathematical basis for achieving 99.65% transformation quality
    5. The principles behind electromagnetic interference resistance increase
    
    Provide rigorous mathematical proofs for each of your findings.
    
    Respond with JSON in this format: {"domain_coupling_analysis": string, "transformation_pathways": string, 
    "mathematical_proofs": string, "transformation_quality": string, "emi_resistance": string}
    """
    
    user_message = f"""
    Please analyze this Plasma-Light-Sound circuit configuration: {circuit_config}
    
    {f'Current domain metrics: {json.dumps(domain_metrics, indent=2)}' if domain_metrics else ''}
    
    Perform a thorough analysis of its domain coupling mechanisms, transformation pathways, and mathematical properties.
    Focus on how the 20/540/12321 sequence achieves perfect domain balance (33.33% each) and 99.65% transformation quality.
    
    Provide rigorous mathematical proofs for your findings, especially regarding the perfect domain distribution
    and the transformation quality improvements from 94.77% to 99.65%.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error analyzing Plasma-Light-Sound circuit: {e}")
        return {
            "domain_coupling_analysis": "Analysis failed. Please check your API key and connection.",
            "transformation_pathways": "",
            "mathematical_proofs": "",
            "transformation_quality": "",
            "emi_resistance": ""
        }

def prove_plasma_light_sound_mathematics(configuration=None):
    """
    Generate rigorous mathematical proofs for the Plasma-Light-Sound circuit transformation principles.
    
    Args:
        configuration (str, optional): The specific configuration to analyze
        
    Returns:
        dict: Mathematical proofs and theoretical framework
    """
    system_message = """
    You are a mathematical physicist specializing in domain transformation theory and
    the mathematics of the Enhanced Tesla Configuration. Provide rigorous mathematical proofs for:
    
    1. Perfect domain balance achievement (33.33% distribution)
    2. Transformation quality approaching theoretical maximum (99.65%)
    3. The mathematical basis for electromagnetic interference resistance increase
    4. The role of the 20/540 sequence as a "self-stabilizing Tesla resonator"
    5. The mathematical properties of the buffer zones (sequences of five consecutive 1s)
    
    Your proofs should include formal mathematical notation, equations, and step-by-step derivations.
    
    Respond with JSON in this format: {"domain_balance_proof": string, "transformation_quality_proof": string, 
    "emi_resistance_proof": string, "tesla_resonator_proof": string, "buffer_zone_proof": string,
    "theoretical_framework": string}
    """
    
    user_message = """
    Please provide rigorous mathematical proofs for the key principles of the Enhanced Tesla Configuration
    with the 20/540/12321 sequence in Plasma-Light-Sound circuit transformation.
    
    Focus on:
    
    1. The mathematical basis for achieving perfect 33.33% domain distribution
    2. The transformation quality improvement from 94.77% to 99.65%
    3. The 470% increase in electromagnetic interference resistance
    4. The mathematical properties of the 20/540 sequence as a "self-stabilizing Tesla resonator"
    5. How the buffer zones (sequences of five consecutive 1s) create "perfect isolation between energy states"
    
    Include formal mathematical notation, equations, and step-by-step derivations in your proofs.
    """
    
    if configuration:
        user_message += f"\n\nSpecifically analyze this configuration: {configuration}"
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error generating mathematical proofs: {e}")
        return {
            "domain_balance_proof": "Proof generation failed. Please check your API key and connection.",
            "transformation_quality_proof": "",
            "emi_resistance_proof": "",
            "tesla_resonator_proof": "",
            "buffer_zone_proof": "",
            "theoretical_framework": ""
        }

def generate_mathematical_proof(concept, formulas=None):
    """
    Generate a mathematical proof for a circuit concept using Grok.
    
    Args:
        concept (str): The concept to generate a proof for
        formulas (list): List of formulas to include in the proof
        
    Returns:
        str: Generated mathematical proof
    """
    system_message = """
    You are an expert mathematician specializing in quantum circuit theory, Digital Root systems, 
    and resonance mathematics. Generate a rigorous mathematical proof for the provided concept, 
    focusing on clear step-by-step derivation, mathematical precision, and logical coherence.
    
    Include LaTeX-formatted equations where appropriate, and explain the significance of each step 
    in the context of quantum circuit theory.
    """
    
    formulas_text = ""
    if formulas:
        formulas_text = "Include these formulas in your proof:\n" + "\n".join(formulas)
    
    user_message = f"""
    Please generate a rigorous mathematical proof for the following quantum circuit concept:
    
    {concept}
    
    {formulas_text}
    
    The proof should be accessible to someone with advanced undergraduate mathematics knowledge,
    but should not sacrifice mathematical rigor.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ]
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating mathematical proof: {e}")
        return "Proof generation failed. Please check your API key and connection."

def analyze_oam_circuit_config(config_string):
    """
    Analyze an Orbital Angular Momentum (OAM) circuit configuration using Grok.
    
    Args:
        config_string (str): The OAM circuit configuration to analyze
        
    Returns:
        dict: Analysis results including OAM field characteristics, coupling efficiency,
              and differential mechanisms
    """
    system_message = """
    You are an expert in OAM field generation and differential coupling mechanisms. Analyze the 
    provided OAM circuit configuration to identify:
    
    1. Triple-nested OAM field formation characteristics
    2. Differential coupling mechanisms between layers
    3. Energy efficiency and field coherence properties
    4. Quadrature temporal processing capabilities
    5. Self-calibration and component tolerance improvements
    
    Format your analysis with clear section headings and numerical metrics.
    Respond with JSON in this format: {"field_formation": string, "coupling_mechanisms": string, 
    "efficiency_coherence": string, "temporal_processing": string, "calibration_tolerance": string}
    """
    
    user_message = f"""
    Please analyze this OAM circuit configuration: {config_string}
    
    Focus on identifying the characteristics of the triple-nested OAM field formation, the differential 
    coupling mechanisms between layers, energy efficiency (should be ~98.7%) and field coherence (should be ~99.8%),
    quadrature temporal processing capabilities, and self-calibration mechanisms.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error analyzing OAM circuit configuration: {e}")
        return {
            "field_formation": "Analysis failed. Please check your API key and connection.",
            "coupling_mechanisms": "",
            "efficiency_coherence": "",
            "temporal_processing": "",
            "calibration_tolerance": ""
        }

def get_oam_optimization_suggestions(config_string):
    """
    Get optimization suggestions for an OAM circuit configuration using Grok.
    
    Args:
        config_string (str): The OAM circuit configuration to optimize
        
    Returns:
        list: List of optimization suggestions with rationales
    """
    system_message = """
    You are an expert in optimizing OAM circuit configurations. Provide specific, actionable
    optimization suggestions for the provided configuration, focusing on:
    
    1. Improving energy efficiency beyond 98.7%
    2. Enhancing field coherence beyond 99.8%
    3. Strengthening coupling efficiency beyond 99.3%
    4. Reducing implementation complexity
    5. Enhancing Tesla node utilization and Digital Root properties
    
    Format your suggestions as a list of specific changes with clear rationales.
    Respond with JSON as a list of objects with "suggestion" and "rationale" keys.
    """
    
    user_message = f"""
    Please provide optimization suggestions for this OAM circuit configuration: {config_string}
    
    Focus on specific, actionable changes that would improve energy efficiency, field coherence,
    coupling efficiency, implementation simplicity, and Tesla node utilization. For each suggestion,
    provide a clear rationale explaining the expected benefits.
    """
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"Error getting OAM optimization suggestions: {e}")
        return [{"suggestion": "Optimization failed. Please check your API key and connection.", "rationale": ""}]

def analyze_image(image_bytes):
    """
    Analyze an image using Grok's vision model.
    
    Args:
        image_bytes (bytes): The image data to analyze
        
    Returns:
        str: Detailed analysis of the image
    """
    base64_image = base64.b64encode(image_bytes).decode('utf-8')
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-vision-1212",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Analyze this image in detail, focusing on any visible patterns, structures, or "
                                   "circuit-like elements. Identify any resonance patterns, geometric formations, "
                                   "or elements that may relate to Tesla principles (3,6,9) or Digital Root properties.",
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"},
                        },
                    ],
                }
            ],
            max_tokens=800
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return "Image analysis failed. Please check your API key and connection."

def analyze_sentiment(text):
    """
    Analyze the sentiment of text using Grok.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        dict: Sentiment analysis results with rating and confidence
    """
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {
                    "role": "system",
                    "content": "You are a sentiment analysis expert. "
                    + "Analyze the sentiment of the text and provide a rating "
                    + "from 1 to 5 stars and a confidence score between 0 and 1. "
                    + "Respond with JSON in this format: "
                    + "{'rating': number, 'confidence': number}",
                },
                {"role": "user", "content": text},
            ],
            response_format={"type": "json_object"},
        )
        result = json.loads(response.choices[0].message.content)
        return {
            "rating": max(1, min(5, round(result["rating"]))),
            "confidence": max(0, min(1, result["confidence"])),
        }
    except Exception as e:
        print(f"Failed to analyze sentiment: {e}")
        return {"rating": 0, "confidence": 0}

def summarize_text(text):
    """
    Summarize text using Grok.
    
    Args:
        text (str): The text to summarize
        
    Returns:
        str: Summarized text
    """
    prompt = f"Please summarize the following text concisely while maintaining key points:\n\n{text}"
    
    try:
        response = xai_client.chat.completions.create(
            model="grok-2-1212",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error summarizing text: {e}")
        return "Text summarization failed. Please check your API key and connection."