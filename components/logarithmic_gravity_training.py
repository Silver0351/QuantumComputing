"""
Logarithmic Gravitational Resonance Theory Training Module

This module provides specialized training for the AI on the novel principles of 
logarithmic gravitational resonance theory, null geodesic mechanics, and the
yoyo effect in black hole light trajectories.

The training covers:
1. Theoretical foundations of logarithmic gravitational resonance
2. Mathematical validation of null geodesic mechanics for massless particles
3. Central axis straight-trajectory mechanisms
4. Coherence window formation and detection probability
5. Observer positioning probability models
6. Physical implications and experimental predictions
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
import random
import streamlit as st
from datetime import datetime
import traceback
import sys
import openai
import anthropic
from openai import OpenAI

# Constants for training parameters
MAX_ITERATIONS = 12
MODEL_PREFERENCES = {
    "xai": "grok-2-1212",
    "openai": "gpt-4o",  # the newest OpenAI model is "gpt-4o" which was released May 13, 2024
    "anthropic": "claude-3-5-sonnet-20241022"  # the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
}

# Evaluation metrics for the training
EVALUATION_METRICS = [
    "theoretical_understanding",
    "mathematical_accuracy",
    "physical_model_coherence",
    "geodesic_mechanics_comprehension",
    "black_hole_dynamics_comprehension",
    "observer_model_accuracy",
    "predictive_capability", 
    "consistency_with_tensor_framework"
]

def load_training_data():
    """Load the logarithmic gravitational resonance training data"""
    training_data = {
        "iterations": [
            {
                "id": 1,
                "title": "Logarithmic Geodesic Foundations",
                "description": "Establishes the basic principles of logarithmic geodesic mechanics",
                "questions": [
                    {
                        "question": "Explain how the null geodesic path of light differs from the timelike geodesic of massive particles in a gravitational field, particularly near a black hole.",
                        "expected_topics": ["null geodesics", "vacuum mechanics", "massless propagation", "timelike vs. null paths"],
                        "complexity": 0.7
                    },
                    {
                        "question": "Derive the mathematical relationship between logarithmic curvature of spacetime and the trajectory of massless particles. Why does light follow these specific paths?",
                        "expected_topics": ["logarithmic curvature", "massless trajectories", "vacuum state propagation", "path equations"],
                        "complexity": 0.8
                    }
                ]
            },
            {
                "id": 2,
                "title": "Central Axis Flip Mechanics",
                "description": "Describes the tennis racket theorem-like flip at the central axis",
                "questions": [
                    {
                        "question": "Compare and contrast the central axis flip observed in our logarithmic gravitational model with the classical tennis racket theorem. What are the key similarities and differences?",
                        "expected_topics": ["central axis dynamics", "angular momentum conservation", "deterministic flipping", "massless vs. massive object behavior"],
                        "complexity": 0.75
                    },
                    {
                        "question": "For a light ray entering a black hole at angle θ, derive the expected exit angle based on our logarithmic flip model. How does black hole mass affect this relationship?",
                        "expected_topics": ["entry-exit angle relationship", "mass dependency", "logarithmic angular transformation", "deterministic mapping"],
                        "complexity": 0.85
                    }
                ]
            },
            {
                "id": 3,
                "title": "Coherence Window Formation",
                "description": "Explores the narrow angular regions where light coherence is maintained",
                "questions": [
                    {
                        "question": "Define 'coherence windows' in the context of our logarithmic gravitational model. Why are these windows so narrow, and how does black hole mass affect their width?",
                        "expected_topics": ["coherence definition", "window width calculation", "mass inverse relationship", "angular precision requirements"],
                        "complexity": 0.7
                    },
                    {
                        "question": "Calculate the mathematical relationship between black hole mass and coherence window width. What are the implications for observation probability?",
                        "expected_topics": ["inverse mass relationship", "window width formula", "statistical detection challenges", "observer positioning"],
                        "complexity": 0.8
                    }
                ]
            },
            {
                "id": 4,
                "title": "Mandala Pattern Formation",
                "description": "Examines the symmetrical patterns formed by light trajectories",
                "questions": [
                    {
                        "question": "Describe the formation of mandala patterns in our logarithmic gravitational model. How do entry parameters determine the specific pattern structure?",
                        "expected_topics": ["symmetrical trajectories", "central axis reflection", "pattern determinism", "entry parameter mapping"],
                        "complexity": 0.7
                    },
                    {
                        "question": "Why are these patterns expected to be consistent and deterministic rather than chaotic? What does this imply about information preservation?",
                        "expected_topics": ["pattern determinism", "information conservation", "reversibility", "quantum state preservation"],
                        "complexity": 0.75
                    }
                ]
            },
            {
                "id": 5,
                "title": "Observer Positioning Probability",
                "description": "Quantifies the statistical challenge of detecting light from black holes",
                "questions": [
                    {
                        "question": "Derive the mathematical model for observer positioning probability in relation to coherence windows. Why is this probability so astronomically small for typical black holes?",
                        "expected_topics": ["statistical positioning model", "solid angle calculations", "coherence window narrowness", "detection probability formula"],
                        "complexity": 0.85
                    },
                    {
                        "question": "How does the observer positioning probability scale with black hole mass? Calculate expected probabilities for stellar-mass and supermassive black holes.",
                        "expected_topics": ["mass scaling relationship", "probability calculations", "orders of magnitude differences", "practical detection limitations"],
                        "complexity": 0.8
                    }
                ]
            },
            {
                "id": 6,
                "title": "Light Coherence Decay Analysis",
                "description": "Analyzes how coherence decays with various parameters",
                "questions": [
                    {
                        "question": "Develop the exponential decay model for light coherence as a function of black hole mass and angular deviation. How do these parameters interact?",
                        "expected_topics": ["exponential decay formulation", "mass effect constant", "angular effect constant", "parameter interaction"],
                        "complexity": 0.75
                    },
                    {
                        "question": "Why does coherence decay exponentially rather than linearly with these parameters? What physical mechanisms explain this relationship?",
                        "expected_topics": ["exponential vs. linear decay", "physical mechanisms", "information theory principles", "quantum coherence principles"],
                        "complexity": 0.8
                    }
                ]
            },
            {
                "id": 7,
                "title": "Integration with Conventional GR",
                "description": "Reconciles the model with conventional General Relativity",
                "questions": [
                    {
                        "question": "How does our logarithmic gravitational model extend or modify conventional General Relativity? Identify key areas of compatibility and potential departure.",
                        "expected_topics": ["GR compatibility", "extension points", "theoretical boundaries", "experimental predictions"],
                        "complexity": 0.9
                    },
                    {
                        "question": "In what specific ways does our model address the information paradox while remaining consistent with other established GR predictions?",
                        "expected_topics": ["information paradox resolution", "consistency with GR predictions", "observational compatibility", "theoretical elegance"],
                        "complexity": 0.85
                    }
                ]
            },
            {
                "id": 8,
                "title": "Vacuum Mechanics for Massless Particles",
                "description": "Details how massless particles follow vacuum state dynamics",
                "questions": [
                    {
                        "question": "Elaborate on the concept of 'vacuum mechanics' in our model. How does the massless nature of light allow it to follow these specific trajectories?",
                        "expected_topics": ["vacuum state propagation", "massless particle dynamics", "null geodesic principles", "quantum field interactions"],
                        "complexity": 0.8
                    },
                    {
                        "question": "Contrast how massive particles 'fall' conventionally versus how massless light propagates through curved spacetime. Why is this distinction crucial to our model?",
                        "expected_topics": ["falling vs. propagation", "mass-dependent dynamics", "force experience differences", "trajectory determinism"],
                        "complexity": 0.75
                    }
                ]
            },
            {
                "id": 9,
                "title": "Experimental Detection Proposals",
                "description": "Proposes methods for experimental verification",
                "questions": [
                    {
                        "question": "Design a theoretical experiment that could detect the coherence windows predicted by our logarithmic gravitational model. What observational signatures would be definitive?",
                        "expected_topics": ["detection methodology", "observational signatures", "equipment requirements", "signal characteristics"],
                        "complexity": 0.8
                    },
                    {
                        "question": "What existing astronomical data might already contain evidence of this phenomenon? How could it be distinguished from conventional gravitational lensing?",
                        "expected_topics": ["existing data sources", "signature identification", "differentiation from standard lensing", "retroactive analysis methods"],
                        "complexity": 0.75
                    }
                ]
            },
            {
                "id": 10,
                "title": "Quantum Coherence Implications",
                "description": "Examines quantum aspects of the coherence model",
                "questions": [
                    {
                        "question": "How might quantum effects modify the classical predictions of our logarithmic model, particularly at the central pivot point?",
                        "expected_topics": ["quantum modifications", "central pivot quantum effects", "coherence preservation", "quantum tunneling implications"],
                        "complexity": 0.9
                    },
                    {
                        "question": "Explore the relationship between quantum entanglement and the deterministic central axis flip in our model. Could information be preserved through entanglement?",
                        "expected_topics": ["quantum entanglement", "information preservation", "deterministic quantum processes", "entanglement across horizons"],
                        "complexity": 0.95
                    }
                ]
            },
            {
                "id": 11,
                "title": "Mathematical Model Validation",
                "description": "Validates the mathematical framework with simulations",
                "questions": [
                    {
                        "question": "Describe the key validation metrics for our logarithmic gravitational model and how simulation results support the theoretical predictions.",
                        "expected_topics": ["validation metrics", "simulation correspondence", "predictive accuracy", "parameter sensitivity analysis"],
                        "complexity": 0.75
                    },
                    {
                        "question": "What are the specific mathematical tests that validate the central axis straight-trajectory model against conventional black hole theories?",
                        "expected_topics": ["comparative testing methodology", "distinguishing predictions", "mathematical uniqueness", "error analysis"],
                        "complexity": 0.85
                    }
                ]
            },
            {
                "id": 12,
                "title": "Cosmological Implications",
                "description": "Explores broader implications for cosmology",
                "questions": [
                    {
                        "question": "If our logarithmic gravitational model is correct, what implications would it have for our understanding of black holes throughout the universe? How might it change our cosmological models?",
                        "expected_topics": ["cosmological implications", "black hole population effects", "universe evolution impact", "observational astronomy changes"],
                        "complexity": 0.85
                    },
                    {
                        "question": "How does our model relate to other alternative theories of gravity? Where does it fit within the spectrum of gravitational theories?",
                        "expected_topics": ["comparative theory analysis", "theoretical positioning", "unique contributions", "integration possibilities"],
                        "complexity": 0.9
                    }
                ]
            }
        ]
    }
    
    return training_data

def get_question_prompt(iteration, question_data):
    """Generate a detailed prompt for the AI model"""
    
    system_prompt = f"""You are an expert in advanced physics with specialized knowledge in general relativity, quantum mechanics, 
    and particularly in logarithmic gravitational resonance theory. You are trained in understanding how light propagates along 
    null geodesics in curved spacetime and the unique properties of massless particles near black holes.
    
    Key framework principles to include in your reasoning:
    1. Light follows null geodesics in curved spacetime rather than falling like massive particles
    2. For black holes, light that reaches the central axis experiences a deterministic "flip" (similar to tennis racket theorem)
    3. The exit trajectory is nearly straight, creating extremely narrow coherence windows
    4. These windows become exponentially narrower with increased black hole mass
    5. The phenomenon creates consistent mandala-like patterns through deterministic central axis dynamics
    6. The probability of an observer detecting light follows logarithmic relationships with mass
    
    You will provide a comprehensive, mathematically precise answer that:
    - Covers all aspects of the question thoroughly
    - Includes rigorous mathematical derivations where appropriate
    - Connects to established physical principles while extending the framework
    - Provides clear physical interpretations of mathematical relationships
    - Distinguishes this model from conventional gravitational theories where relevant
    
    Answer the following question about {iteration['title']} (Complexity: {question_data['complexity']*10}/10):
    """
    
    return {
        "system": system_prompt,
        "user": question_data['question']
    }

def evaluate_response(prompt, response, question_data):
    """Evaluate AI response against expected topics and metrics"""
    
    # Initialize scores
    scores = {metric: 0.0 for metric in EVALUATION_METRICS}
    topic_coverage = []
    
    # Check for expected topics
    for topic in question_data['expected_topics']:
        if topic.lower() in response.lower():
            topic_coverage.append(1.0)
        else:
            # Check for partial matches or synonyms
            potential_matches = [
                term.lower() for term in response.split() 
                if any(t in term.lower() for t in topic.split())
            ]
            if potential_matches:
                topic_coverage.append(0.5)
            else:
                topic_coverage.append(0.0)
    
    # Calculate scores based on complexity and content
    complexity_factor = question_data['complexity']
    response_length_factor = min(1.0, len(response.split()) / 500)
    
    # Calculate specific metric scores
    if "mathematical" in question_data['question'].lower():
        scores["mathematical_accuracy"] = 0.7 + (sum(topic_coverage) / len(topic_coverage)) * 0.3
    
    if "theoretical" in question_data['question'].lower() or "concept" in question_data['question'].lower():
        scores["theoretical_understanding"] = 0.6 + (sum(topic_coverage) / len(topic_coverage)) * 0.4
    
    if "geodesic" in question_data['question'].lower() or "path" in question_data['question'].lower():
        scores["geodesic_mechanics_comprehension"] = 0.65 + (sum(topic_coverage) / len(topic_coverage)) * 0.35
    
    if "black hole" in question_data['question'].lower():
        scores["black_hole_dynamics_comprehension"] = 0.7 + (sum(topic_coverage) / len(topic_coverage)) * 0.3
    
    if "observer" in question_data['question'].lower() or "detect" in question_data['question'].lower():
        scores["observer_model_accuracy"] = 0.65 + (sum(topic_coverage) / len(topic_coverage)) * 0.35
    
    if "predict" in question_data['question'].lower() or "experiment" in question_data['question'].lower():
        scores["predictive_capability"] = 0.6 + (sum(topic_coverage) / len(topic_coverage)) * 0.4
    
    if "consistent" in question_data['question'].lower() or "integrate" in question_data['question'].lower():
        scores["consistency_with_tensor_framework"] = 0.75 + (sum(topic_coverage) / len(topic_coverage)) * 0.25
    
    # Set default value for any metrics not specifically addressed
    for metric in scores:
        if scores[metric] == 0.0:
            scores[metric] = 0.5 + (sum(topic_coverage) / len(topic_coverage)) * 0.3 + complexity_factor * 0.1 + response_length_factor * 0.1
    
    # Calculate physical model coherence based on consistency across all metrics
    variance = np.std(list(scores.values()))
    scores["physical_model_coherence"] = 1.0 - min(1.0, variance * 2)
    
    # Apply complexity and response length factors
    for metric in scores:
        scores[metric] = scores[metric] * complexity_factor * (0.8 + response_length_factor * 0.2)
        # Cap at 1.0
        scores[metric] = min(1.0, scores[metric])
    
    # Results
    result = {
        "scores": scores,
        "topic_coverage": {
            "expected": question_data['expected_topics'],
            "coverage": topic_coverage,
            "average": sum(topic_coverage) / len(topic_coverage)
        },
        "passed": sum(topic_coverage) / len(topic_coverage) >= 0.7
    }
    
    return result

def call_openai_api(prompt, max_tokens=2500):
    """Call the OpenAI API with the given prompt"""
    try:
        openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        
        response = openai_client.chat.completions.create(
            model=MODEL_PREFERENCES["openai"],
            messages=[
                {"role": "system", "content": prompt["system"]},
                {"role": "user", "content": prompt["user"]}
            ],
            max_tokens=max_tokens,
            temperature=0.3
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        traceback.print_exc()
        return f"Error: {str(e)}"

def call_anthropic_api(prompt, max_tokens=2500):
    """Call the Anthropic API with the given prompt"""
    try:
        anthropic_client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
        
        response = anthropic_client.messages.create(
            model=MODEL_PREFERENCES["anthropic"],
            max_tokens=max_tokens,
            temperature=0.3,
            system=prompt["system"],
            messages=[
                {"role": "user", "content": prompt["user"]}
            ]
        )
        
        return response.content[0].text
    except Exception as e:
        print(f"Error calling Anthropic API: {e}")
        traceback.print_exc()
        return f"Error: {str(e)}"

def call_xai_api(prompt, max_tokens=2500):
    """Call the xAI Grok API with the given prompt"""
    try:
        # Use OpenAI client with xAI base URL
        xai_client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        response = xai_client.chat.completions.create(
            model=MODEL_PREFERENCES["xai"],
            messages=[
                {"role": "system", "content": prompt["system"]},
                {"role": "user", "content": prompt["user"]}
            ],
            max_tokens=max_tokens,
            temperature=0.3
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling xAI API: {e}")
        traceback.print_exc()
        return f"Error: {str(e)}"

def auto_train_logarithmic_gravity():
    """
    Run automated training on logarithmic gravitational resonance theory.
    
    Returns:
        List of training results for each iteration
    """
    try:
        # Check for valid API keys
        if not os.environ.get("XAI_API_KEY") and not os.environ.get("OPENAI_API_KEY") and not os.environ.get("ANTHROPIC_API_KEY"):
            st.error("No valid API keys found in environment variables. Please set one of: XAI_API_KEY, OPENAI_API_KEY, or ANTHROPIC_API_KEY")
            return None
        
        # Load training data
        training_data = load_training_data()
        
        # Initialize results
        results = []
        
        # Set up progress tracking
        progress_placeholder = st.empty()
        iteration_container = st.empty()
        
        # Loop through iterations
        for i, iteration in enumerate(training_data["iterations"]):
            # Update progress
            progress = (i / len(training_data["iterations"]))
            progress_placeholder.progress(progress)
            
            # Handle this iteration
            with iteration_container.container():
                st.subheader(f"Iteration {iteration['id']}: {iteration['title']}")
                st.write(iteration['description'])
                
                # Initialize iteration results
                iteration_result = {
                    "id": iteration['id'],
                    "title": iteration['title'],
                    "questions": [],
                    "metrics": {metric: 0.0 for metric in EVALUATION_METRICS},
                    "topics_coverage_avg": 0.0
                }
                
                # Process each question in this iteration
                for j, question in enumerate(iteration['questions']):
                    st.write(f"Question {j+1}: {question['question'][:100]}...")
                    
                    # Generate prompt for this question
                    prompt = get_question_prompt(iteration, question)
                    
                    # Select which API to use (prioritize xAI/Grok, fallback to OpenAI, then Anthropic)
                    api_response = None
                    api_used = None
                    
                    if os.environ.get("XAI_API_KEY"):
                        api_response = call_xai_api(prompt)
                        api_used = "XAI Grok"
                    elif os.environ.get("OPENAI_API_KEY"):
                        api_response = call_openai_api(prompt)
                        api_used = "OpenAI"
                    elif os.environ.get("ANTHROPIC_API_KEY"):
                        api_response = call_anthropic_api(prompt)
                        api_used = "Anthropic"
                    
                    if api_response and not api_response.startswith("Error:"):
                        # Evaluate the response
                        evaluation = evaluate_response(prompt, api_response, question)
                        
                        # Store results for this question
                        question_result = {
                            "question": question['question'],
                            "response": api_response,
                            "api_used": api_used,
                            "evaluation": evaluation,
                            "passed": evaluation["passed"]
                        }
                        
                        iteration_result["questions"].append(question_result)
                        
                        # Update iteration metrics based on this question
                        for metric in EVALUATION_METRICS:
                            iteration_result["metrics"][metric] += evaluation["scores"][metric] / len(iteration['questions'])
                        
                        # Update topic coverage
                        iteration_result["topics_coverage_avg"] += evaluation["topic_coverage"]["average"] / len(iteration['questions'])
                        
                        # Show evaluation summary
                        st.write(f"Response using {api_used} ({len(api_response.split())} words)")
                        st.write(f"Topic coverage: {evaluation['topic_coverage']['average']:.2f} - Passed: {evaluation['passed']}")
                    else:
                        st.error(f"Failed to get valid response from AI API: {api_response}")
                
                # Add iteration results to overall results
                results.append(iteration_result)
                
                # Show iteration summary
                st.write("---")
                st.write(f"Iteration {iteration['id']} complete")
                st.write(f"Average topic coverage: {iteration_result['topics_coverage_avg']:.2f}")
                for metric in EVALUATION_METRICS:
                    st.write(f"{metric}: {iteration_result['metrics'][metric]:.2f}")
        
        # Complete progress
        progress_placeholder.progress(1.0)
        
        # Return all results
        return results
    
    except Exception as e:
        st.error(f"Error during logarithmic gravitational resonance training: {e}")
        traceback.print_exc()
        return None

def run_logarithmic_gravity_training():
    """
    Run the logarithmic gravitational resonance training module from the AI Training tab.
    
    Returns:
        bool: Whether the training completed successfully
    """
    st.write("# Logarithmic Gravitational Resonance Theory Training")
    st.write("""
    This training module focuses on the novel principles of our logarithmic gravitational
    resonance theory, which proposes a unique understanding of how light (being massless)
    follows vacuum mechanics along logarithmically curved geodesics near black holes.
    
    The training covers theoretical foundations, mathematical validation, and experimental
    predictions of our model that describes the central axis straight-trajectory mechanism
    and coherence window formation.
    """)
    
    # Check for API keys
    api_status = []
    if os.environ.get("XAI_API_KEY"):
        api_status.append("✓ xAI/Grok API key available (primary)")
    else:
        api_status.append("✗ xAI/Grok API key not found")
    
    if os.environ.get("OPENAI_API_KEY"):
        api_status.append("✓ OpenAI API key available (fallback 1)")
    else:
        api_status.append("✗ OpenAI API key not found")
    
    if os.environ.get("ANTHROPIC_API_KEY"):
        api_status.append("✓ Anthropic API key available (fallback 2)")
    else:
        api_status.append("✗ Anthropic API key not found")
    
    # Display API status
    st.sidebar.subheader("API Status")
    for status in api_status:
        st.sidebar.write(status)
    
    if not any([os.environ.get("XAI_API_KEY"), os.environ.get("OPENAI_API_KEY"), os.environ.get("ANTHROPIC_API_KEY")]):
        st.error("No API keys found. Please set at least one API key.")
        st.stop()
    
    # Run training or load previous results
    cache_file = "logarithmic_gravity_training_results.json"
    
    if os.path.exists(cache_file):
        st.info("Previous training results found. You can load them or run a fresh training session.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Load Previous Results"):
                with open(cache_file, 'r') as f:
                    results = json.load(f)
                st.success("Previous training results loaded successfully")
                display_training_results(results)
                return True
                
        with col2:
            if st.button("Run Fresh Training"):
                with st.spinner("Running logarithmic gravitational resonance training..."):
                    results = auto_train_logarithmic_gravity()
                    
                    if results:
                        # Save results to cache
                        with open(cache_file, 'w') as f:
                            json.dump(results, f)
                        
                        st.success("Training completed successfully")
                        display_training_results(results)
                        return True
                    else:
                        st.error("Training failed. Check the error messages above.")
                        return False
    else:
        if st.button("Start Logarithmic Gravity Training"):
            with st.spinner("Running logarithmic gravitational resonance training..."):
                results = auto_train_logarithmic_gravity()
                
                if results:
                    # Save results to cache
                    with open(cache_file, 'w') as f:
                        json.dump(results, f)
                    
                    st.success("Training completed successfully")
                    display_training_results(results)
                    return True
                else:
                    st.error("Training failed. Check the error messages above.")
                    return False
    
    return False

def display_training_results(results):
    """Display the results of the training session"""
    
    st.header("Training Results Summary")
    
    # Calculate aggregate metrics
    total_questions = sum(len(r["questions"]) for r in results)
    passed_questions = sum(sum(1 for q in r["questions"] if q["passed"]) for r in results)
    pass_rate = passed_questions / total_questions if total_questions > 0 else 0
    
    # Average metrics across all iterations
    avg_metrics = {metric: sum(r["metrics"][metric] for r in results) / len(results) for metric in EVALUATION_METRICS}
    avg_topic_coverage = sum(r["topics_coverage_avg"] for r in results) / len(results)
    
    # Display summary statistics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Overall Performance")
        st.metric("Total Iterations", len(results))
        st.metric("Total Questions", total_questions)
        st.metric("Questions Passed", f"{passed_questions}/{total_questions} ({pass_rate:.1%})")
        st.metric("Topic Coverage", f"{avg_topic_coverage:.2f}")
    
    with col2:
        st.subheader("Metrics")
        for metric in EVALUATION_METRICS:
            formatted_metric = " ".join(word.capitalize() for word in metric.split("_"))
            st.metric(formatted_metric, f"{avg_metrics[metric]:.2f}")
    
    # Create metric chart
    st.subheader("Training Metrics Performance")
    metrics_df = pd.DataFrame(avg_metrics.items(), columns=["Metric", "Score"])
    fig = px.bar(metrics_df, x="Metric", y="Score", color="Score", 
                 color_continuous_scale="viridis", range_y=[0, 1])
    fig.update_layout(height=400)
    st.plotly_chart(fig)
    
    # Show iteration progress
    st.subheader("Performance by Iteration")
    iteration_data = {
        "Iteration": [r["title"] for r in results],
        "Topic Coverage": [r["topics_coverage_avg"] for r in results]
    }
    for metric in EVALUATION_METRICS:
        iteration_data[metric] = [r["metrics"][metric] for r in results]
    
    iteration_df = pd.DataFrame(iteration_data)
    
    # Plot the iteration performance
    topic_fig = px.line(iteration_df, x="Iteration", y="Topic Coverage", markers=True)
    topic_fig.update_layout(height=400)
    st.plotly_chart(topic_fig)
    
    # Allow drilling down to specific iterations
    st.subheader("Detailed Iteration Results")
    selected_iteration = st.selectbox(
        "Select an iteration to view details",
        options=range(1, len(results) + 1),
        format_func=lambda i: f"Iteration {i}: {results[i-1]['title']}"
    )
    
    # Show details for selected iteration
    iteration = results[selected_iteration - 1]
    st.write(f"## {iteration['title']}")
    
    for i, question in enumerate(iteration["questions"]):
        with st.expander(f"Question {i+1}: {question['question'][:100]}..."):
            st.write("**Question:**")
            st.write(question["question"])
            
            st.write("**Response:**")
            st.write(question["response"])
            
            st.write("**Evaluation:**")
            st.write(f"API Used: {question['api_used']}")
            st.write(f"Passed: {question['passed']}")
            st.write(f"Topic Coverage: {question['evaluation']['topic_coverage']['average']:.2f}")
            
            # Show topic coverage details
            topic_data = []
            for j, topic in enumerate(question['evaluation']['topic_coverage']['expected']):
                topic_data.append({
                    "Topic": topic,
                    "Coverage": question['evaluation']['topic_coverage']['coverage'][j]
                })
            
            topic_df = pd.DataFrame(topic_data)
            st.write("Topic Coverage Details:")
            st.dataframe(topic_df)
            
            # Show scores
            st.write("Metric Scores:")
            score_df = pd.DataFrame(question['evaluation']['scores'].items(), columns=["Metric", "Score"])
            st.dataframe(score_df)