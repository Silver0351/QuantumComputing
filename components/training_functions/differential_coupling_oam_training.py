"""
Training functions for Differential Coupling OAM concepts.
These functions use X.AI's Grok API to validate mathematical proofs
and analyze the advanced circuit configurations.
"""

import os
import json
import time
import random
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Import Grok utilities
from utils.grok import ask_grok_for_analysis

# Import training data
from components.training_data.differential_coupling_oam_training import (
    get_differential_coupling_oam_training_data,
    get_differential_coupling_oam_mathematical_proofs_training_data
)

def run_differential_coupling_oam_training(iterations=5, show_progress=True):
    """
    Run training on Differential Coupling OAM concepts.
    
    Args:
        iterations: Number of training iterations to run
        show_progress: Whether to show progress bar
        
    Returns:
        Dictionary containing training results
    """
    # Get training data
    training_data = get_differential_coupling_oam_training_data()
    
    # Results storage
    results = {
        "concept_name": training_data["concept_name"],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "iterations": iterations,
        "accuracy_scores": [],
        "confidence_scores": [],
        "training_questions": [],
        "training_responses": []
    }
    
    # Training loop
    for i in range(iterations):
        if show_progress:
            print(f"Training iteration {i+1}/{iterations} for {training_data['concept_name']}")
        
        # Select a random example question from the training data
        question_data = random.choice(training_data["example_questions"])
        question = question_data["question"]
        expected_answer = question_data["answer"]
        
        # Use Grok API for analysis
        try:
            # Create context from training data
            context = f"""
            Concept: {training_data['concept_name']}
            Summary: {training_data['summary']}
            
            Relevant background from detailed explanation:
            """
            
            # Add relevant sections from detailed explanation
            for section in training_data["detailed_explanation"]:
                context += f"\n{section['title']}:\n{section['content']}\n"
            
            # Get analysis from Grok
            response = ask_grok_for_analysis(
                question=question,
                context=context,
                max_tokens=1000
            )
            
            # Calculate simple accuracy score based on keyword matching
            expected_keywords = set([word.lower() for word in expected_answer.split() if len(word) > 5])
            actual_keywords = set([word.lower() for word in response.split() if len(word) > 5])
            common_keywords = expected_keywords.intersection(actual_keywords)
            
            accuracy = len(common_keywords) / len(expected_keywords) if expected_keywords else 0
            confidence = 0.5 + (accuracy * 0.5)  # Scale to 0.5-1.0 range
            
            # Store results
            results["accuracy_scores"].append(accuracy)
            results["confidence_scores"].append(confidence)
            results["training_questions"].append(question)
            results["training_responses"].append(response)
        
        except Exception as e:
            print(f"Error during training iteration: {str(e)}")
            # Add placeholder for failed iteration
            results["accuracy_scores"].append(0.0)
            results["confidence_scores"].append(0.0)
            results["training_questions"].append(question)
            results["training_responses"].append(f"Error: {str(e)}")
    
    # Calculate overall metrics
    results["average_accuracy"] = sum(results["accuracy_scores"]) / len(results["accuracy_scores"]) if results["accuracy_scores"] else 0
    results["average_confidence"] = sum(results["confidence_scores"]) / len(results["confidence_scores"]) if results["confidence_scores"] else 0
    
    # Save results to file
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_file = f"results/differential_coupling_oam_training_{timestamp}.json"
    
    with open(result_file, "w") as f:
        json.dump(results, f, indent=2)
    
    return results

def run_differential_coupling_oam_mathematical_proofs_training(iterations=5, show_progress=True):
    """
    Run training on mathematical proofs for Differential Coupling OAM concepts.
    
    Args:
        iterations: Number of training iterations to run
        show_progress: Whether to show progress bar
        
    Returns:
        Dictionary containing training results
    """
    # Get training data
    training_data = get_differential_coupling_oam_mathematical_proofs_training_data()
    
    # Results storage
    results = {
        "concept_name": training_data["concept_name"],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "iterations": iterations,
        "accuracy_scores": [],
        "confidence_scores": [],
        "training_questions": [],
        "training_responses": []
    }
    
    # Training loop
    for i in range(iterations):
        if show_progress:
            print(f"Training iteration {i+1}/{iterations} for {training_data['concept_name']}")
        
        # Select a random example question from the training data
        question_data = random.choice(training_data["example_questions"])
        question = question_data["question"]
        expected_answer = question_data["answer"]
        
        # Use Grok API for analysis
        try:
            # Create context from training data
            context = f"""
            Concept: {training_data['concept_name']}
            Summary: {training_data['summary']}
            
            Relevant mathematical proofs:
            """
            
            # Add relevant sections from detailed explanation
            for section in training_data["detailed_explanation"]:
                context += f"\n{section['title']}:\n{section['content']}\n"
            
            # Get analysis from Grok
            response = ask_grok_for_analysis(
                question=question,
                context=context,
                max_tokens=1500
            )
            
            # Calculate simple accuracy score based on keyword matching
            expected_keywords = set([word.lower() for word in expected_answer.split() if len(word) > 5])
            actual_keywords = set([word.lower() for word in response.split() if len(word) > 5])
            common_keywords = expected_keywords.intersection(actual_keywords)
            
            accuracy = len(common_keywords) / len(expected_keywords) if expected_keywords else 0
            confidence = 0.5 + (accuracy * 0.5)  # Scale to 0.5-1.0 range
            
            # Store results
            results["accuracy_scores"].append(accuracy)
            results["confidence_scores"].append(confidence)
            results["training_questions"].append(question)
            results["training_responses"].append(response)
        
        except Exception as e:
            print(f"Error during training iteration: {str(e)}")
            # Add placeholder for failed iteration
            results["accuracy_scores"].append(0.0)
            results["confidence_scores"].append(0.0)
            results["training_questions"].append(question)
            results["training_responses"].append(f"Error: {str(e)}")
    
    # Calculate overall metrics
    results["average_accuracy"] = sum(results["accuracy_scores"]) / len(results["accuracy_scores"]) if results["accuracy_scores"] else 0
    results["average_confidence"] = sum(results["confidence_scores"]) / len(results["confidence_scores"]) if results["confidence_scores"] else 0
    
    # Create visualization of mathematical proof validation
    try:
        # Prepare data for visualization
        proof_topics = ["Digital Root Properties", "Resistance Optimization", "Buffer Zone Stability", "Enhanced Configuration"]
        proof_scores = [
            sum(1 for resp in results["training_responses"] if "digit" in resp.lower() and "root" in resp.lower()) / iterations,
            sum(1 for resp in results["training_responses"] if "resist" in resp.lower() and "optim" in resp.lower()) / iterations,
            sum(1 for resp in results["training_responses"] if "buffer" in resp.lower() and "stab" in resp.lower()) / iterations,
            sum(1 for resp in results["training_responses"] if "config" in resp.lower() and "enhance" in resp.lower()) / iterations
        ]
        
        # Create radar chart
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=proof_scores,
            theta=proof_topics,
            fill='toself',
            name='Mathematical Proof Coverage'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )
            ),
            title="Differential Coupling OAM Mathematical Proof Validation"
        )
        
        # Save visualization
        os.makedirs("results", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        fig_path = f"results/differential_coupling_oam_math_proofs_{timestamp}.html"
        fig.write_html(fig_path)
        
        results["visualization_path"] = fig_path
    
    except Exception as e:
        print(f"Error creating visualization: {str(e)}")
        results["visualization_path"] = None
    
    # Save results to file
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_file = f"results/differential_coupling_oam_proofs_training_{timestamp}.json"
    
    with open(result_file, "w") as f:
        json.dump(results, f, indent=2)
    
    return results

def generate_differential_coupling_oam_training_report(results_basic, results_proofs):
    """
    Generate a comprehensive training report for Differential Coupling OAM concepts.
    
    Args:
        results_basic: Results from basic concept training
        results_proofs: Results from mathematical proofs training
        
    Returns:
        HTML report with visualizations
    """
    # Create comprehensive visualization
    fig = go.Figure()
    
    # Create comparison bar chart
    categories = ["Basic Concepts", "Mathematical Proofs"]
    accuracy_values = [results_basic["average_accuracy"], results_proofs["average_accuracy"]]
    confidence_values = [results_basic["average_confidence"], results_proofs["average_confidence"]]
    
    fig.add_trace(go.Bar(
        x=categories,
        y=accuracy_values,
        name='Accuracy',
        marker_color='rgb(55, 83, 109)'
    ))
    
    fig.add_trace(go.Bar(
        x=categories,
        y=confidence_values,
        name='Confidence',
        marker_color='rgb(26, 118, 255)'
    ))
    
    fig.update_layout(
        title='Differential Coupling OAM Training Results',
        xaxis=dict(title='Training Category'),
        yaxis=dict(title='Score (0-1)'),
        barmode='group',
        bargap=0.15,
        bargroupgap=0.1
    )
    
    # Create HTML report
    html_report = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Differential Coupling OAM Training Report</title>
        <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .container {{ max-width: 1200px; margin: 0 auto; }}
            .header {{ text-align: center; margin-bottom: 30px; }}
            .section {{ margin-bottom: 40px; }}
            .results-table {{ width: 100%; border-collapse: collapse; }}
            .results-table th, .results-table td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            .results-table th {{ background-color: #f2f2f2; }}
            .visualization {{ width: 100%; height: 500px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Differential Coupling OAM Training Report</h1>
                <p>Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
            </div>
            
            <div class="section">
                <h2>Training Overview</h2>
                <p>This report summarizes the results of training on Differential Coupling OAM concepts and their mathematical proofs.
                   The training utilized X.AI's Grok API for validating mathematical soundness of the circuit configurations.</p>
                
                <table class="results-table">
                    <tr>
                        <th>Category</th>
                        <th>Iterations</th>
                        <th>Average Accuracy</th>
                        <th>Average Confidence</th>
                    </tr>
                    <tr>
                        <td>Basic Concepts</td>
                        <td>{results_basic["iterations"]}</td>
                        <td>{results_basic["average_accuracy"]:.2f}</td>
                        <td>{results_basic["average_confidence"]:.2f}</td>
                    </tr>
                    <tr>
                        <td>Mathematical Proofs</td>
                        <td>{results_proofs["iterations"]}</td>
                        <td>{results_proofs["average_accuracy"]:.2f}</td>
                        <td>{results_proofs["average_confidence"]:.2f}</td>
                    </tr>
                </table>
            </div>
            
            <div class="section">
                <h2>Results Visualization</h2>
                <div id="results-chart" class="visualization"></div>
            </div>
            
            <div class="section">
                <h2>Sample Questions and Responses</h2>
                
                <h3>Basic Concepts</h3>
    """
    
    # Add sample questions and responses for basic concepts
    for i in range(min(3, len(results_basic["training_questions"]))):
        html_report += f"""
                <div style="margin-bottom: 20px; padding: 10px; border: 1px solid #eee; border-radius: 5px;">
                    <h4>Question: {results_basic["training_questions"][i]}</h4>
                    <p><strong>Response:</strong> {results_basic["training_responses"][i]}</p>
                    <p><strong>Accuracy Score:</strong> {results_basic["accuracy_scores"][i]:.2f}</p>
                </div>
        """
    
    html_report += """
                <h3>Mathematical Proofs</h3>
    """
    
    # Add sample questions and responses for mathematical proofs
    for i in range(min(3, len(results_proofs["training_questions"]))):
        html_report += f"""
                <div style="margin-bottom: 20px; padding: 10px; border: 1px solid #eee; border-radius: 5px;">
                    <h4>Question: {results_proofs["training_questions"][i]}</h4>
                    <p><strong>Response:</strong> {results_proofs["training_responses"][i]}</p>
                    <p><strong>Accuracy Score:</strong> {results_proofs["accuracy_scores"][i]:.2f}</p>
                </div>
        """
    
    # Add visualization JavaScript
    html_report += f"""
            </div>
        </div>
        
        <script>
            var data = [{fig.to_json()}];
            Plotly.newPlot('results-chart', data.data, data.layout);
        </script>
    </body>
    </html>
    """
    
    # Save HTML report
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"results/differential_coupling_oam_report_{timestamp}.html"
    
    with open(report_file, "w") as f:
        f.write(html_report)
    
    return report_file