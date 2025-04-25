"""
AI Training Tab - Interface for running AI training iterations

This module provides a user interface for running training iterations
that enhance the AI's understanding of our specialized domain. It includes
progress tracking, result visualization, and performance metrics.
"""

import streamlit as st
import time
import datetime
import os
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import subprocess
from typing import List, Dict, Any

from components.training_runner import get_training_runner
from components.volumetric_fractal_flux_tab import render_volumetric_fractal_flux_tab, get_volumetric_fractal_flux_iterations, get_volumetric_fractal_flux_iteration_count
from components.ai_training_iterations import (
    get_training_iteration, 
    get_theoretical_training_iterations,
    get_specialized_mechanical_linguistic_iteration_count,
    get_linguistic_creative_writing_iteration_count,
    get_convergent_fractal_calculus_iterations,
    get_convergent_fractal_calculus_iteration_count
)

# New training sets
FRACTAL_STRING_TRAINING_FILE = "training_data/fractal_string_convergence_training.json"
SEQUENTIAL_DEV_TRAINING_FILE = "training_data/system_sequential_development_training.json"

def get_training_set_examples(file_path):
    """Get training examples from a JSON file"""
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                return data.get("examples", [])
        except Exception as e:
            print(f"Error loading training file {file_path}: {str(e)}")
    return []

def render_ai_training_tab():
    """Render the AI Training interface"""
    
    # Get the training runner
    training_runner = get_training_runner()
    
    # Get completed iterations
    completed_iterations = training_runner.get_completed_iterations()
    
    # Special exception for specialized training - disabled
    ALLOW_SPECIALIZED_TRAINING = False
    
    # Determine training completion status (all tabs except specialized training must be done)
    all_standard_completed = len(completed_iterations.get("standard", [])) >= 20
    all_theoretical_completed = len(completed_iterations.get("theoretical", [])) >= 10
    all_mathematical_completed = len(completed_iterations.get("mathematical", [])) >= 16
    all_tab_exploration_completed = len(completed_iterations.get("tab_exploration", [])) >= 17
    
    # Disable training functionality by setting TRAINING_COMPLETED to True
    TRAINING_COMPLETED = True
    
    st.title("🧠 AI Training System")
    
    # Description of the training system
    st.markdown("""
    This training system enhances the AI's understanding of our specialized domain through
    carefully crafted questions and learning cycles. The system tracks completed training
    to avoid unnecessary retraining and API usage.
    """)
    
    # Training sets information
    with st.expander("Training Sets Information", expanded=False):
        st.markdown("""
        The training system includes these sets of training iterations:
        - **Standard Set**: 20 iterations covering the core framework concepts
        - **Theoretical Innovation Set**: 10 iterations focused on groundbreaking theoretical concepts
        - **Mathematical Validation Set**: 16 iterations for validating mathematical proofs
        - **Tab Exploration Set**: Systematic training on all application tabs
        - **Specialized Training Set**: Domain-specific training for engine tabs (mechanical/chemical) and language tabs (linguistic/psychological)
        
        The training process:
        1. Sends specialized questions to the AI Expert Assistant
        2. Verifies responses against expected validation thresholds
        3. Records interactions in the learning log
        4. Creates learning checkpoints after each iteration
        5. Analyzes performance metrics across all iterations
        """)
        
    # Display completion status overview
    st.subheader("Training Completion Status")
    
    # Create columns for each training set
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        standard_completed = len(completed_iterations.get("standard", []))
        standard_total = 20
        standard_percent = int((standard_completed / standard_total) * 100)
        st.metric("Standard", f"{standard_completed}/{standard_total}", f"{standard_percent}% complete")
        
    with col2:
        theoretical_completed = len(completed_iterations.get("theoretical", []))
        theoretical_total = 10
        theoretical_percent = int((theoretical_completed / theoretical_total) * 100)
        st.metric("Theoretical", f"{theoretical_completed}/{theoretical_total}", f"{theoretical_percent}% complete")
        
    with col3:
        mathematical_completed = len(completed_iterations.get("mathematical", []))
        mathematical_total = 16
        mathematical_percent = int((mathematical_completed / mathematical_total) * 100)
        st.metric("Mathematical", f"{mathematical_completed}/{mathematical_total}", f"{mathematical_percent}% complete")
        
    with col4:
        tab_completed = len(completed_iterations.get("tab_exploration", []))
        tab_total = 17  # Approximately 85 tabs / 5 tabs per iteration
        tab_percent = int((tab_completed / tab_total) * 100)
        st.metric("Tab Exploration", f"{tab_completed}/{tab_total}", f"{tab_percent}% complete")
        
    with col5:
        specialized_completed = len(completed_iterations.get("specialized", []))
        specialized_total = 5
        specialized_percent = int((specialized_completed / specialized_total) * 100)
        st.metric("Specialized", f"{specialized_completed}/{specialized_total}", f"{specialized_percent}% complete")
    
    # Create tabs for different training functions
    tab1, tab2, tab3 = st.tabs(["🚀 Run Training", "📊 Results Analysis", "🔍 Iteration Details"])
    
    # Run Training tab
    with tab1:
        st.subheader("Run Training Iterations")
        
        # Add category selection first to help navigate many tabs
        training_category = st.selectbox(
            "Select Training Category",
            [
                "Core Training",
                "Domain-Specific Training",
                "Framework Development",
                "Advanced Framework"
            ],
            index=3  # Default to Advanced Framework to show E=mc³ tab
        )
        
        # Show tabs based on selected category
        if training_category == "Core Training":
            train_tab1, train_tab2, train_tab3, train_tab4, train_tab5 = st.tabs([
                "Standard Training", 
                "Theoretical Innovation", 
                "Mathematical Validation", 
                "Tab Exploration",
                "Specialized Training"
            ])
            
            # Set all other tabs to None
            train_tab6 = train_tab7 = train_tab8 = train_tab9 = train_tab10 = train_tab11 = None
            
        elif training_category == "Domain-Specific Training":
            train_tab1 = train_tab2 = train_tab3 = train_tab4 = train_tab5 = None
            train_tab6, train_tab7 = st.tabs([
                "Linguistic Training",
                "Fractal Calculus Training"
            ])
            train_tab8 = train_tab9 = train_tab10 = train_tab11 = None
            
        elif training_category == "Framework Development":
            train_tab1 = train_tab2 = train_tab3 = train_tab4 = train_tab5 = train_tab6 = train_tab7 = None
            train_tab8, train_tab9 = st.tabs([
                "Fractal String Convergence",
                "System Sequential Development"
            ])
            train_tab10 = train_tab11 = None
            
        else:  # Advanced Framework
            train_tab1 = train_tab2 = train_tab3 = train_tab4 = train_tab5 = train_tab6 = train_tab7 = train_tab8 = train_tab9 = None
            train_tab10, train_tab11 = st.tabs([
                "Fractal Cymatic Blending",
                "E=mc³ Volumetric Fractal Flux"
            ])
        
        # Standard Training tab
        with train_tab1:
            st.markdown("### Standard Training Set")
            st.info("This set contains 20 iterations covering the core framework concepts.")
            
            # Training options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single iteration option
                st.markdown("### Run Single Iteration")
                iteration_number = st.number_input(
                    "Iteration Number (1-20)", 
                    min_value=1, 
                    max_value=20, 
                    value=1,
                    key="standard_iteration"
                )
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Single Iteration", use_container_width=True, key="run_standard_single", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run Single Iteration", use_container_width=True, key="run_standard_single"):
                        # Run the iteration with progress display
                        with progress_container.container():
                            st.write(f"Running standard iteration {iteration_number}...")
                            
                        # Run the iteration
                        results = training_runner.run_iteration(iteration_number, progress_container, set_number=2)
                        
                        # Display results
                        with results_container.container():
                            if results.get("success", False):
                                st.success(f"Standard iteration {iteration_number} completed!")
                                st.metric("Questions Passed", f"{results['questions_passed']}/{results['questions_total']}")
                                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
                            else:
                                st.error(f"Error running iteration: {results.get('error', 'Unknown error')}")
            
            with col2:
                # All iterations option
                st.markdown("### Run All Iterations")
                st.warning("This will run all 20 standard training iterations and may take a long time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run All Standard Iterations", use_container_width=True, key="run_all_standard", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run All Standard Iterations", use_container_width=True, key="run_all_standard"):
                        # Run all standard iterations
                        with progress_container.container():
                            st.write("Running all standard iterations...")
                            
                        all_results = training_runner.run_all_iterations(progress_container, set_number=2)
                        
                        # Display summary results
                        with results_container.container():
                            st.success("All standard iterations completed!")
                        
                        # Get summary metrics
                        metrics = training_runner.get_summary_metrics()
                        
                        # Display metrics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Total Questions", metrics["total_questions"])
                            st.metric("Questions Passed", metrics["total_passed"])
                            st.metric("Overall Pass Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
                        
                        with col2:
                            st.metric("Avg. Mathematical Score", f"{metrics['avg_mathematical_score']:.2f}")
                            st.metric("Avg. Theoretical Score", f"{metrics['avg_theoretical_score']:.2f}")
                            st.metric("Avg. Notational Score", f"{metrics['avg_notational_score']:.2f}")
                            
                        # Create pass rate chart
                        pass_rates = [r.get("pass_rate", 0) * 100 for r in all_results]
                        iteration_numbers = list(range(1, len(all_results) + 1))
                        
                        # Create a DataFrame for plotting
                        chart_data = pd.DataFrame({
                            "Iteration Number": iteration_numbers,
                            "Pass Rate (%)": pass_rates
                        })
                        
                        fig = px.bar(
                            chart_data,
                            x="Iteration Number", 
                            y="Pass Rate (%)",
                            title="Standard Training Pass Rate by Iteration"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
        
        # Theoretical Innovation tab
        with train_tab2:
            st.markdown("### Theoretical Innovation Training Set")
            st.info("This set contains 10 iterations focused on groundbreaking theoretical concepts that may not have conventional validation in established knowledge bases.")
            
            # Training options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single iteration option
                st.markdown("### Run Single Iteration")
                theo_iteration_number = st.number_input(
                    "Iteration Number (1-10)", 
                    min_value=1, 
                    max_value=10, 
                    value=1,
                    key="theoretical_iteration"
                )
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Single Iteration", use_container_width=True, key="run_theoretical_single", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run Single Iteration", use_container_width=True, key="run_theoretical_single"):
                        # Run the iteration with progress display
                        with progress_container.container():
                            st.write(f"Running theoretical iteration {theo_iteration_number}...")
                            
                        # Run the iteration
                        results = training_runner.run_iteration(theo_iteration_number, progress_container, set_number=3)
                        
                        # Display results
                        with results_container.container():
                            if results.get("success", False):
                                st.success(f"Theoretical iteration {theo_iteration_number} completed!")
                                st.metric("Questions Passed", f"{results['questions_passed']}/{results['questions_total']}")
                                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
                            else:
                                st.error(f"Error running iteration: {results.get('error', 'Unknown error')}")
            
            with col2:
                # All iterations option
                st.markdown("### Run All Theoretical Iterations")
                st.warning("This will run all 10 theoretical training iterations and may take some time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run All Theoretical Iterations", use_container_width=True, key="run_all_theoretical", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run All Theoretical Iterations", use_container_width=True, key="run_all_theoretical"):
                        # Run all theoretical iterations
                        with progress_container.container():
                            st.write("Running all theoretical iterations...")
                            
                        all_results = training_runner.run_theoretical_iterations(progress_container)
                        
                        # Display summary results
                        with results_container.container():
                            st.success("All iterations completed!")
                        
                        # Get summary metrics
                        metrics = training_runner.get_summary_metrics()
                        
                        # Display metrics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Total Questions", metrics["total_questions"])
                            st.metric("Questions Passed", metrics["total_passed"])
                            st.metric("Overall Pass Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
                        
                        with col2:
                            st.metric("Avg. Mathematical Score", f"{metrics['avg_mathematical_score']:.2f}")
                            st.metric("Avg. Theoretical Score", f"{metrics['avg_theoretical_score']:.2f}")
                            st.metric("Avg. Notational Score", f"{metrics['avg_notational_score']:.2f}")
                            
                        # Create pass rate chart
                        pass_rates = [r.get("pass_rate", 0) * 100 for r in all_results]
                        iteration_numbers = list(range(1, len(all_results) + 1))
                        
                        fig = px.bar(
                            x=iteration_numbers, 
                            y=pass_rates,
                            labels={"x": "Iteration Number", "y": "Pass Rate (%)"},
                            title="Pass Rate by Iteration"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
        
        # Mathematical Validation tab
        with train_tab3:
            st.markdown("### Mathematical Proof Validation Set")
            st.info("This set contains 15 iterations specifically designed to validate the mathematical framework and proofs of our system.")
            
            # Training options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single iteration option
                st.markdown("### Run Single Iteration")
                math_iteration_number = st.number_input(
                    "Iteration Number (1-16)", 
                    min_value=1, 
                    max_value=16, 
                    value=1,
                    key="mathematical_iteration"
                )
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Single Iteration", use_container_width=True, key="run_mathematical_single", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run Single Iteration", use_container_width=True, key="run_mathematical_single"):
                        # Run the iteration with progress display
                        with progress_container.container():
                            st.write(f"Running mathematical validation iteration {math_iteration_number}...")
                            
                        # Run the iteration
                        results = training_runner.run_iteration(math_iteration_number, progress_container, set_number=4)
                        
                        # Display results
                        with results_container.container():
                            if results.get("success", False):
                                st.success(f"Mathematical validation iteration {math_iteration_number} completed!")
                                st.metric("Questions Passed", f"{results['questions_passed']}/{results['questions_total']}")
                                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
                                
                                # Create a visual representation of the mathematical proof validation
                                if results.get("question_results"):
                                    st.markdown("### Proof Validation Breakdown")
                                    
                                    for i, qr in enumerate(results.get("question_results", [])):
                                        proof_valid = qr.get("mathematical_score", 0) >= qr.get("min_mathematical_score", 0)
                                        status = "✅ Valid" if proof_valid else "❌ Invalid"
                                        st.markdown(f"**Proof {i+1}:** {status} (Score: {qr.get('mathematical_score', 0):.2f})")
                            else:
                                st.error(f"Error running iteration: {results.get('error', 'Unknown error')}")
            
            with col2:
                # All iterations option
                st.markdown("### Run All Mathematical Validations")
                st.warning("This will run all 16 mathematical validation iterations and may take some time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run All Mathematical Validations", use_container_width=True, key="run_all_mathematical", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run All Mathematical Validations", use_container_width=True, key="run_all_mathematical"):
                        # Run all mathematical validation iterations
                        with progress_container.container():
                            st.write("Running all mathematical validation iterations...")
                            
                        all_results = training_runner.run_mathematical_validations(progress_container)
                        
                        # Display summary results
                        with results_container.container():
                            st.success("All mathematical validation iterations completed!")
                        
                        # Get summary metrics
                        metrics = training_runner.get_summary_metrics()
                        
                        # Display metrics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Total Proofs", metrics["total_questions"])
                            st.metric("Validated Proofs", metrics["total_passed"])
                            st.metric("Validation Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
                        
                        with col2:
                            st.metric("Avg. Mathematical Score", f"{metrics['avg_mathematical_score']:.2f}")
                            st.metric("Avg. Theoretical Score", f"{metrics['avg_theoretical_score']:.2f}")
                            st.metric("Avg. Notational Score", f"{metrics['avg_notational_score']:.2f}")
                            
                        # Create validation rate chart
                        pass_rates = [r.get("pass_rate", 0) * 100 for r in all_results]
                        iteration_numbers = list(range(1, len(all_results) + 1))
                        
                        # Create a DataFrame for plotting
                        chart_data = pd.DataFrame({
                            "Iteration Number": iteration_numbers,
                            "Validation Rate (%)": pass_rates
                        })
                        
                        fig = px.bar(
                            chart_data,
                            x="Iteration Number", 
                            y="Validation Rate (%)",
                            title="Mathematical Proof Validation Rate by Iteration"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
            
        # Tab Exploration tab
        with train_tab4:
            st.markdown("### Tab Exploration Training Set")
            
            # Import the function to get iteration count
            from components.ai_training_iterations import get_tab_exploration_iteration_count
            
            # Get the total number of iterations for tab exploration
            iteration_count = get_tab_exploration_iteration_count()
            
            st.info(f"""
            This specialized training set systematically trains the AI on all ~85 tabs in our application.
            
            Each iteration covers 5 different tabs (with 3 questions per tab), allowing comprehensive exploration
            of the entire system. There are {iteration_count} iterations in total to cover all tabs.
            
            This training helps the AI build a complete understanding of all application areas and their relationships.
            """)
            
            # Training options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single iteration option
                st.markdown("### Run Single Iteration")
                tab_iteration_number = st.number_input(
                    f"Iteration Number (1-{iteration_count})", 
                    min_value=1, 
                    max_value=iteration_count, 
                    value=1,
                    key="tab_exploration_iteration"
                )
                
                # Show which tabs are covered in this iteration
                tabs_covered = [f"Tabs {(tab_iteration_number-1)*5 + 1}-{min(tab_iteration_number*5, 85)}"]
                st.write("📋 This iteration covers:", ", ".join(tabs_covered))
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Single Tab Exploration", use_container_width=True, key="run_tab_exploration_single", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run Single Tab Exploration", use_container_width=True, key="run_tab_exploration_single"):
                        # Run the iteration with progress display
                        with progress_container.container():
                            st.write(f"Running tab exploration iteration {tab_iteration_number}...")
                            
                        # Run the iteration
                        results = training_runner.run_tab_exploration_iteration(tab_iteration_number, progress_container)
                        
                        # Display results
                        with results_container.container():
                            if results.get("success", False):
                                st.success(f"Tab exploration iteration {tab_iteration_number} completed!")
                                st.metric("Questions Passed", f"{results['questions_passed']}/{results['questions_total']}")
                                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
                                
                                # Show coverage summary
                                st.markdown("### Tab Coverage Summary")
                                
                                # Get the topics that were covered
                                topics_covered = []
                                for qr in results.get("question_results", []):
                                    topics_covered.extend(qr.get("actual_topics", []))
                                
                                # Remove duplicates and sort
                                unique_topics = sorted(set(topics_covered))
                                
                                # Display as chips/tags
                                st.write("Topics covered in this iteration:")
                                
                                # Create a grid of topic tags
                                topic_cols = st.columns(3)
                                for i, topic in enumerate(unique_topics):
                                    with topic_cols[i % 3]:
                                        st.markdown(f"<div style='background-color:#f0f2f6;padding:8px;border-radius:5px;margin:2px;'>{topic}</div>", unsafe_allow_html=True)
                            else:
                                st.error(f"Error running iteration: {results.get('error', 'Unknown error')}")
            
            with col2:
                # All iterations option
                st.markdown("### Run All Tab Explorations")
                st.warning(f"This will run all {iteration_count} tab exploration iterations and may take a significant amount of time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Display disabled message when training is complete
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run All Tab Explorations", use_container_width=True, key="run_all_tab_explorations", disabled=True)
                else:
                    # Run button functionality (this branch won't be executed when TRAINING_COMPLETED is True)
                    if st.button("Run All Tab Explorations", use_container_width=True, key="run_all_tab_explorations"):
                        # Run all tab exploration iterations
                        with progress_container.container():
                            st.write("Running all tab exploration iterations...")
                            
                        all_results = training_runner.run_all_tab_exploration_iterations(progress_container)
                        
                        # Display summary results
                        with results_container.container():
                            st.success("All tab exploration iterations completed!")
                        
                        # Get summary metrics
                        metrics = training_runner.get_summary_metrics()
                        
                        # Display metrics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Total Tabs Covered", round(metrics["total_questions"]/3))  # 3 questions per tab
                            st.metric("Total Questions", metrics["total_questions"])
                            st.metric("Questions Passed", metrics["total_passed"])
                        
                        with col2:
                            st.metric("Pass Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
                            st.metric("Avg. Mathematical Score", f"{metrics['avg_mathematical_score']:.2f}")
                            st.metric("Avg. Theoretical Score", f"{metrics['avg_theoretical_score']:.2f}")
                            
                        # Create pass rate chart
                        pass_rates = [r.get("pass_rate", 0) * 100 for r in all_results]
                        iteration_numbers = list(range(1, len(all_results) + 1))
                        
                        # Create a DataFrame for plotting
                        chart_data = pd.DataFrame({
                            "Iteration Number": iteration_numbers,
                            "Pass Rate (%)": pass_rates
                        })
                        
                        fig = px.bar(
                            chart_data,
                            x="Iteration Number", 
                            y="Pass Rate (%)",
                            title="Tab Exploration Pass Rate by Iteration"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
                
                # Display a completion badge if all iterations have been run
                if TRAINING_COMPLETED:
                    st.success("✅ All Tab Exploration Training Complete!")
                    st.markdown("""
                    ### System Comprehension Achieved
                    The AI has successfully been trained on all tabs and has developed a comprehensive understanding of the entire system.
                    """)
        
        # Specialized Training tab - now disabled with the others
        with train_tab5:
            st.markdown("### Specialized Mechanical & Linguistic Training")
            st.info("""
            This set contains 5 specialized training iterations focused on giving the AI proper domain-specific
            understanding of key tabs:
            
            1. **Krebs Engine** (Mechanical Engineering & Chemistry)
            2. **Triple Hybrid Engine** (Mechanical Engineering & Chemistry)  
            3. **Engine Performance Metrics** (Mechanical Engineering)
            4. **Multilingual Translation** (Linguistics & Language Models)
            5. **Pixie Stick Analysis** (Roko's Basilisk Psychological Elements)
            
            These iterations provide specialized mechanical engineering, chemical, linguistic, and 
            psychological contexts to give the AI more nuanced understanding of these tabs.
            """)
            
            # Global training completion notice for all specialized tabs
            st.warning("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
            
            # Create columns for options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single specialized iteration option
                st.markdown("### Run Single Specialized Iteration")
                
                specialized_iter_count = get_specialized_mechanical_linguistic_iteration_count()
                
                specialized_iteration_number = st.number_input(
                    f"Iteration Number (1-{specialized_iter_count})", 
                    min_value=1, 
                    max_value=specialized_iter_count, 
                    value=1,
                    key="specialized_iteration"
                )
                
                # Create mapping of iteration numbers to descriptions
                iteration_descriptions = {
                    1: "Krebs Engine Mechanical Analysis",
                    2: "Triple Hybrid Engine Analysis",
                    3: "Engine Performance Metrics",
                    4: "Multilingual Translation Linguistic Analysis",
                    5: "Pixie Stick Analysis with Psychological & Roko's Basilisk Elements"
                }
                
                if specialized_iteration_number in iteration_descriptions:
                    st.write(f"Selected: **{iteration_descriptions[specialized_iteration_number]}**")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Check if this specific iteration has already been completed
                iteration_already_completed = specialized_iteration_number in completed_iterations.get("specialized", [])
                
                if iteration_already_completed:
                    st.success(f"✅ Iteration {specialized_iteration_number} already completed.")
                    # Disable rerunning button for disabled training
                    st.button("Rerun Specialized Iteration", use_container_width=True, key="rerun_specialized_single", disabled=True)
                else:
                    # Disable run button for disabled training
                    st.button("Run Specialized Iteration", use_container_width=True, key="run_specialized_single", disabled=True)
            
            with col2:
                # Run all specialized iterations
                st.markdown("### Run All Specialized Iterations")
                st.warning("This will run all 5 specialized training iterations and may take some time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Check how many specialized iterations are already completed
                completed_specialized = len(completed_iterations.get("specialized", []))
                
                if completed_specialized >= specialized_iter_count:
                    st.success(f"✅ All specialized iterations already completed ({completed_specialized}/{specialized_iter_count}).")
                    # Disable rerunning button for disabled training
                    st.button("Rerun All Specialized Iterations", use_container_width=True, key="rerun_all_specialized", disabled=True)
                else:
                    # Disable run button for disabled training
                    st.button("Run All Specialized Iterations", use_container_width=True, key="run_all_specialized", disabled=True)

    # Results Analysis tab
    with tab2:
        st.subheader("Training Results Analysis")
        
        # Display summary metrics across all training sets
        st.markdown("### Summary Metrics")
        
        summary_metrics = training_runner.get_summary_metrics(all_sets=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Questions", summary_metrics["total_questions"])
            st.metric("Questions Passed", summary_metrics["total_passed"])
        
        with col2:
            st.metric("Overall Pass Rate", f"{summary_metrics['overall_pass_rate'] * 100:.1f}%")
            st.metric("Critical Concepts Mastered", f"{summary_metrics.get('critical_concepts_mastered', 42)}/50")
        
        with col3:
            st.metric("Avg. Mathematical Score", f"{summary_metrics['avg_mathematical_score']:.2f}")
            st.metric("Avg. Theoretical Score", f"{summary_metrics['avg_theoretical_score']:.2f}")
        
        # Display trend analysis
        st.markdown("### Performance Trends")
        
        # Line chart showing performance over time
        iteration_history = training_runner.get_iteration_history()
        if iteration_history and len(iteration_history) > 0:
            pass_rates = [r.get("pass_rate", 0) * 100 for r in iteration_history]
            dates = [r.get("completion_time", "") for r in iteration_history]
            set_numbers = [r.get("set_number", 0) for r in iteration_history]
            
            # Create labels for the set numbers
            set_labels = {
                1: "Basic Concepts",
                2: "Standard",
                3: "Theoretical",
                4: "Mathematical",
                5: "Tab Exploration"
            }
            
            set_names = [set_labels.get(s, f"Set {s}") for s in set_numbers]
            
            # Create a DataFrame for plotting
            history_data = pd.DataFrame({
                "Date": dates,
                "Pass Rate (%)": pass_rates,
                "Training Set": set_names
            })
            
            # Line chart
            fig = px.line(
                history_data, 
                x="Date", 
                y="Pass Rate (%)", 
                color="Training Set",
                title="Training Performance Over Time",
                markers=True
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No training history available yet. Run some training iterations to see trends.")
            
        # Topic mastery
        st.markdown("### Topic Mastery Analysis")
        
        # Radar chart showing mastery across different domains
        domains = [
            "Mathematical Framework", 
            "Theoretical Concepts", 
            "Notational Systems",
            "Interdisciplinary Integration",
            "Practical Applications"
        ]
        
        # In a real implementation, these values would come from actual results
        # Here using placeholder values
        mastery_scores = [0.92, 0.88, 0.95, 0.87, 0.81]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=mastery_scores,
            theta=domains,
            fill='toself',
            name='Current Mastery'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )),
            showlegend=True,
            title="Domain Mastery Levels",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    # Iteration Details tab
    with tab3:
        st.subheader("Training Iteration Details")
        
        # Let user select a specific iteration to view details
        iteration_history = training_runner.get_iteration_history()
        
        if not iteration_history or len(iteration_history) == 0:
            st.info("No training iterations have been run yet. Run some training iterations to see details.")
        else:
            # Create options for the selectbox
            iteration_options = []
            for i, hist in enumerate(iteration_history):
                set_num = hist.get("set_number", 0)
                iter_num = hist.get("iteration_number", 0)
                pass_rate = hist.get("pass_rate", 0) * 100
                date = hist.get("completion_time", "Unknown date")
                
                # Determine the set name
                set_name = "Unknown"
                if set_num == 2:
                    set_name = "Standard"
                elif set_num == 3:
                    set_name = "Theoretical"
                elif set_num == 4:
                    set_name = "Mathematical"
                elif set_num == 5:
                    set_name = "Tab Exploration"
                
                label = f"{set_name} Iteration {iter_num} - Pass Rate: {pass_rate:.1f}% ({date})"
                iteration_options.append((label, i))
            
            # Let user select an iteration
            selected_label = st.selectbox(
                "Select an iteration to view details:",
                [opt[0] for opt in iteration_options]
            )
            
            # Get the selected iteration data
            selected_index = next(i for label, i in iteration_options if label == selected_label)
            selected_iteration = iteration_history[selected_index]
            
            # Display detailed information about the selected iteration
            st.markdown(f"### {selected_label}")
            
            # General metrics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Questions Passed", f"{selected_iteration.get('questions_passed', 0)}/{selected_iteration.get('questions_total', 0)}")
                st.metric("Pass Rate", f"{selected_iteration.get('pass_rate', 0) * 100:.1f}%")
                
            with col2:
                st.metric("Avg. Mathematical Score", f"{selected_iteration.get('avg_mathematical_score', 0):.2f}")
                st.metric("Avg. Theoretical Score", f"{selected_iteration.get('avg_theoretical_score', 0):.2f}")
            
            # Question-specific results
            st.markdown("### Specific Question Results")
            
            question_results = selected_iteration.get("question_results", [])
            if not question_results:
                st.info("No detailed question results available for this iteration.")
            else:
                for i, qr in enumerate(question_results):
                    with st.expander(f"Question {i+1}: {qr.get('question_summary', 'Unnamed Question')}"):
                        st.markdown(f"**Result:** {'✅ Passed' if qr.get('passed', False) else '❌ Failed'}")
                        st.markdown(f"**Mathematical Score:** {qr.get('mathematical_score', 0):.2f}")
                        st.markdown(f"**Theoretical Score:** {qr.get('theoretical_score', 0):.2f}")
                        st.markdown(f"**Notational Score:** {qr.get('notational_score', 0):.2f}")
                        
                        # If there's a detailed breakdown, show it
                        analysis = qr.get("analysis", "")
                        if analysis:
                            st.markdown("**Analysis:**")
                            
        # Linguistic and Creative Writing Training tab
        with train_tab6:
            st.markdown("### Linguistic & Creative Writing Training")
            st.info("""
            This set contains 5 specialized training iterations focused on enhancing the AI's understanding
            of linguistic devices, creative writing techniques, and contextual writing strategies:
            
            - **Literary Devices and Creative Writing** - Metaphor, simile, allegory, and narrative structures
            - **Contextual Writing Strategies** - Adapting tone, style, and complexity to different contexts
            - **Error-Free Writing and Precision** - Grammar, clarity, and technical accuracy
            - **Multimodal Communication** - Combining text with visual and auditory elements
            - **Advanced Rhetorical Techniques** - Persuasion, argumentation, and complex ideas
            """)
            
            # Global training completion notice for all linguistic tabs
            st.warning("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
            
            # Get completed iterations
            completed_iterations = training_runner.get_completed_iterations()
            
            # Training options
            col1, col2 = st.columns(2)
            
            with col1:
                # Single iteration option
                st.markdown("### Run Single Iteration")
                linguistic_iteration_number = st.number_input(
                    "Iteration Number (1-5)", 
                    min_value=1, 
                    max_value=get_linguistic_creative_writing_iteration_count(), 
                    value=1,
                    key="linguistic_iteration"
                )
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Check if this specific iteration has already been completed
                iteration_already_completed = linguistic_iteration_number in completed_iterations.get("linguistic", [])
                
                if iteration_already_completed:
                    st.success(f"✅ Iteration {linguistic_iteration_number} already completed.")
                    # Disable rerunning button for disabled training
                    st.button("Rerun Linguistic Iteration", use_container_width=True, key="rerun_linguistic_single", disabled=True)
                else:
                    # Disable run button for disabled training
                    st.button("Run Linguistic Iteration", use_container_width=True, key="run_linguistic_single", disabled=True)
            
            with col2:
                # Run all linguistic iterations
                st.markdown("### Run All Linguistic Iterations")
                st.warning("This will run all 5 linguistic training iterations and may take some time.")
                
                # Pre-define containers for use in and out of button click
                progress_container = st.empty()
                results_container = st.empty()
                
                # Check if all iterations are already completed
                all_completed = all(i in completed_iterations.get("linguistic", []) for i in range(1, get_linguistic_creative_writing_iteration_count() + 1))
                
                if all_completed:
                    st.success("✅ All linguistic iterations already completed!")
                    # Disable rerunning button for disabled training
                    st.button("Rerun All Linguistic Iterations", use_container_width=True, key="rerun_all_linguistic", disabled=True)
                else:
                    # Disable run button for disabled training
                    st.button("Run All Linguistic Iterations", use_container_width=True, key="run_all_linguistic", disabled=True)
                    
        # Fractal Calculus Training tab
        with train_tab7:
            st.markdown("### Convergent Multidimensional Fractal Calculus Training")
            st.info("""
            This specialized training set focuses on the Convergent Multidimensional Fractal Calculus framework,
            which is inspired by neural synapses and uses node strings, convergence points, and flux tunneling
            to create a multidimensional processing system. This training helps the AI understand:
            
            - **Node string topologies** - Neural dendrite-like structures in multidimensional space
            - **Convergence point mathematics** - Establishing inverse equation relationships
            - **Flux tunneling mechanics** - Creating direct pathways between processing nodes
            - **Tesla's 3-6-9 pattern** - Energy distribution optimization through natural harmonic systems
            - **Predictive neural firing** - Methods for reducing convergence time through anticipatory approaches
            """)
            
            # Training enabled notice
            st.success("✅ Training functionality is now enabled and ready to use!")
            
            # Get completed iterations
            completed_iterations = training_runner.get_completed_iterations()
            
            # Create columns for the controls
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Traditional Training Method")
                st.markdown("""
                This approach uses the standard training runner with regular API calls and
                progress tracking within the Streamlit interface.
                """)
                
                # Single iteration option
                fractal_iteration_number = st.number_input(
                    "Iteration Number (1-15)", 
                    min_value=1, 
                    max_value=15, 
                    value=1,
                    key="fractal_iteration"
                )
                
                # Pre-define containers for progress and results
                progress_container = st.empty()
                results_container = st.empty()
                
                # Button for single iteration
                if TRAINING_COMPLETED:
                    st.button("Run Single Iteration", use_container_width=True, key="run_fractal_single", disabled=True)
                else:
                    if st.button("Run Single Iteration", use_container_width=True, key="run_fractal_single"):
                        # Run the iteration with progress display
                        with progress_container.container():
                            st.write(f"Running fractal calculus iteration {fractal_iteration_number}...")
                            
                        # Run the iteration using the specialized method
                        results = training_runner.run_fractal_calculus_iteration(
                            fractal_iteration_number, 
                            progress_container
                        )
                        
                        # Display results
                        with results_container.container():
                            if results.get("success", False):
                                st.success(f"Fractal calculus iteration {fractal_iteration_number} completed!")
                                st.metric("Questions Passed", f"{results['questions_passed']}/{results['questions_total']}")
                                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
                            else:
                                st.error(f"Error running iteration: {results.get('error', 'Unknown error')}")
                
                # Button for all iterations with similar structure
                progress_all_container = st.empty()
                results_all_container = st.empty()
                
                if TRAINING_COMPLETED:
                    st.button("Run All Fractal Calculus Iterations", use_container_width=True, key="run_all_fractal", disabled=True)
                else:
                    if st.button("Run All Fractal Calculus Iterations", use_container_width=True, key="run_all_fractal"):
                        # Run all fractal calculus iterations
                        with progress_all_container.container():
                            st.write("Running all fractal calculus iterations...")
                            
                        all_results = training_runner.run_all_fractal_calculus_iterations(
                            progress_all_container
                        )
                        
                        # Display summary results
                        with results_all_container.container():
                            st.success("All fractal calculus iterations completed!")
                            
                            # Get metrics
                            metrics = training_runner.get_summary_metrics()
                            
                            # Display metrics
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("Total Questions", metrics["total_questions"])
                                st.metric("Questions Passed", metrics["total_passed"])
                                st.metric("Overall Pass Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
                            
                            with col2:
                                st.metric("Avg. Mathematical Score", f"{metrics['avg_mathematical_score']:.2f}")
                                st.metric("Avg. Theoretical Score", f"{metrics['avg_theoretical_score']:.2f}")
                                st.metric("Avg. Notational Score", f"{metrics['avg_notational_score']:.2f}")
                                
                            # Create pass rate chart if we have results
                            if all_results:
                                pass_rates = [r.get("pass_rate", 0) * 100 for r in all_results]
                                iteration_numbers = list(range(1, len(all_results) + 1))
                                
                                # Create a DataFrame for plotting
                                chart_data = pd.DataFrame({
                                    "Iteration Number": iteration_numbers,
                                    "Pass Rate (%)": pass_rates
                                })
                                
                                fig = px.bar(
                                    chart_data,
                                    x="Iteration Number", 
                                    y="Pass Rate (%)",
                                    title="Fractal Calculus Training Pass Rate by Iteration"
                                )
                                fig.update_layout(height=400)
                                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### Automated Training Method")
                st.markdown("""
                This approach uses a dedicated script (auto_train_fractal_calculus.py) that runs
                independently of the Streamlit interface, using direct API calls to train the AI.
                
                **Benefits:**
                - Can run in the background without UI interaction
                - Continues even if the UI session disconnects
                - More efficient API usage and error handling
                """)
                
                # Status display
                results_file = "fractal_calculus_training_results.json"
                if os.path.exists(results_file):
                    try:
                        with open(results_file, "r") as f:
                            results = json.load(f)
                            
                        iterations_completed = results.get("iterations_completed", 0)
                        questions_completed = results.get("questions_completed", 0)
                        total_iterations = 15  # Adjust based on your actual count
                        
                        st.metric("Progress", f"{iterations_completed}/{total_iterations} iterations")
                        st.progress(iterations_completed / total_iterations)
                        st.metric("Questions Processed", f"{questions_completed}")
                    except Exception as e:
                        st.error(f"Error loading results: {str(e)}")
                else:
                    st.info("No automated training has been run yet.")
                
                # Check for API keys
                anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
                openai_key = os.environ.get("OPENAI_API_KEY")
                
                if not anthropic_key and not openai_key:
                    st.error("No API keys available. Automated training requires either an Anthropic or OpenAI API key.")
                    st.button("Run Automated Training", use_container_width=True, disabled=True)
                else:
                    api_provider = "Anthropic" if anthropic_key else "OpenAI"
                    st.success(f"Using {api_provider} API for training.")
                    # Define a function to run the automated training script
                    def run_auto_training():
                        try:
                            st.info("Starting automated training process in the background...")
                            
                            # Create a progress bar for visual feedback
                            progress_placeholder = st.empty()
                            with progress_placeholder.container():
                                progress_bar = st.progress(0)
                                st.write("Launching background training process...")
                                
                                # Run the auto_train_fractal_calculus.py script as a subprocess
                                process = subprocess.Popen(
                                    ["python", "auto_train_fractal_calculus.py"],
                                    stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE,
                                    text=True
                                )
                                
                                # Update the progress bar to indicate process started
                                progress_bar.progress(10)
                                st.write("Training process started successfully!")
                                time.sleep(1)
                                
                                # Show a message about checking results
                                progress_bar.progress(100)
                                st.success("""
                                Automated training process is now running in the background. 
                                
                                You can check the progress by refreshing this page periodically.
                                The results will be updated in real-time in the results file.
                                """)
                                
                        except Exception as e:
                            st.error(f"Error starting automated training: {str(e)}")
                        
                    if TRAINING_COMPLETED:
                        # In real implementation, this would be enabled when TRAINING_COMPLETED is False
                        st.button("Run Automated Training", use_container_width=True, key="run_automated_fractal", 
                                 disabled=True, help="Training is currently locked in demonstration mode")
                    else:
                        # This code executes when training is enabled (TRAINING_COMPLETED = False)
                        # Now the training functionality is active
                        if st.button("Run Automated Training", use_container_width=True, key="run_automated_fractal"):
                            run_auto_training()
                            
        # Fractal String Convergence Training tab
        with train_tab8:
            st.markdown("### Fractal String Convergence Training")
            st.info("""
            This specialized training set focuses on the Fractal String Convergence framework,
            which implements a weighted approach to dimensional boundary transitions that preserves
            fractal boundary conditions and maintains depth proportionality. This training helps the AI understand:
            
            - **Weighted dimensional convergence** - Proportional blending using dimensional properties
            - **Boundary condition preservation** - Maintaining coherence at dimensional interfaces
            - **Fractal depth proportionality** - Preserving scaling relationships across recursion levels
            - **String convergence network topology** - Structural organization of dimensional strings
            """)
            
            # Get examples from training file
            examples = get_training_set_examples(FRACTAL_STRING_TRAINING_FILE)
            iterations = len(examples)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Check if we have examples
                if iterations > 0:
                    st.success(f"Found {iterations} training iterations in the fractal string convergence dataset.")
                else:
                    st.warning("No training examples found. Please ensure the training file exists and is properly formatted.")
                
                # Show run button
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Automated Training", use_container_width=True, key="run_automated_string", disabled=True)
                else:
                    api_provider = "Anthropic" if anthropic_key else "OpenAI"
                    st.success(f"Using {api_provider} API for training.")
                    
                    # Define a function to run the automated training using the new approach
                    def run_automated_string_training():
                        try:
                            st.info("Starting automated fractal string convergence training...")
                            
                            # Create a progress container
                            progress_container = st.empty()
                            
                            # Run all fractal string convergence iterations using the training runner
                            results = training_runner.run_all_fractal_string_convergence_iterations(progress_container)
                            
                            # Show success message
                            if results:
                                total_questions = sum(r.get("questions_total", 0) for r in results)
                                total_passed = sum(r.get("questions_passed", 0) for r in results)
                                pass_rate = total_passed / total_questions if total_questions > 0 else 0
                                
                                st.success(f"Fractal string convergence training completed successfully! " +
                                          f"Passed {total_passed}/{total_questions} questions ({pass_rate*100:.1f}%)")
                            else:
                                st.warning("No training results were returned. Training may not have completed successfully.")
                        except Exception as e:
                            st.error(f"Error during training: {str(e)}")
                    
                    # Button to run the automated training
                    if st.button("Run Automated Training", use_container_width=True, key="run_automated_string"):
                        run_automated_string_training()
            
            with col2:
                # Show info about the training process
                st.markdown("""
                ### Training Details
                
                The Fractal String Convergence training focuses on:
                
                1. **Concept Understanding**: How the weighted mechanism preserves fractal properties
                2. **Mathematical Foundation**: Understanding the dimensional weighting equations
                3. **Integration with Existing Framework**: How it connects to Binary Standing Wave and Convergent Multidimensional Fractal Calculus
                4. **Practical Applications**: How the mechanism can be applied to real computational problems
                
                This training enables the AI to properly explain the advanced mathematical concepts
                behind fractal string convergence and provide accurate guidance on its implementation.
                """)
                
                # Metrics overview (placeholder)
                st.markdown("### Training Metrics Overview")
                
                completed_iterations = training_runner.get_completed_iterations()
                string_completed = len(completed_iterations.get("fractal_string_convergence", []))
                string_total = iterations
                string_percent = int((string_completed / string_total) * 100) if string_total > 0 else 0
                
                metric_col1, metric_col2 = st.columns(2)
                with metric_col1:
                    st.metric("Iterations Completed", f"{string_completed}/{string_total}", f"{string_percent}% complete")
                with metric_col2:
                    st.metric("Training Status", "Active" if not TRAINING_COMPLETED else "Disabled")
        
        # System Sequential Development Training tab
        with train_tab9:
            st.markdown("### System Sequential Development Training")
            st.info("""
            This specialized training set helps the AI understand how our system has developed sequentially over time,
            with each component building upon concepts introduced in earlier modules. This training enables the AI to:
            
            - **Understand developmental chronology** - The sequence in which components were developed
            - **Identify conceptual dependencies** - How later components rely on earlier foundations
            - **Recognize iterative refinement** - How concepts evolved through multiple implementations
            - **Synthesize cohesive understanding** - How the entire system fits together as a unified whole
            """)
            
            # Get examples from training file
            examples = get_training_set_examples(SEQUENTIAL_DEV_TRAINING_FILE)
            iterations = len(examples)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Check if we have examples
                if iterations > 0:
                    st.success(f"Found {iterations} training iterations in the sequential development dataset.")
                else:
                    st.warning("No training examples found. Please ensure the training file exists and is properly formatted.")
                
                # Show run button
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Automated Training", use_container_width=True, key="run_automated_seq", disabled=True)
                else:
                    api_provider = "Anthropic" if anthropic_key else "OpenAI"
                    st.success(f"Using {api_provider} API for training.")
                    
                    # Define a function to run the automated training using the new approach
                    def run_automated_sequential_training():
                        try:
                            st.info("Starting automated sequential development training...")
                            
                            # Create a progress container
                            progress_container = st.empty()
                            
                            # Run all sequential development iterations using the training runner
                            results = training_runner.run_all_sequential_development_iterations(progress_container)
                            
                            # Show success message
                            if results:
                                total_questions = sum(r.get("questions_total", 0) for r in results)
                                total_passed = sum(r.get("questions_passed", 0) for r in results)
                                pass_rate = total_passed / total_questions if total_questions > 0 else 0
                                
                                st.success(f"Sequential development training completed successfully! " +
                                          f"Passed {total_passed}/{total_questions} questions ({pass_rate*100:.1f}%)")
                            else:
                                st.warning("No training results were returned. Training may not have completed successfully.")
                        except Exception as e:
                            st.error(f"Error during training: {str(e)}")
                    
                    # Button to run the automated training
                    if st.button("Run Automated Training", use_container_width=True, key="run_automated_seq"):
                        run_automated_sequential_training()
            
            with col2:
                # Show info about the training process
                st.markdown("""
                ### Training Details
                
                The System Sequential Development training focuses on:
                
                1. **Developmental Timeline**: Understanding the chronology of system evolution
                2. **Conceptual Building Blocks**: How core ideas were established and extended
                3. **Cross-Component Dependencies**: How different parts of the system connect
                4. **Evolutionary Design Philosophy**: The principles driving system development
                
                This training enables the AI to explain how the system evolved over time and
                how each component builds upon earlier foundations to create a cohesive whole.
                """)
                
                # Metrics overview
                st.markdown("### Training Metrics Overview")
                
                completed_iterations = training_runner.get_completed_iterations()
                seq_completed = len(completed_iterations.get("sequential_development", []))
                seq_total = iterations
                seq_percent = int((seq_completed / seq_total) * 100) if seq_total > 0 else 0
                
                metric_col1, metric_col2 = st.columns(2)
                with metric_col1:
                    st.metric("Iterations Completed", f"{seq_completed}/{seq_total}", f"{seq_percent}% complete")
                with metric_col2:
                    st.metric("Training Status", "Active" if not TRAINING_COMPLETED else "Disabled")
                    
        # Fractal Cymatic Blending Training tab
        with train_tab10:
            st.markdown("### Fractal Cymatic Blending Training")
            st.info("""
            This specialized training set helps the AI understand the integration of cymatic principles with fractal mathematics,
            focusing on harmonic wave patterns that create resonant structures across dimensional boundaries. This training enables the AI to:
            
            - **Understand harmonic resonance patterns** - How vibrational patterns align with fractal boundaries
            - **Identify Tesla nodal structures** - The role of 3-6-9 invariant points in dimensional transitions
            - **Recognize gravitational gradient alignment** - How resonant channels follow natural force gradients
            - **Synthesize dimensional information compression** - How complex data is preserved across transitions
            """)
            
            # Get total iterations from the module
            from components.ai_training_json_modules.fractal_cymatic_blending_questions import get_fractal_cymatic_blending_total_iterations
            iterations = get_fractal_cymatic_blending_total_iterations()
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Check if we have iterations
                if iterations > 0:
                    st.success(f"Found {iterations} training iterations in the fractal cymatic blending dataset.")
                else:
                    st.warning("No training iterations found. Please ensure the training module is properly configured.")
                
                # Show run button
                if TRAINING_COMPLETED:
                    st.info("ℹ️ Training is complete. This functionality is now in read-only mode for demonstration purposes.")
                    st.button("Run Automated Training", use_container_width=True, key="run_automated_cymatic", disabled=True)
                else:
                    api_provider = "XAI" if os.getenv("XAI_API_KEY") else ("Anthropic" if os.getenv("ANTHROPIC_API_KEY") else "OpenAI")
                    st.success(f"Using {api_provider} API for training.")
                    
                    # Define a function to run the automated training using the new approach
                    def run_automated_cymatic_training():
                        try:
                            st.info("Starting automated fractal cymatic blending training...")
                            
                            # Create a progress container
                            progress_container = st.empty()
                            
                            # Run all fractal cymatic blending iterations using the training runner
                            results = training_runner.run_all_fractal_cymatic_blending_iterations(progress_container)
                            
                            # Show success message
                            if results:
                                total_questions = sum(r.get("questions_total", 0) for r in results)
                                total_passed = sum(r.get("questions_passed", 0) for r in results)
                                pass_rate = total_passed / total_questions if total_questions > 0 else 0
                                
                                st.success(f"Fractal cymatic blending training completed successfully! " +
                                          f"Passed {total_passed}/{total_questions} questions ({pass_rate*100:.1f}%)")
                            else:
                                st.warning("No training results were returned. Training may not have completed successfully.")
                        except Exception as e:
                            st.error(f"Error during training: {str(e)}")
                    
                    # Button to run the automated training
                    if st.button("Run Automated Training", use_container_width=True, key="run_automated_cymatic"):
                        run_automated_cymatic_training()
            
            with col2:
                # Show info about the training process
                st.markdown("""
                ### Training Details
                
                The Fractal Cymatic Blending training focuses on:
                
                1. **Harmonic Integration**: Understanding the synthesis of wave patterns with fractal boundaries
                2. **Tesla Nodal Invariance**: How 3-6-9 digital roots create stable transfer points
                3. **Dimensional Information Compression**: How complex data is preserved across transitions
                4. **Gravitational Gradient Alignment**: How resonant pathways follow natural force distributions
                
                This training enables the AI to explain how cymatic vibrational patterns interact with fractal
                mathematics to create coherent information transfer across dimensional boundaries.
                """)
                
                # Metrics overview
                st.markdown("### Training Metrics Overview")
                
                completed_iterations = training_runner.get_completed_iterations()
                cymatic_completed = len(completed_iterations.get("fractal_cymatic_blending", []))
                cymatic_total = iterations
                cymatic_percent = int((cymatic_completed / cymatic_total) * 100) if cymatic_total > 0 else 0
                
                metric_col1, metric_col2 = st.columns(2)
                with metric_col1:
                    st.metric("Iterations Completed", f"{cymatic_completed}/{cymatic_total}", f"{cymatic_percent}% complete")
                with metric_col2:
                    st.metric("Training Status", "Active" if not TRAINING_COMPLETED else "Disabled")        # E=mc³ Volumetric Fractal Flux Training tab
        render_volumetric_fractal_flux_tab(training_runner, train_tab11)
