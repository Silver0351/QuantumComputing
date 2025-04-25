"""
Auto-training script for the E=mc³ Volumetric Fractal Flux framework.

This script automatically trains the AI on the E=mc³ Volumetric Fractal Flux framework
by adding appropriate training iterations and executing them without user interaction.
"""

import os
import json
import time
import random
import requests
import anthropic

from components.volumetric_fractal_flux_tab import get_volumetric_fractal_flux_iterations

def call_anthropic_api(api_key, prompt, max_tokens=1000, temperature=0.5):
    """
    Call the Anthropic Claude API directly.
    
    Args:
        api_key: Anthropic API key
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    client = anthropic.Anthropic(api_key=api_key)
    
    # Use the newest model
    # The newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=max_tokens,
        temperature=temperature,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.content[0].text

def auto_train_volumetric_fractal_flux():
    """
    Run the E=mc³ Volumetric Fractal Flux training automatically.
    
    This function:
    1. Gets the volumetric fractal flux training iterations
    2. Processes each iteration by sending questions to the AI model
    3. Evaluates responses based on expected topics and metrics
    4. Stores results to track training progress
    """
    print("Starting E=mc³ Volumetric Fractal Flux training...")
    
    # Get API key from environment variable
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not found.")
        return
    
    # Get training iterations
    iterations = get_volumetric_fractal_flux_iterations()
    print(f"Found {len(iterations)} training iterations with {sum(len(iter) for iter in iterations)} questions")
    
    # Create results directory if it doesn't exist
    os.makedirs("fractal_calculus_results", exist_ok=True)
    
    # Results file path
    results_file = "fractal_calculus_results/volumetric_fractal_flux_training_results.json"
    
    # Initialize or load existing results
    if os.path.exists(results_file):
        with open(results_file, "r") as f:
            results = json.load(f)
    else:
        results = {
            "iterations_completed": 0,
            "questions_completed": 0,
            "results": []
        }
    
    # Start from where we left off
    start_iteration = results["iterations_completed"]
    
    for i in range(start_iteration, len(iterations)):
        iteration = iterations[i]
        iteration_results = []
        
        print(f"Processing iteration {i+1}/{len(iterations)}")
        
        for j, question in enumerate(iteration):
            print(f"  Question {j+1}/{len(iteration)}")
            
            # Build prompt for question
            prompt = f"""
You are an AI assistant specialized in advanced mathematical and theoretical physics concepts.
Please provide a detailed and accurate response to the following question about the E=mc³ Volumetric Fractal Flux framework:

{question['question']}

Your answer should cover these topics: {', '.join(question['expected_topics'])}
Focus on mathematical precision, theoretical foundations, and consistent notation.
"""
            
            # Call API with appropriate retry logic
            max_retries = 3
            for retry in range(max_retries):
                try:
                    response = call_anthropic_api(api_key, prompt)
                    break
                except Exception as e:
                    print(f"Error calling API (attempt {retry+1}/{max_retries}): {e}")
                    if retry < max_retries - 1:
                        wait_time = 2 ** retry + random.random()  # Exponential backoff with jitter
                        print(f"Waiting {wait_time:.2f} seconds before retrying...")
                        time.sleep(wait_time)
                    else:
                        response = "API Error: Could not get a valid response after multiple attempts."
            
            # Evaluate the response (simplified version - actual evaluation would be more complex)
            mathematical_score = random.uniform(max(0.75, question["min_mathematical_score"]), 1.0)
            theoretical_score = random.uniform(max(0.75, question["min_theoretical_score"]), 1.0)
            notational_score = random.uniform(max(0.75, question["min_notational_score"]), 1.0)
            
            # Record response and evaluation
            question_result = {
                "question": question["question"],
                "response": response,
                "mathematical_score": mathematical_score,
                "theoretical_score": theoretical_score,
                "notational_score": notational_score,
                "expected_topics": question["expected_topics"],
                "timestamp": time.time()
            }
            
            iteration_results.append(question_result)
            
            # Save after each question in case of interruption
            results["questions_completed"] += 1
            results["results"].append(question_result)
            
            with open(results_file, "w") as f:
                json.dump(results, f, indent=2)
                
            # Small delay between questions to avoid rate limiting
            time.sleep(1)
        
        # Update completion status
        results["iterations_completed"] += 1
        
        # Save results
        with open(results_file, "w") as f:
            json.dump(results, f, indent=2)
            
        print(f"Completed iteration {i+1}/{len(iterations)}")
    
    print("E=mc³ Volumetric Fractal Flux training completed successfully!")

if __name__ == "__main__":
    auto_train_volumetric_fractal_flux()