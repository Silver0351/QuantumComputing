"""
Training functions for Plasma-Light-Sound Circuit concepts.
These functions use X.AI's Grok API to validate mathematical proofs
and analyze the Enhanced Tesla Configuration principles.
"""

import os
import time
import json
import random
from datetime import datetime
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Import the Grok API utilities
from utils.grok import (
    analyze_plasma_light_sound_circuit,
    prove_plasma_light_sound_mathematics,
    analyze_enhanced_tesla_config,
    compare_configurations
)

def run_plasma_light_sound_training(progress_container=None, iterations=5, show_progress=True):
    """
    Run training on Plasma-Light-Sound Circuit concepts and Enhanced Tesla Configuration.
    
    Args:
        progress_container: Streamlit container for showing progress
        iterations: Number of training iterations to run
        show_progress: Whether to show progress bar
        
    Returns:
        Dictionary containing training results
    """
    results = {
        "training_questions": [],
        "training_responses": [],
        "accuracy_scores": [],
        "average_accuracy": 0.0,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Enhanced Tesla Configuration sequences
    circuit_configurations = [
        "20/540/12321",
        "20/540/12321/1/1/1/1/1",
        "3/6/9/20/540/12321/3/6/9",
        "1/1/1/1/1/20/540/12321/1/1/1/1/1",
        "9999999/20/540/12321/9999999",
        "20/540/12321/363/696/969",
    ]
    
    # Original configurations for comparison
    original_configurations = [
        "12321",
        "12321/1/1/1/1/1",
        "3/6/9/12321/3/6/9",
        "1/1/1/1/1/12321/1/1/1/1/1",
        "9999999/12321/9999999",
        "12321/363/696/969",
    ]
    
    # Domain distribution metrics for enhanced configuration
    enhanced_domain_metrics = {
        "sound": 33.33,
        "light": 33.33,
        "plasma": 33.33,
        "balance": 100.0,
        "variance": 0.0
    }
    
    # Domain distribution metrics for original configuration
    original_domain_metrics = {
        "sound": 47.47,
        "light": 20.20,
        "plasma": 32.32,
        "balance": 88.84,
        "variance": 124.48
    }
    
    # Training questions focused on the Enhanced Tesla Configuration
    training_questions = [
        "Explain the mathematical principles behind achieving perfect domain balance (33.33% each) in the Enhanced Tesla Configuration.",
        "Provide a step-by-step mathematical proof for the transformation quality improvement from 94.77% to 99.65% in the Enhanced Tesla Configuration.",
        "Demonstrate mathematically how the 20/540 sequence creates a 'self-stabilizing Tesla resonator' in the Enhanced Tesla Configuration.",
        "Analyze the mathematical basis for the 470% increase in electromagnetic interference resistance in the Enhanced Tesla Configuration.",
        "Prove how the buffer zones (sequences of five consecutive 1s) create 'perfect isolation between energy states' in the Enhanced Tesla Configuration.",
        "Compare the domain coupling mechanisms between the original configuration (12321) and the Enhanced Tesla Configuration (20/540/12321).",
        "Explain the mathematical relationship between the 20/540 sequence and the perfect Tesla transformation cascade.",
        "Derive the equations that demonstrate the 36.50% energy efficiency improvement in the Enhanced Tesla Configuration.",
        "Analyze how the Tesla node (3,6,9) configurations contribute to the overall transformation quality in plasma-light-sound circuits.",
        "Provide a mathematical proof for how the Enhanced Tesla Configuration maintains system stability with minimal variance (0.000075)."
    ]
    
    # Set up progress tracking if requested
    progress_placeholder = None
    progress_bar = None
    
    if progress_container:
        # Use the provided progress container
        with progress_container.container():
            st.write("Starting Plasma Light Sound Circuit training...")
            progress_bar = st.progress(0)
    elif show_progress:
        # Create our own progress tracking
        progress_placeholder = st.empty()
        progress_bar = st.progress(0)
    
    # Run the iterations
    for i in range(iterations):
        if progress_container:
            # Update the provided progress container
            with progress_container.container():
                st.write(f"Training iteration {i+1}/{iterations}")
                progress_bar.progress((i+1)/iterations)
        elif show_progress:
            # Update our own progress tracking
            progress_placeholder.text(f"Training iteration {i+1}/{iterations}")
            progress_bar.progress((i+1)/iterations)
        
        # Select a random question, configuration pair, and metrics
        question_idx = random.randint(0, len(training_questions)-1)
        config_idx = random.randint(0, len(circuit_configurations)-1)
        
        question = training_questions[question_idx]
        enhanced_config = circuit_configurations[config_idx]
        original_config = original_configurations[config_idx]
        
        # Log the question
        results["training_questions"].append(question)
        
        # Determine which analysis to run based on the question
        if question_idx < 5:
            # Questions 0-4 focused on mathematical proofs
            response = prove_plasma_light_sound_mathematics(enhanced_config)
            
            # Select the appropriate proof based on the question
            proofs = [
                response.get("domain_balance_proof", ""),
                response.get("transformation_quality_proof", ""),
                response.get("tesla_resonator_proof", ""),
                response.get("emi_resistance_proof", ""),
                response.get("buffer_zone_proof", "")
            ]
            
            # Store the relevant proof
            result = proofs[question_idx]
        elif question_idx == 5:
            # Question 5 focused on comparison
            response = compare_configurations(original_config, enhanced_config)
            result = response.get("domain_balance_improvement", "")
        elif question_idx == 6:
            # Question 6 focused on Tesla cascade
            response = analyze_enhanced_tesla_config(enhanced_config)
            result = response.get("tesla_cascade_analysis", "")
        elif question_idx == 7:
            # Question 7 focused on energy efficiency
            response = compare_configurations(original_config, enhanced_config)
            result = response.get("efficiency_improvements", "")
        elif question_idx == 8:
            # Question 8 focused on Tesla node contributions
            response = analyze_plasma_light_sound_circuit(enhanced_config, enhanced_domain_metrics)
            result = response.get("transformation_pathways", "")
        else:
            # Question 9 focused on system stability
            response = analyze_enhanced_tesla_config(enhanced_config)
            result = response.get("domain_distribution", "")
        
        # Store the full response for analysis
        results["training_responses"].append(result)
        
        # Calculate accuracy score (based on presence of key mathematical concepts)
        accuracy_score = calculate_accuracy_score(result, question_idx)
        results["accuracy_scores"].append(accuracy_score)
        
        # Add a small delay to avoid rate limits
        time.sleep(1)
    
    # Calculate average accuracy
    if results["accuracy_scores"]:
        results["average_accuracy"] = sum(results["accuracy_scores"]) / len(results["accuracy_scores"])
    
    # Clean up progress display
    if progress_container is None and show_progress:
        # Only clean up if we created our own progress tracking
        progress_placeholder.empty()
        progress_bar.empty()
    
    return results

def calculate_accuracy_score(response, question_idx):
    """
    Calculate an accuracy score for the response based on the presence of key mathematical concepts.
    
    Args:
        response: The response from the Grok API
        question_idx: The index of the question being answered
        
    Returns:
        float: Accuracy score between 0.0 and 1.0
    """
    # Key concepts that should be present in each type of question
    key_concepts = [
        # Question 0: Perfect domain balance
        ["33.33%", "domain", "balance", "equal distribution", "perfect", "symmetry", "transformation"],
        
        # Question 1: Transformation quality improvement
        ["94.77%", "99.65%", "transformation", "quality", "improvement", "coherence", "efficiency"],
        
        # Question 2: Self-stabilizing Tesla resonator
        ["20/540", "tesla", "resonator", "self-stabilizing", "cascade", "oscillation", "dampener"],
        
        # Question 3: EMI resistance increase
        ["470%", "electromagnetic", "interference", "resistance", "increase", "improvement", "protection"],
        
        # Question 4: Buffer zones and isolation
        ["buffer", "zones", "isolation", "energy states", "consecutive 1s", "separation", "stability"],
        
        # Question 5: Domain coupling comparison
        ["coupling", "original", "enhanced", "comparison", "improvement", "mechanism", "transfer"],
        
        # Question 6: Tesla cascade and transformation
        ["cascade", "tesla", "transformation", "pathway", "sequence", "coherence", "resonance"],
        
        # Question 7: Energy efficiency improvement
        ["36.50%", "energy", "efficiency", "improvement", "heat reduction", "16.50%", "optimal"],
        
        # Question 8: Tesla node contributions
        ["tesla", "nodes", "3,6,9", "contribution", "transformation", "quality", "resonance"],
        
        # Question 9: System stability and variance
        ["stability", "variance", "0.000075", "minimal", "reliable", "consistent", "robust"]
    ]
    
    # Check for the presence of each key concept
    concepts_present = sum(1 for concept in key_concepts[question_idx] if concept.lower() in response.lower())
    
    # Calculate accuracy as the proportion of key concepts present
    accuracy = concepts_present / len(key_concepts[question_idx])
    
    return accuracy

def visualize_training_results(results):
    """
    Create visualizations of the training results.
    
    Args:
        results: Dictionary containing training results
        
    Returns:
        dict: Dictionary of plotly figures
    """
    figures = {}
    
    # Create accuracy score visualization
    if results["accuracy_scores"]:
        # Accuracy by question
        accuracy_df = pd.DataFrame({
            "Training Question": [f"Q{i+1}" for i in range(len(results["accuracy_scores"]))],
            "Accuracy Score": results["accuracy_scores"]
        })
        
        fig = px.bar(
            accuracy_df, 
            x="Training Question", 
            y="Accuracy Score",
            title=f"Plasma-Light-Sound Training Accuracy (Avg: {results['average_accuracy']:.2f})",
            color="Accuracy Score",
            color_continuous_scale="Viridis",
            range_y=[0, 1]
        )
        
        fig.update_layout(
            xaxis_title="Training Question",
            yaxis_title="Accuracy Score",
            coloraxis_showscale=True,
            height=500
        )
        
        figures["accuracy_scores"] = fig
        
        # Create concept coverage visualization
        concept_categories = [
            "Domain Balance", 
            "Transformation Quality", 
            "Tesla Resonator",
            "EMI Resistance",
            "Buffer Zones",
            "Domain Coupling",
            "Tesla Cascade",
            "Energy Efficiency",
            "Tesla Node Contributions",
            "System Stability"
        ]
        
        # Calculate concept coverage for each response
        concept_coverage = []
        for i, response in enumerate(results["training_responses"]):
            question_idx = i % len(concept_categories)
            score = calculate_accuracy_score(response, question_idx)
            concept_coverage.append({
                "Concept": concept_categories[question_idx],
                "Coverage": score
            })
        
        concept_df = pd.DataFrame(concept_coverage)
        concept_summary = concept_df.groupby("Concept")["Coverage"].mean().reset_index()
        
        fig = px.bar(
            concept_summary,
            x="Concept",
            y="Coverage",
            title="Concept Coverage in Plasma-Light-Sound Training",
            color="Coverage",
            color_continuous_scale="Viridis",
            range_y=[0, 1]
        )
        
        fig.update_layout(
            xaxis_title="Concept Category",
            yaxis_title="Coverage Score",
            coloraxis_showscale=True,
            height=500,
            xaxis_tickangle=-45
        )
        
        figures["concept_coverage"] = fig
    
    return figures

def save_training_results(results, output_dir="training_data"):
    """
    Save training results to a file.
    
    Args:
        results: Dictionary containing training results
        output_dir: Directory to save results to
        
    Returns:
        str: Path to saved file
    """
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate a filename based on timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"plasma_light_sound_training_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)
    
    # Save the results to the file
    with open(filepath, "w") as f:
        json.dump(results, f, indent=2)
    
    # Update completed iterations tracking file
    completed_iterations_path = os.path.join(output_dir, "completed_iterations.json")
    completed_data = {}
    
    if os.path.exists(completed_iterations_path):
        try:
            with open(completed_iterations_path, "r") as f:
                completed_data = json.load(f)
        except:
            completed_data = {}
    
    if "plasma_light_sound" not in completed_data:
        completed_data["plasma_light_sound"] = []
    
    completed_data["plasma_light_sound"].append({
        "timestamp": timestamp,
        "accuracy": results["average_accuracy"],
        "iterations": len(results["accuracy_scores"])
    })
    
    with open(completed_iterations_path, "w") as f:
        json.dump(completed_data, f, indent=2)
    
    return filepath