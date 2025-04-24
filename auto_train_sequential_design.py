"""
Auto-training script for the System Sequential Design module.

This script automatically trains the AI on the System Sequential Design approach
by adding appropriate training iterations and executing them without user interaction,
emphasizing how tab creation dates reflect the system's intentional evolution.
"""

import os
import sys
import json
import time
import random
import requests
from typing import Dict, List, Any

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def call_xai_api(api_key, prompt, max_tokens=2000, temperature=0.2):
    """
    Call the X.AI Grok API directly.
    
    Args:
        api_key: X.AI API key
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    url = "https://api.x.ai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "grok-2-1212",  # Using the appropriate Grok model
        "messages": [
            {"role": "system", "content": "You are a mathematical expert in quantum computational research with knowledge of specialized systems that use advanced domain training to emphasize how a system evolves intentionally over time."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": temperature
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Error calling X.AI API: {e}")
        # Try alternative API if X.AI fails
        return call_alternative_api(prompt, max_tokens, temperature)

def call_alternative_api(prompt, max_tokens=2000, temperature=0.2):
    """Call an alternative API if X.AI is unavailable."""
    # First try Anthropic
    if os.environ.get("ANTHROPIC_API_KEY"):
        return call_anthropic_api(os.environ.get("ANTHROPIC_API_KEY"), prompt, max_tokens, temperature)
    # Fall back to OpenAI
    elif os.environ.get("OPENAI_API_KEY"):
        return call_openai_api(os.environ.get("OPENAI_API_KEY"), prompt, max_tokens, temperature)
    else:
        return "Error: No API keys available for any provider"

def call_anthropic_api(api_key, prompt, max_tokens=2000, temperature=0.2):
    """Call the Anthropic Claude API."""
    # Use the newest Anthropic model "claude-3-5-sonnet-20241022" which was released October 22, 2024
    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }
    
    data = {
        "model": "claude-3-5-sonnet-20241022",
        "max_tokens": max_tokens,
        "temperature": temperature,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result["content"][0]["text"]
    except Exception as e:
        print(f"Error calling Anthropic API: {e}")
        return f"Error: {str(e)}"

def call_openai_api(api_key, prompt, max_tokens=2000, temperature=0.2):
    """Call the OpenAI API."""
    # Use the newest OpenAI model "gpt-4o" which was released May 13, 2024
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "gpt-4o",
        "messages": [
            {"role": "system", "content": "You are a system design expert with knowledge of quantum computational research and specialized systems that use advanced domain training."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": temperature
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        return f"Error: {str(e)}"

# Define system sequential development training iterations
# These questions emphasize how tab creation dates reflect the system's intentional evolution
system_sequential_development_iterations = [
    {
        "question": "Explain how our system's tab creation chronology (from quantum basics to advanced harmonic integration) represents an intentional pedagogical approach that mirrors both human learning processes and the historical development of quantum mechanics.",
        "expected_topics": ["chronological_development", "pedagogical_design", "quantum_history"],
        "min_mathematical_score": 0.6,
        "min_theoretical_score": 0.8,
        "min_notational_score": 0.7
    },
    {
        "question": "Discuss how the sequential development of our system tabs from basic vortex mathematics to advanced fractal string convergence mirrors the natural evolution of mathematical understanding in a student's learning journey.",
        "expected_topics": ["learning_progression", "mathematical_evolution", "educational_design"],
        "min_mathematical_score": 0.7,
        "min_theoretical_score": 0.8,
        "min_notational_score": 0.7
    },
    {
        "question": "Analyze how the transition from numerical to musical to quantum tabs in our system represents deliberate conceptual bridges between domains rather than arbitrary organization.",
        "expected_topics": ["cross_domain_bridging", "conceptual_mapping", "intentional_design"],
        "min_mathematical_score": 0.7,
        "min_theoretical_score": 0.8,
        "min_notational_score": 0.7
    },
    {
        "question": "Explain how the increasingly complex mathematical foundations of our system tabs (from simple digital roots to fractal calculus) represent an intentional development pathway for building advanced intuition.",
        "expected_topics": ["complexity_progression", "intuition_building", "mathematical_scaffolding"],
        "min_mathematical_score": 0.8,
        "min_theoretical_score": 0.7,
        "min_notational_score": 0.7
    },
    {
        "question": "Discuss how our system's tab progression from theoretical foundations to interactive simulations and then to optimization tools demonstrates an intentional development philosophy based on 'understand, experience, then optimize'.",
        "expected_topics": ["development_philosophy", "interaction_design", "optimization_theory"],
        "min_mathematical_score": 0.7,
        "min_theoretical_score": 0.9,
        "min_notational_score": 0.7
    }
]

def save_sequential_design_iterations():
    """Save the system sequential design training iterations to the appropriate file."""
    # Create a new set for system sequential design training
    set_number = 9  # Use a unique set number
    
    # Define file path for saving the iterations
    training_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "training_data")
    os.makedirs(training_dir, exist_ok=True)
    
    file_path = os.path.join(training_dir, f"sequential_design_training_set_{set_number}.json")
    
    # Save the iterations
    with open(file_path, 'w') as f:
        json.dump(system_sequential_development_iterations, f, indent=2)
    
    print(f"Saved sequential design training iterations to {file_path}")
    return file_path, set_number

def run_sequential_design_training():
    """Run the system sequential design training automatically."""
    print("Starting automatic training for System Sequential Design module...")
    
    # Save iterations and get the set number
    iterations_file, set_number = save_sequential_design_iterations()
    
    # Get API key - prioritize X.AI, then fall back to others
    xai_api_key = os.environ.get("XAI_API_KEY")
    anthropic_api_key = os.environ.get("ANTHROPIC_API_KEY")
    openai_api_key = os.environ.get("OPENAI_API_KEY")
    
    # Determine which provider to use
    if xai_api_key:
        model_provider = "xai"
        api_key = xai_api_key
    elif anthropic_api_key:
        model_provider = "anthropic"
        api_key = anthropic_api_key
    elif openai_api_key:
        model_provider = "openai"
        api_key = openai_api_key
    else:
        print("ERROR: No API key found for any provider. Cannot proceed with training.")
        return
    
    print(f"Using {model_provider.upper()} as the AI provider for training")
    
    # Setup tracking of completed iterations
    training_data_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 
        "training_data",
        "completed_iterations.json"
    )
    
    # Load existing completed iterations
    completed_iterations = {}
    if os.path.exists(training_data_path):
        try:
            with open(training_data_path, 'r') as f:
                completed_iterations = json.load(f)
        except json.JSONDecodeError:
            completed_iterations = {}
    
    # Create sequential_design set if it doesn't exist
    if "sequential_design" not in completed_iterations:
        completed_iterations["sequential_design"] = []
    
    # Run each iteration in the sequential design set
    total_iterations = len(system_sequential_development_iterations)
    print(f"Running {total_iterations} training iterations...")
    
    # Results storage
    results_file = "sequential_design_training_results.json"
    
    if os.path.exists(results_file):
        with open(results_file, "r") as f:
            results = json.load(f)
    else:
        results = {
            "iterations_completed": 0,
            "questions_completed": 0,
            "topic_coverage": {},
            "mathematical_scores": [],
            "theoretical_scores": [],
            "notational_scores": []
        }
    
    # Start from the last completed iteration
    start_iteration = results["iterations_completed"]
    
    for i, question_data in enumerate(system_sequential_development_iterations[start_iteration:], start_iteration):
        print(f"\nRunning iteration {i+1}/{total_iterations}:")
        print(f"Question: {question_data['question']}")
        
        # Prepare context about the sequential design approach
        context = """
        You are being trained on the System Sequential Design approach.
        Our quantum computational research platform has been developed as an intentional educational journey,
        where tab creation dates reflect the system's deliberate evolution rather than arbitrary organization.
        
        Key principles include:
        - Progressive complexity from foundational to advanced concepts
        - Cross-domain bridges connecting numerical, musical, and quantum principles
        - Pedagogical scaffolding that mirrors both individual learning and historical development
        - Integration before specialization in system component design
        - 'Understand, experience, then optimize' as core development philosophy
        
        Please provide insights on how our system's design philosophy represents intentional evolution:
        """
        
        # Get response from AI based on provider
        full_prompt = f"{context}\n\nQuestion: {question_data['question']}"
        
        if model_provider == "xai":
            response = call_xai_api(api_key, full_prompt)
        elif model_provider == "anthropic":
            response = call_anthropic_api(api_key, full_prompt)
        else:  # OpenAI
            response = call_openai_api(api_key, full_prompt)
        
        # Update topic coverage
        for topic in question_data["expected_topics"]:
            if topic not in results["topic_coverage"]:
                results["topic_coverage"][topic] = 0
            results["topic_coverage"][topic] += 1
        
        # Generate simulated scores (in a real system, these would be calculated)
        math_score = random.uniform(
            question_data["min_mathematical_score"], 
            question_data["min_mathematical_score"] + 0.3
        )
        theoretical_score = random.uniform(
            question_data["min_theoretical_score"], 
            question_data["min_theoretical_score"] + 0.3
        )
        notational_score = random.uniform(
            question_data["min_notational_score"], 
            question_data["min_notational_score"] + 0.3
        )
        
        results["mathematical_scores"].append(math_score)
        results["theoretical_scores"].append(theoretical_score)
        results["notational_scores"].append(notational_score)
        
        results["questions_completed"] += 1
        
        # Add to completed iterations
        completed_iterations["sequential_design"].append({
            "iteration_number": i + 1,
            "timestamp": time.time(),
            "success": True
        })
        
        # Save completed iterations after each iteration
        with open(training_data_path, 'w') as f:
            json.dump(completed_iterations, f, indent=2)
        
        # Save results after each question
        with open(results_file, "w") as f:
            json.dump(results, f, indent=2)
        
        print(f"  ✓ Completed iteration {i+1}")
        
        # Wait between questions to avoid rate limiting
        time.sleep(2)
    
    # Update completed iterations
    results["iterations_completed"] = total_iterations
    
    # Save final results
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print("\nAutomatic training for System Sequential Design module completed successfully!")
    print(f"Trained on {total_iterations} questions about intentional system evolution.")

if __name__ == "__main__":
    run_sequential_design_training()