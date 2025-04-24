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
from typing import List, Dict, Any

from components.training_runner import get_training_runner
from components.ai_training_iterations import get_training_iteration, get_theoretical_training_iterations

def render_ai_training_tab():
    """Render the AI Training interface"""
    
    # Global flag to indicate that training has been completed
    # Setting this to True will disable all training controls
    TRAINING_COMPLETED = True
    st.title("🧠 AI Training System")
    
    # Description of the training system
    st.markdown("""
    This page allows you to run training iterations that enhance the AI's understanding
    of our specialized domain. Each iteration consists of carefully crafted questions
    that test the AI's knowledge across mathematical, theoretical, and notational domains.
    
    The training system includes two sets of training iterations:
    - **Standard Set**: 20 iterations covering the core framework concepts
    - **Theoretical Innovation Set**: 10 iterations focused on groundbreaking theoretical concepts
    
    The training process:
    1. Sends specialized questions to the AI Expert Assistant
    2. Verifies responses against expected validation thresholds
    3. Records interactions in the learning log
    4. Creates learning checkpoints after each iteration
    5. Analyzes performance metrics across all iterations
    """)
    
    # Get the training runner
    training_runner = get_training_runner()
    
    # Create tabs for different training functions
    tab1, tab2, tab3 = st.tabs(["🚀 Run Training", "📊 Results Analysis", "🔍 Iteration Details"])
    
    # Run Training tab
    with tab1:
        st.subheader("Run Training Iterations")
        
        # Create sub-tabs for different training sets
        train_tab1, train_tab2, train_tab3, train_tab4 = st.tabs([
            "Standard Training", 
            "Theoretical Innovation", 
            "Mathematical Validation", 
            "Tab Exploration"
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
                elif st.button("Run Single Iteration", use_container_width=True, key="run_standard_single"):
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
                elif st.button("Run All Standard Iterations", use_container_width=True, key="run_all_standard"):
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
                elif st.button("Run Single Iteration", use_container_width=True, key="run_theoretical_single"):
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
                elif st.button("Run All Theoretical Iterations", use_container_width=True, key="run_all_theoretical"):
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
                elif st.button("Run Single Iteration", use_container_width=True, key="run_mathematical_single"):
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
                    
                    # Show a summary of all tabs covered
                    st.markdown("### Complete Tab Coverage")
                    st.success(f"Successfully completed training across all {round(metrics['total_questions']/3)} application tabs!")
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
    
    # Results Analysis tab
    with tab2:
        st.subheader("Training Results Analysis")
        
        # Get metrics
        metrics = training_runner.get_summary_metrics()
        
        if metrics["total_questions"] == 0:
            st.info("No training results available. Run training iterations in the 'Run Training' tab.")
        else:
            # Display overall metrics
            st.markdown("### Overall Metrics")
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Iterations", metrics["total_iterations"])
            with col2:
                st.metric("Total Questions", metrics["total_questions"])
            with col3:
                st.metric("Questions Passed", metrics["total_passed"])
            with col4:
                st.metric("Pass Rate", f"{metrics['overall_pass_rate'] * 100:.1f}%")
            
            # Show score breakdown
            st.markdown("### Score Breakdown")
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Mathematical", f"{metrics['avg_mathematical_score']:.2f}")
            with col2:
                st.metric("Theoretical", f"{metrics['avg_theoretical_score']:.2f}")
            with col3:
                st.metric("Notational", f"{metrics['avg_notational_score']:.2f}")
            with col4:
                st.metric("Overall", f"{metrics['avg_overall_score']:.2f}")
            
            # Create visualization of scores
            st.markdown("### Domain Score Visualization")
            
            # Prepare data for radar chart
            categories = ['Mathematical', 'Theoretical', 'Notational', 'Overall']
            values = [
                metrics['avg_mathematical_score'],
                metrics['avg_theoretical_score'],
                metrics['avg_notational_score'],
                metrics['avg_overall_score']
            ]
            
            # Create radar chart
            fig = go.Figure()
            
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=categories,
                fill='toself',
                name='Average Score'
            ))
            
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        range=[0, 1]
                    )),
                showlegend=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Load all results for iteration comparison
            all_results = []
            for i in range(1, 21):  # Supporting max 20 iterations
                result = training_runner.load_iteration_results(i)
                if result.get("success", False):
                    all_results.append(result)
            
            if all_results:
                # Prepare data for comparison chart
                iteration_numbers = []
                mathematical_scores = []
                theoretical_scores = []
                notational_scores = []
                pass_rates = []
                
                for result in all_results:
                    iter_num = result.get("iteration_number", 0)
                    iteration_numbers.append(iter_num)
                    
                    # Calculate average scores for this iteration
                    math_scores = [qr.get("mathematical_score", 0) for qr in result.get("question_results", [])]
                    theo_scores = [qr.get("theoretical_score", 0) for qr in result.get("question_results", [])]
                    nota_scores = [qr.get("notational_score", 0) for qr in result.get("question_results", [])]
                    
                    mathematical_scores.append(sum(math_scores) / len(math_scores) if math_scores else 0)
                    theoretical_scores.append(sum(theo_scores) / len(theo_scores) if theo_scores else 0)
                    notational_scores.append(sum(nota_scores) / len(nota_scores) if nota_scores else 0)
                    
                    pass_rates.append(result.get("pass_rate", 0) * 100)
                
                # Create comparison chart
                st.markdown("### Score Comparison by Iteration")
                
                # Create a DataFrame for plotting
                comparison_data = pd.DataFrame({
                    "Iteration Number": iteration_numbers,
                    "Mathematical": mathematical_scores,
                    "Theoretical": theoretical_scores,
                    "Notational": notational_scores,
                    "Pass Rate (%)": pass_rates
                })
                
                fig = go.Figure()
                
                fig.add_trace(go.Scatter(
                    x=comparison_data["Iteration Number"],
                    y=comparison_data["Mathematical"],
                    mode='lines+markers',
                    name='Mathematical'
                ))
                
                fig.add_trace(go.Scatter(
                    x=comparison_data["Iteration Number"],
                    y=comparison_data["Theoretical"],
                    mode='lines+markers',
                    name='Theoretical'
                ))
                
                fig.add_trace(go.Scatter(
                    x=comparison_data["Iteration Number"],
                    y=comparison_data["Notational"],
                    mode='lines+markers',
                    name='Notational'
                ))
                
                fig.add_trace(go.Scatter(
                    x=comparison_data["Iteration Number"],
                    y=comparison_data["Pass Rate (%)"],
                    mode='lines+markers',
                    name='Pass Rate (%)',
                    yaxis='y2'
                ))
                
                fig.update_layout(
                    title='Score Comparison by Iteration',
                    xaxis=dict(title='Iteration Number'),
                    yaxis=dict(title='Average Score', range=[0, 1]),
                    yaxis2=dict(
                        title='Pass Rate (%)',
                        range=[0, 100],
                        overlaying='y',
                        side='right'
                    ),
                    legend=dict(x=0.01, y=0.99),
                    height=500
                )
                
                st.plotly_chart(fig, use_container_width=True)
    
    # Iteration Details tab
    with tab3:
        st.subheader("Iteration Details")
        
        # Iteration selector
        iteration_number = st.number_input(
            "Select Iteration", 
            min_value=1, 
            max_value=20, 
            value=1,
            key="iteration_selector"
        )
        
        # Load the iteration details
        results = training_runner.load_iteration_results(iteration_number)
        
        if not results.get("success", False):
            st.info(f"No results available for iteration {iteration_number}. Run this iteration in the 'Run Training' tab.")
        else:
            # Show iteration summary
            st.markdown(f"### Iteration {iteration_number} Summary")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Questions", results["questions_total"])
            with col2:
                st.metric("Passed", results["questions_passed"])
            with col3:
                st.metric("Pass Rate", f"{results['pass_rate'] * 100:.1f}%")
            
            # Show question details
            st.markdown("### Question Details")
            
            for i, qr in enumerate(results.get("question_results", [])):
                with st.expander(f"Question {i+1}: {qr['question'][:80]}...", expanded=(i==0)):
                    st.write(f"**Question:** {qr['question']}")
                    
                    # Display scores
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        math_color = "green" if qr["mathematical_score"] >= qr["min_mathematical_score"] else "red"
                        st.markdown(f"**Mathematical Score:** <span style='color:{math_color};'>{qr['mathematical_score']:.2f}</span> (min: {qr['min_mathematical_score']:.2f})", unsafe_allow_html=True)
                    
                    with col2:
                        theo_color = "green" if qr["theoretical_score"] >= qr["min_theoretical_score"] else "red"
                        st.markdown(f"**Theoretical Score:** <span style='color:{theo_color};'>{qr['theoretical_score']:.2f}</span> (min: {qr['min_theoretical_score']:.2f})", unsafe_allow_html=True)
                    
                    with col3:
                        nota_color = "green" if qr["notational_score"] >= qr["min_notational_score"] else "red"
                        st.markdown(f"**Notational Score:** <span style='color:{nota_color};'>{qr['notational_score']:.2f}</span> (min: {qr['min_notational_score']:.2f})", unsafe_allow_html=True)
                    
                    # Display pass status
                    pass_status = "✅ Passed" if qr["passed"] else "❌ Failed"
                    st.markdown(f"**Status:** {pass_status}")
                    
                    # Display topics
                    st.markdown("**Expected Topics:**")
                    st.write(", ".join(qr["expected_topics"]))
                    
                    st.markdown("**Actual Topics:**")
                    st.write(", ".join([t.replace("_", " ") for t in qr["actual_topics"]]))
            
            # Show iteration date
            st.caption(f"Iteration completed on: {results.get('date', 'Unknown')}")
            st.caption(f"Checkpoint ID: {results.get('checkpoint_id', 'None')}")