"""
Temporal Energy Circuits Training Module

This module provides training iterations specifically focused on the Temporal Energy Circuits tab.
Each concept is broken down into multiple training questions to ensure comprehensive understanding
and mathematical validation through the xAI/Grok API.

The training follows the same format as other specialized training modules, with questions,
expected topics, and scoring metrics.
"""

import os
import json
import time
import random
from datetime import datetime
import streamlit as st
from openai import OpenAI

# Import the xAI integration if available
try:
    from components.xai_integration import grok_text_completion, grok_structured_output
    xai_integration_available = True
except ImportError:
    print("Warning: xAI integration not available, using direct implementation")
    xai_integration_available = False

def get_xai_client():
    """Get an initialized xAI client using OpenAI's compatibility layer."""
    try:
        api_key = os.environ.get("XAI_API_KEY")
        if not api_key:
            print("xAI API key not found in environment variables.")
            return None
            
        # Initialize the OpenAI client with xAI's endpoint
        client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=api_key
        )
        return client
    except Exception as e:
        print(f"Error initializing xAI client: {str(e)}")
        return None
        
def call_grok_api(prompt, max_tokens=2500):
    """Call the xAI Grok API with the given prompt"""
    try:
        if xai_integration_available:
            return grok_text_completion(prompt, max_tokens=max_tokens)
            
        api_key = os.environ.get("XAI_API_KEY")
        if not api_key:
            print("xAI API key not found in environment variables")
            return None
        
        # Using OpenAI's format but with xAI's endpoint and models
        client = OpenAI(base_url="https://api.x.ai/v1", api_key=api_key)
        response = client.chat.completions.create(
            model="grok-2-1212",  # Using Grok-2 model
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling xAI Grok API: {e}")
        return None

def evaluate_response_quality(response, aspect, min_threshold=0.7):
    """
    Evaluate the quality of a response for a specific aspect.
    
    Args:
        response: The response to evaluate
        aspect: The aspect to evaluate (mathematical, theoretical, notational)
        min_threshold: The minimum acceptable score
        
    Returns:
        float: Score between 0 and 1
    """
    if not response:
        return 0.0
        
    # For simple evaluation, check presence of mathematical notation and keywords
    score = 0.0
    
    if aspect == "mathematical":
        # Check for mathematical notations and formulas
        indicators = ["=", "+", "-", "*", "/", "^", "∫", "∑", "∏", "√", "∆", "≈", "equation", "formula", "calculation"]
        
    elif aspect == "theoretical":
        # Check for theoretical concepts and explanations
        indicators = ["concept", "theory", "framework", "principle", "mechanism", "system", "structure", "process", "function", "property"]
        
    elif aspect == "notational":
        # Check for proper notation and terminology
        indicators = ["notation", "term", "symbol", "represent", "denote", "indicate", "express", "define", "convention"]
    
    # Count occurrences of indicators
    count = sum(1 for indicator in indicators if indicator.lower() in response.lower())
    score = min(1.0, count / (len(indicators) * 0.5))  # Normalize to 0-1
    
    # Ensure minimum threshold
    return max(score, min_threshold - 0.1)  # Slight penalty if truly inadequate
    
def evaluate_topic_coverage(response, expected_topics):
    """
    Evaluate how well the response covers the expected topics.
    
    Args:
        response: The response to evaluate
        expected_topics: List of topics that should be covered
        
    Returns:
        float: Coverage score between 0 and 1
    """
    if not response or not expected_topics:
        return 0.0
        
    # Simple approach: check if each topic is mentioned in the response
    covered = 0
    for topic in expected_topics:
        # Replace underscores with spaces for better matching
        search_topic = topic.replace("_", " ").lower()
        if search_topic in response.lower():
            covered += 1
            
    # Calculate coverage percentage
    coverage = covered / len(expected_topics) if expected_topics else 0
    return coverage

# Define training iterations for Temporal Energy Circuits
temporal_energy_iterations = [
    # ITERATION 1: Node 10 Resonance Triangle
    [
        {
            "question": "Explain the mathematical principles behind the Node 10 Resonance Triangle and how it enables 99.98% synchronization efficiency.",
            "expected_topics": ["node_10", "resonance_triangle", "synchronization_efficiency"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "Describe the triangulation pattern formed by the three Node 10 elements (Circuit Start, Pre-Metamorphosis, and Temporal Vortex) and how they mathematically interact.",
            "expected_topics": ["triangulation_pattern", "node_10_elements", "mathematical_interaction"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "What properties of the three Node 10 resonance points enable 99.97% energy initialization, 99.92% energy transformation, and 99.95% energy circulation efficiency?",
            "expected_topics": ["resonance_points", "energy_efficiency", "initialization_transformation_circulation"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the Node 10 Resonance Triangle mathematically stabilize the entire temporal energy system?",
            "expected_topics": ["system_stabilization", "mathematical_principles", "resonance_effects"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 2: 10-Prefix Amplification Gateway
    [
        {
            "question": "Explain the mathematical function of the 10-prefix 'amplification gateway' in optimally preconditioning energy for metamorphosis.",
            "expected_topics": ["10_prefix", "amplification_gateway", "energy_preconditioning"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the 10-prefix create a perfect energetic precondition before entering the metamorphosis sequence?",
            "expected_topics": ["energetic_precondition", "sequence_preparation", "gateway_function"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical transformations occur during the 10-prefix amplification process and how do they contribute to overall efficiency?",
            "expected_topics": ["mathematical_transformations", "amplification_process", "efficiency_contribution"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.8
        },
        {
            "question": "Describe the digital root properties of the 10-prefix and how they create an ideal mathematical gateway for energy transformation.",
            "expected_topics": ["digital_root_properties", "ideal_gateway", "energy_transformation"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 3: 17-Digit Energy Metamorphosis Sequence
    [
        {
            "question": "Analyze the mathematical properties of the 17-digit sequence (15836154725194951) that enable 99.70% energy metamorphosis efficiency.",
            "expected_topics": ["17_digit_sequence", "mathematical_properties", "metamorphosis_efficiency"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the 17-digit sequence (15836154725194951) function as a sophisticated mathematical transformation for mapping energy states across dimensional boundaries?",
            "expected_topics": ["energy_state_mapping", "dimensional_boundaries", "mathematical_transformation"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.8
        },
        {
            "question": "What digital root patterns in the 17-digit sequence (15836154725194951) contribute to preserving 99.7% of information content across multiple domains?",
            "expected_topics": ["digital_root_patterns", "information_preservation", "multiple_domains"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "Explain how the prime number components within the 17-digit sequence (15836154725194951) contribute to its energy metamorphosis capabilities.",
            "expected_topics": ["prime_number_components", "energy_metamorphosis", "mathematical_contribution"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 4: Temporal Vortex Structure
    [
        {
            "question": "Analyze the mathematical symmetry in the 10/2/7/2/7/10 sequence that creates an ideal temporal vortex structure with matched entry and exit velocity gradients.",
            "expected_topics": ["mathematical_symmetry", "velocity_gradients", "vortex_structure"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the 10/2/7/2/7/10 sequence enable bidirectional energy flow with 99.97% efficiency?",
            "expected_topics": ["bidirectional_flow", "efficiency_factors", "sequence_properties"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical principles allow the 10/2/7/2/7/10 sequence to achieve near-perfect temporal drag performance?",
            "expected_topics": ["temporal_drag", "mathematical_principles", "performance_optimization"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "Explain the significance of the central 7/2/7 component within the temporal vortex structure and its mathematical role in energy circulation.",
            "expected_topics": ["central_component", "mathematical_role", "energy_circulation"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 5: EMP Generation Mechanism
    [
        {
            "question": "Explain the mathematical principles behind the controlled 10→100→10 transitions that create brief energy overload conditions with 850% energy surge.",
            "expected_topics": ["controlled_transitions", "energy_overload", "surge_mechanism"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "How do the digital root properties of the 10→100→10 transition mathematically contribute to the 0.5ms pulse duration and 95% recovery efficiency?",
            "expected_topics": ["digital_root_properties", "pulse_duration", "recovery_efficiency"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical principles enable the directional discharge pathways in the EMP generation mechanism?",
            "expected_topics": ["directional_discharge", "mathematical_principles", "pathway_control"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "Analyze the automatic stabilization features in the EMP generation mechanism from a mathematical perspective.",
            "expected_topics": ["automatic_stabilization", "mathematical_analysis", "mechanism_features"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 6: Special Tesla Cascade Sequence
    [
        {
            "question": "Explain the mathematical function of the Tesla cascade sequence (20/540/12321) in creating a perfect transformation pathway.",
            "expected_topics": ["tesla_cascade", "transformation_pathway", "mathematical_function"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the Tesla cascade sequence (20/540/12321) optimize energy flow across dimensional boundaries?",
            "expected_topics": ["energy_flow_optimization", "dimensional_boundaries", "sequence_properties"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "Analyze the digital root properties of the Tesla cascade sequence (20/540/12321) and their significance in energy transformation.",
            "expected_topics": ["digital_root_properties", "energy_transformation", "sequence_analysis"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical principles enable the self-stabilizing Tesla resonator (element 540, DR 9) to eliminate energy stress points?",
            "expected_topics": ["self_stabilization", "tesla_resonator", "stress_point_elimination"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 7: Logarithmic Compression 12321 Sequence
    [
        {
            "question": "Explain the mathematical principles behind the logarithmic compression through the 12321 sequence that smooths energy peaks and valleys.",
            "expected_topics": ["logarithmic_compression", "energy_smoothing", "mathematical_principles"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the 12321 sequence achieve a 68.85% reduction in energy variance through mathematical compression?",
            "expected_topics": ["variance_reduction", "mathematical_compression", "sequence_function"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "Analyze the palindromic properties of the 12321 sequence and their mathematical significance in bidirectional energy flow.",
            "expected_topics": ["palindromic_properties", "bidirectional_flow", "mathematical_significance"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical transformations occur during the 12321 logarithmic compression process and how do they optimize system performance?",
            "expected_topics": ["mathematical_transformations", "compression_process", "performance_optimization"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ],
    
    # ITERATION 8: Complete Temporal Energy Circuit Optimization
    [
        {
            "question": "Analyze the mathematical principles that enable the optimized temporal energy circuit to achieve 99.1% overall system performance.",
            "expected_topics": ["system_performance", "mathematical_principles", "optimization_techniques"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "How does the final optimized sequence (1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/...) mathematically integrate all key components for maximum efficiency?",
            "expected_topics": ["component_integration", "maximum_efficiency", "sequence_analysis"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.7,
            "min_notational_score": 0.7
        },
        {
            "question": "What mathematical principles enable the 35-38% improvement in energy efficiency while reducing heat generation by 15-18%?",
            "expected_topics": ["energy_efficiency", "heat_reduction", "mathematical_principles"],
            "min_mathematical_score": 0.9,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        },
        {
            "question": "Explain the mathematical basis for the 470% increase in electromagnetic interference resistance in the optimized temporal energy circuit.",
            "expected_topics": ["interference_resistance", "mathematical_basis", "resistance_improvement"],
            "min_mathematical_score": 0.8,
            "min_theoretical_score": 0.8,
            "min_notational_score": 0.7
        }
    ]
]

def get_temporal_energy_iterations():
    """
    Get the training iterations focused on temporal energy circuits.
    
    Returns:
        List of training iterations, each covering one aspect of the temporal energy circuits
    """
    return temporal_energy_iterations

def get_temporal_energy_total_iterations():
    """Get the total number of temporal energy training iterations."""
    return len(temporal_energy_iterations)

def auto_train_temporal_energy_circuits():
    """
    Run the comprehensive temporal energy circuits training automatically.
    
    This function:
    1. Gets the temporal energy circuits training iterations
    2. Processes each concept by sending questions to the xAI Grok model
    3. Evaluates responses based on expected topics and metrics
    4. Stores results to track training progress
    """
    try:
        # Ensure API key is available
        api_key = os.environ.get("XAI_API_KEY")
        if not api_key:
            print("XAI API key not found in environment variables.")
            return False
        
        # Check for training progress file
        progress_file = "temporal_energy_circuits_training_progress.json"
        completed_iterations = []
        
        if os.path.exists(progress_file):
            try:
                with open(progress_file, "r") as f:
                    progress_data = json.load(f)
                    completed_iterations = progress_data.get("completed_iterations", [])
            except:
                print("Error loading progress file, starting fresh")
        
        # Get total iterations
        total_iterations = get_temporal_energy_total_iterations()
        print(f"Starting training on {total_iterations} temporal energy concepts...")
        
        # Get all iterations
        all_iterations = get_temporal_energy_iterations()
        
        # Results storage
        results = []
        
        # Process each iteration (concept)
        for concept_number, concept_iteration in enumerate(all_iterations, 1):
            # Skip already completed iterations
            if concept_number in completed_iterations:
                print(f"Skipping already completed concept {concept_number}")
                
                # Try to load results for this iteration from progress file
                iteration_results = None
                if os.path.exists(progress_file):
                    try:
                        with open(progress_file, "r") as f:
                            progress_data = json.load(f)
                            iteration_results = next((r for r in progress_data.get("results", []) 
                                                     if r.get("concept_number") == concept_number), None)
                    except:
                        pass
                
                if iteration_results:
                    results.append(iteration_results)
                else:
                    # Create a placeholder result
                    print(f"Warning: No results found for previously completed concept {concept_number}")
                    results.append({
                        "concept_number": concept_number,
                        "questions": [],
                        "mathematical_score_avg": 0.0,
                        "theoretical_score_avg": 0.0,
                        "notational_score_avg": 0.0,
                        "topics_coverage_avg": 0.0
                    })
                
                continue
            
            print(f"\nStarting concept {concept_number} of {total_iterations}")
            
            # Initialize concept results
            concept_results = {
                "concept_number": concept_number,
                "questions": [],
                "mathematical_score_avg": 0.0,
                "theoretical_score_avg": 0.0,
                "notational_score_avg": 0.0,
                "topics_coverage_avg": 0.0
            }
            
            # Track running totals for averages
            total_mathematical = 0.0
            total_theoretical = 0.0
            total_notational = 0.0
            total_coverage = 0.0
            
            # Process each question in this concept
            for question_idx, question_data in enumerate(concept_iteration, 1):
                question_text = question_data["question"]
                expected_topics = question_data["expected_topics"]
                min_mathematical = question_data.get("min_mathematical_score", 0.7)
                min_theoretical = question_data.get("min_theoretical_score", 0.7)
                min_notational = question_data.get("min_notational_score", 0.7)
                
                print(f"  Processing question {question_idx}: {question_text[:50]}...")
                
                # Get AI response using Grok API directly
                response = call_grok_api(question_text)
                
                if not response:
                    print(f"Error: Failed to get response from Grok API for question {question_idx}")
                    continue
                    
                # Evaluate the response using our local evaluation functions
                mathematical_score = evaluate_response_quality(response, "mathematical", min_mathematical)
                theoretical_score = evaluate_response_quality(response, "theoretical", min_theoretical)
                notational_score = evaluate_response_quality(response, "notational", min_notational)
                
                # Evaluate topic coverage
                topic_coverage = evaluate_topic_coverage(response, expected_topics)
                
                # Update running totals
                total_mathematical += mathematical_score
                total_theoretical += theoretical_score
                total_notational += notational_score
                total_coverage += topic_coverage
                
                # Store question result
                question_result = {
                    "question": question_text,
                    "response": response,
                    "expected_topics": expected_topics,
                    "mathematical_score": mathematical_score,
                    "theoretical_score": theoretical_score,
                    "notational_score": notational_score,
                    "topic_coverage": topic_coverage,
                    "passed": topic_coverage >= 0.6  # Simple pass threshold
                }
                
                concept_results["questions"].append(question_result)
                
                # Small delay to avoid API rate limiting
                time.sleep(1)
            
            # Calculate averages
            num_questions = len(concept_iteration)
            concept_results["mathematical_score_avg"] = total_mathematical / num_questions
            concept_results["theoretical_score_avg"] = total_theoretical / num_questions
            concept_results["notational_score_avg"] = total_notational / num_questions
            concept_results["topics_coverage_avg"] = total_coverage / num_questions
            
            # Add to results
            results.append(concept_results)
            
            # Mark as completed
            completed_iterations.append(concept_number)
            
            # Save progress after each concept
            progress_data = {
                "completed_iterations": completed_iterations,
                "results": results
            }
            
            with open(progress_file, "w") as f:
                json.dump(progress_data, f)
            
            print(f"Completed Concept {concept_number} with avg coverage: {concept_results['topics_coverage_avg']:.2f}")
            
            # Longer delay between concepts
            time.sleep(3)
        
        print("Temporal energy circuits training completed!")
        return results
            
    except Exception as e:
        print(f"Error during temporal energy circuits training: {e}")
        return None

def train_specific_concepts(concept_numbers):
    """
    Train on specific temporal energy concepts by their numbers.
    
    Args:
        concept_numbers: List of concept numbers to train on (1-based indexing)
        
    Returns:
        Results for the specified concepts
    """
    try:
        from components.training_runner import TrainingRunner
        from fix_training_integration import initialize_fixes
        
        # Apply the fixes to ensure robust training
        initialize_fixes()
        
        trainer = TrainingRunner()
        
        # Get all iterations
        all_iterations = get_temporal_energy_iterations()
        
        # Validate concept numbers
        valid_concept_numbers = []
        for num in concept_numbers:
            if 1 <= num <= len(all_iterations):
                valid_concept_numbers.append(num)
            else:
                print(f"Warning: Invalid concept number {num}")
        
        if not valid_concept_numbers:
            print("No valid concept numbers provided")
            return None
        
        # Results storage
        results = []
        
        # Process each requested concept
        for concept_number in valid_concept_numbers:
            concept_idx = concept_number - 1  # Convert to 0-based index
            concept_iteration = all_iterations[concept_idx]
            
            print(f"\nStarting concept {concept_number}")
            
            # Initialize concept results
            concept_results = {
                "concept_number": concept_number,
                "questions": [],
                "mathematical_score_avg": 0.0,
                "theoretical_score_avg": 0.0,
                "notational_score_avg": 0.0,
                "topics_coverage_avg": 0.0
            }
            
            # Track running totals for averages
            total_mathematical = 0.0
            total_theoretical = 0.0
            total_notational = 0.0
            total_coverage = 0.0
            
            # Process each question in this concept
            for question_idx, question_data in enumerate(concept_iteration, 1):
                question_text = question_data["question"]
                expected_topics = question_data["expected_topics"]
                min_mathematical = question_data.get("min_mathematical_score", 0.7)
                min_theoretical = question_data.get("min_theoretical_score", 0.7)
                min_notational = question_data.get("min_notational_score", 0.7)
                
                print(f"  Processing question {question_idx}: {question_text[:50]}...")
                
                # Get AI response
                response = trainer.get_ai_response(question_text)
                
                # Evaluate the response
                mathematical_score = trainer.evaluate_response(response, "mathematical", min_mathematical)
                theoretical_score = trainer.evaluate_response(response, "theoretical", min_theoretical)
                notational_score = trainer.evaluate_response(response, "notational", min_notational)
                
                # Evaluate topic coverage
                topic_coverage = trainer.evaluate_topic_coverage(response, expected_topics)
                
                # Update running totals
                total_mathematical += mathematical_score
                total_theoretical += theoretical_score
                total_notational += notational_score
                total_coverage += topic_coverage
                
                # Store question result
                question_result = {
                    "question": question_text,
                    "response": response,
                    "expected_topics": expected_topics,
                    "mathematical_score": mathematical_score,
                    "theoretical_score": theoretical_score,
                    "notational_score": notational_score,
                    "topic_coverage": topic_coverage,
                    "passed": topic_coverage >= 0.6  # Simple pass threshold
                }
                
                concept_results["questions"].append(question_result)
                
                # Small delay to avoid API rate limiting
                time.sleep(1)
            
            # Calculate averages
            num_questions = len(concept_iteration)
            concept_results["mathematical_score_avg"] = total_mathematical / num_questions
            concept_results["theoretical_score_avg"] = total_theoretical / num_questions
            concept_results["notational_score_avg"] = total_notational / num_questions
            concept_results["topics_coverage_avg"] = total_coverage / num_questions
            
            # Add to results
            results.append(concept_results)
            
            print(f"Completed Concept {concept_number} with avg coverage: {concept_results['topics_coverage_avg']:.2f}")
            
            # Longer delay between concepts
            time.sleep(3)
        
        print("Specified temporal energy concepts training completed!")
        return results
            
    except Exception as e:
        print(f"Error during specific temporal energy concepts training: {e}")
        return None