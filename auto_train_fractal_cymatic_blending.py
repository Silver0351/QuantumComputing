"""
Auto-training script for the Fractal Cymatic Blending framework.

This script automatically trains the AI on the Fractal Cymatic Blending framework
by adding appropriate training iterations and executing them without user interaction.
"""

import os
import sys
import time
import datetime
import json
from typing import Dict, Any, List, Optional

# Add the current directory to sys.path to ensure imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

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
    import anthropic
    
    client = anthropic.Anthropic(api_key=api_key)
    
    try:
        response = client.completions.create(
            prompt=f"Human: {prompt}\n\nAssistant:",
            model="claude-3-5-sonnet-20241022", # the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
            max_tokens_to_sample=max_tokens,
            temperature=temperature
        )
        return response.completion
    except Exception as e:
        print(f"Error calling Anthropic API: {e}")
        return "Error generating response"

def call_openai_api(api_key, prompt, max_tokens=1000, temperature=0.5):
    """
    Call the OpenAI API directly.
    
    Args:
        api_key: OpenAI API key
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    from openai import OpenAI
    
    client = OpenAI(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o", # the newest OpenAI model is "gpt-4o" which was released May 13, 2024
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        return "Error generating response"

def call_xai_api(api_key, prompt, max_tokens=1000, temperature=0.5):
    """
    Call the xAI Grok API directly.
    
    Args:
        api_key: xAI API key
        prompt: Text prompt to send
        max_tokens: Maximum tokens to generate
        temperature: Controls randomness (0-1)
        
    Returns:
        Generated response text
    """
    from openai import OpenAI
    
    # Using OpenAI's client with xAI's endpoint
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="grok-2-1212",  # Grok-2 model
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling xAI API: {e}")
        return "Error generating response"

def auto_train_fractal_cymatic_blending():
    """
    Run the Fractal Cymatic Blending training automatically.
    
    This function:
    1. Gets the fractal cymatic blending training iterations
    2. Processes each iteration by sending questions to the AI model
    3. Evaluates responses based on expected topics and metrics
    4. Stores results to track training progress
    """
    # Initialize training runner with our patched methods
    try:
        from components.training_runner import TrainingRunner
        from fix_training_integration import initialize_fixes
        
        # Apply the fixes to ensure robust training
        initialize_fixes()
        
        trainer = TrainingRunner()
        
        # Check for training progress file
        progress_file = "fractal_cymatic_blending_training_progress.json"
        completed_iterations = []
        
        if os.path.exists(progress_file):
            try:
                with open(progress_file, "r") as f:
                    progress_data = json.load(f)
                    completed_iterations = progress_data.get("completed_iterations", [])
            except:
                print("Error loading progress file, starting fresh")
        
        # Get total iterations
        from components.ai_training_json_modules import get_fractal_cymatic_blending_total_iterations
        total_iterations = get_fractal_cymatic_blending_total_iterations()
        
        print(f"Starting Fractal Cymatic Blending training: {len(completed_iterations)}/{total_iterations} iterations completed")
        
        # Process each iteration
        for i in range(1, total_iterations + 1):
            if i in completed_iterations:
                print(f"Iteration {i} already completed, skipping")
                continue
                
            print(f"\n===== Running Fractal Cymatic Blending iteration {i}/{total_iterations} =====")
            
            # Run the iteration with our patched method
            result = trainer.run_fractal_cymatic_blending_iteration(i)
            
            if result.get("success", False):
                print(f"✓ Iteration {i} completed successfully")
                print(f"  Questions: {result['questions_passed']}/{result['questions_total']} passed")
                print(f"  Pass rate: {result.get('pass_rate', 0) * 100:.1f}%")
                
                # Add to completed iterations
                completed_iterations.append(i)
                
                # Save progress
                with open(progress_file, "w") as f:
                    json.dump({
                        "completed_iterations": sorted(completed_iterations),
                        "last_updated": datetime.datetime.now().isoformat()
                    }, f, indent=2)
            else:
                print(f"✗ Iteration {i} failed: {result.get('error', 'Unknown error')}")
        
        print("\n===== Fractal Cymatic Blending Training Complete =====")
        print(f"Successfully completed {len(completed_iterations)}/{total_iterations} iterations")
        
        return {
            "success": True,
            "completed_iterations": completed_iterations,
            "total_iterations": total_iterations
        }
        
    except Exception as e:
        print(f"Error in auto_train_fractal_cymatic_blending: {e}")
        import traceback
        traceback.print_exc()
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    # Run the training automatically
    result = auto_train_fractal_cymatic_blending()
    
    # Exit with appropriate code
    sys.exit(0 if result.get("success", False) else 1)