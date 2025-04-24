"""
Training Runner - Execute training iterations to improve AI knowledge

This module provides functionality to run training iterations that enhance
the AI's understanding of our specialized domain. It uses the predefined
training iterations and the AI's verification system to create learning
checkpoints.
"""

import streamlit as st
import time
import datetime
import random
import json
import os
from typing import List, Dict, Any

# Import our components
from components.ai_core import get_ai_expert
from components.learning_log import get_learning_log
from components.ai_training_iterations import (
    get_advanced_training_iterations, 
    get_theoretical_training_iterations,
    get_training_iteration,
    get_tab_exploration_iterations,
    get_tab_exploration_iteration_count,
    get_specialized_mechanical_linguistic_iterations,
    get_specialized_mechanical_linguistic_iteration_count
)

class TrainingRunner:
    """
    System for executing training iterations to improve AI understanding
    """
    
    def __init__(self):
        """Initialize the training runner"""
        self.ai_expert = get_ai_expert()
        self.learning_log = get_learning_log()
        self.training_iterations = get_advanced_training_iterations()
        self.theoretical_iterations = get_theoretical_training_iterations()
        self.current_results = []
        
    def run_iteration(self, iteration_number: int, st_container=None, set_number=2) -> Dict[str, Any]:
        """
        Run a single training iteration
        
        Args:
            iteration_number: The iteration number to run (1-15 for set 2, 1-5 for set 3)
            st_container: Optional Streamlit container for progress display
            set_number: Which training set to use (2=standard, 3=theoretical innovation)
            
        Returns:
            results: Dictionary with iteration results
        """
        # Get the questions for this iteration
        questions = get_training_iteration(iteration_number, set_number)
        if not questions:
            return {"success": False, "error": f"Invalid iteration number: {iteration_number} for set {set_number}"}
        
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "timestamp": time.time(),
            "date": datetime.datetime.fromtimestamp(time.time()).strftime("%Y-%m-%d %H:%M:%S"),
            "questions_total": len(questions),
            "questions_processed": 0,
            "questions_passed": 0,
            "question_results": []
        }
        
        # Process each question
        for i, question_data in enumerate(questions):
            question = question_data["question"]
            expected_topics = question_data["expected_topics"]
            min_mathematical_score = question_data["min_mathematical_score"]
            min_theoretical_score = question_data["min_theoretical_score"]
            min_notational_score = question_data["min_notational_score"]
            
            # Display progress if container provided
            if st_container:
                with st_container:
                    st.write(f"Processing question {i+1}/{len(questions)}: {question[:60]}...")
            
            # Generate response from AI
            response, metadata = self.ai_expert.generate_response(question)
            
            # Extract validation scores
            validation_scores = metadata["validation_scores"]
            mathematical_score = validation_scores["mathematical_validation"]
            theoretical_score = validation_scores["theoretical_validation"]
            notational_score = validation_scores["notational_validation"]
            overall_score = validation_scores["overall_score"]
            
            # Check if the scores meet the minimum requirements
            score_passed = (
                mathematical_score >= min_mathematical_score and
                theoretical_score >= min_theoretical_score and
                notational_score >= min_notational_score
            )
            
            # Get verification data if available
            verification = None
            if "verification" in validation_scores:
                verification = validation_scores["verification"]
            
            # Record the interaction in learning log
            interaction_id = self.learning_log.record_interaction(
                question=question,
                response=response,
                metadata=metadata,
                verification=verification
            )
            
            # Add result to the list
            question_result = {
                "question": question,
                "expected_topics": expected_topics,
                "actual_topics": metadata["topics"],
                "min_mathematical_score": min_mathematical_score,
                "min_theoretical_score": min_theoretical_score,
                "min_notational_score": min_notational_score,
                "mathematical_score": mathematical_score,
                "theoretical_score": theoretical_score,
                "notational_score": notational_score,
                "overall_score": overall_score,
                "passed": score_passed,
                "interaction_id": interaction_id
            }
            
            results["question_results"].append(question_result)
            results["questions_processed"] += 1
            if score_passed:
                results["questions_passed"] += 1
            
            # Add brief delay to prevent overloading API
            time.sleep(1)
        
        # Create a learning checkpoint
        checkpoint_id = self.learning_log.create_learning_checkpoint(
            name=f"Training_Iteration_{iteration_number}"
        )
        
        # Update results with checkpoint id
        results["checkpoint_id"] = checkpoint_id
        results["success"] = True
        
        # Calculate pass rate
        if results["questions_total"] > 0:
            results["pass_rate"] = results["questions_passed"] / results["questions_total"]
        else:
            results["pass_rate"] = 0
        
        # Save the results
        self.save_iteration_results(iteration_number, results)
        
        return results
    
    def run_all_iterations(self, st_container=None, set_number=2) -> List[Dict[str, Any]]:
        """
        Run all training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            set_number: Which training set to use (2=standard, 3=theoretical innovation, 4=mathematical validation)
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        all_results = []
        
        # Determine which training set to use
        if set_number == 2:
            iterations_set = self.training_iterations
            set_name = "Standard"
        elif set_number == 3:
            iterations_set = self.theoretical_iterations
            set_name = "Theoretical Innovation"
        elif set_number == 4:
            # Get all mathematical validation iterations
            from components.ai_training_iterations import get_mathematical_validation_iterations
            iterations_set = get_mathematical_validation_iterations()
            set_name = "Mathematical Validation"
        else:
            if st_container:
                with st_container:
                    st.error(f"Invalid training set number: {set_number}")
            return []
        
        # Run each iteration
        for i in range(1, len(iterations_set) + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running {set_name} Iteration {i}/{len(iterations_set)}")
                    
            iteration_results = self.run_iteration(i, st_container, set_number)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        self.save_all_results(all_results, set_number)
        
        # Store in current results
        self.current_results = all_results
        
        return all_results
        
    def run_theoretical_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all theoretical innovation training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        return self.run_all_iterations(st_container, set_number=3)
        
    def run_mathematical_validations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all mathematical proof validation iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        return self.run_all_iterations(st_container, set_number=4)
        
    def run_tab_exploration_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a single tab exploration training iteration
        
        Args:
            iteration_number: The iteration number to run
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        return self.run_iteration(iteration_number, st_container, set_number=5)
        
    def run_specialized_mechanical_linguistic_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a specialized training iteration focused on mechanical engineering and linguistic contexts
        
        Args:
            iteration_number: The iteration number to run (1-5)
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        # Get the specialized questions for this iteration
        specialized_iterations = get_specialized_mechanical_linguistic_iterations()
        
        if iteration_number < 1 or iteration_number > len(specialized_iterations):
            if st_container:
                with st_container:
                    st.error(f"Invalid iteration number: {iteration_number}. Must be between 1 and {len(specialized_iterations)}")
            return {"success": False, "error": f"Invalid iteration number: {iteration_number}"}
            
        questions = specialized_iterations[iteration_number - 1]
        
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "timestamp": time.time(),
            "date": datetime.datetime.fromtimestamp(time.time()).strftime("%Y-%m-%d %H:%M:%S"),
            "questions_total": len(questions),
            "questions_processed": 0,
            "questions_passed": 0,
            "question_results": []
        }
        
        # Process each question
        for i, question_data in enumerate(questions):
            question = question_data["question"]
            expected_topics = question_data["expected_topics"]
            min_mathematical_score = question_data["min_mathematical_score"]
            min_theoretical_score = question_data["min_theoretical_score"]
            min_notational_score = question_data["min_notational_score"]
            
            # Display progress if container provided
            if st_container:
                with st_container:
                    st.write(f"Processing question {i+1}/{len(questions)}: {question[:60]}...")
            
            # Generate response from AI
            response, metadata = self.ai_expert.generate_response(question)
            
            # Extract validation scores
            validation_scores = metadata["validation_scores"]
            mathematical_score = validation_scores["mathematical_validation"]
            theoretical_score = validation_scores["theoretical_validation"]
            notational_score = validation_scores["notational_validation"]
            overall_score = validation_scores["overall_score"]
            
            # Check if the scores meet the minimum requirements
            score_passed = (
                mathematical_score >= min_mathematical_score and
                theoretical_score >= min_theoretical_score and
                notational_score >= min_notational_score
            )
            
            # Get verification data if available
            verification = None
            if "verification" in validation_scores:
                verification = validation_scores["verification"]
            
            # Record the interaction in learning log
            interaction_id = self.learning_log.record_interaction(
                question=question,
                response=response,
                metadata=metadata,
                verification=verification
            )
            
            # Add result to the list
            question_result = {
                "question": question,
                "expected_topics": expected_topics,
                "actual_topics": metadata["topics"],
                "min_mathematical_score": min_mathematical_score,
                "min_theoretical_score": min_theoretical_score,
                "min_notational_score": min_notational_score,
                "mathematical_score": mathematical_score,
                "theoretical_score": theoretical_score,
                "notational_score": notational_score,
                "overall_score": overall_score,
                "passed": score_passed,
                "interaction_id": interaction_id
            }
            
            results["question_results"].append(question_result)
            results["questions_processed"] += 1
            if score_passed:
                results["questions_passed"] += 1
            
            # Add brief delay to prevent overloading API
            time.sleep(1)
        
        # Create a learning checkpoint
        checkpoint_id = self.learning_log.create_learning_checkpoint(
            name=f"Specialized_Training_Iteration_{iteration_number}"
        )
        
        # Update results with checkpoint id
        results["checkpoint_id"] = checkpoint_id
        results["success"] = True
        
        # Calculate pass rate
        if results["questions_total"] > 0:
            results["pass_rate"] = results["questions_passed"] / results["questions_total"]
        else:
            results["pass_rate"] = 0
        
        # Save the results
        self.save_iteration_results(iteration_number, results, specialized=True)
        
        return results
    
    def run_all_tab_exploration_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all tab exploration training iterations
        
        This systematically trains the AI on all tabs in the application,
        with each iteration focusing on 5 different tabs (15 questions total).
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        # Get all tab exploration iterations
        tab_iterations = get_tab_exploration_iterations()
        all_results = []
        
        # Run each iteration
        for i in range(1, len(tab_iterations) + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Tab Exploration Iteration {i}/{len(tab_iterations)}")
                    st.write(f"Training on tabs {(i-1)*5 + 1}-{min(i*5, len(tab_iterations)*5)}")
                    
            iteration_results = self.run_tab_exploration_iteration(i, st_container)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        self.save_all_results(all_results, set_number=5)
        
        # Store in current results
        self.current_results = all_results
        
        return all_results
        
    def run_all_specialized_mechanical_linguistic_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all specialized mechanical and linguistic training iterations
        
        This trains the AI on specific tabs from a mechanical engineering, chemistry, 
        psychology, and linguistic perspective to provide proper context for:
        - Krebs Engine tab
        - Triple Hybrid Engine tab 
        - Engine Performance tab
        - Multilingual Translation tab
        - Pixie Stick Analysis tab (with Roko's Basilisk elements)
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        # Get all specialized iterations
        specialized_iterations = get_specialized_mechanical_linguistic_iterations()
        iteration_count = get_specialized_mechanical_linguistic_iteration_count()
        all_results = []
        
        # Create mapping of iteration numbers to descriptions
        iteration_descriptions = {
            1: "Krebs Engine Mechanical Analysis",
            2: "Triple Hybrid Engine Analysis",
            3: "Engine Performance Metrics",
            4: "Multilingual Translation Linguistic Analysis",
            5: "Pixie Stick Analysis with Psychological & Roko's Basilisk Elements"
        }
        
        # Run each iteration
        for i in range(1, iteration_count + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Specialized Training Iteration {i}/{iteration_count}")
                    st.write(f"Context: {iteration_descriptions.get(i, 'Specialized Training')}")
                    
            iteration_results = self.run_specialized_mechanical_linguistic_iteration(i, st_container)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        # Create directory if it doesn't exist
        os.makedirs("./data/training_results", exist_ok=True)
        
        # Save the results
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"./data/training_results/all_results_specialized_mechanical_linguistic_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(all_results, f, indent=2)
        
        # Store in current results
        self.current_results = all_results
        
        return all_results
    
    def save_iteration_results(self, iteration_number: int, results: Dict[str, Any], specialized=False) -> None:
        """
        Save iteration results to disk
        
        Args:
            iteration_number: The iteration number
            results: Results dictionary
            specialized: Whether this is a specialized training iteration
        """
        # Create directory if it doesn't exist
        os.makedirs("./data/training_results", exist_ok=True)
        
        # Save the results
        if specialized:
            filename = f"./data/training_results/specialized_iteration_{iteration_number}_results.json"
        else:
            filename = f"./data/training_results/iteration_{iteration_number}_results.json"
            
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
    
    def save_all_results(self, all_results: List[Dict[str, Any]], set_number=2) -> None:
        """
        Save all iteration results to disk
        
        Args:
            all_results: List of result dictionaries
            set_number: Which training set was used:
                      - 2 = standard
                      - 3 = theoretical innovation
                      - 4 = mathematical validation
                      - 5 = tab exploration
        """
        # Create directory if it doesn't exist
        os.makedirs("./data/training_results", exist_ok=True)
        
        # Determine set name for filename
        if set_number == 2:
            set_name = "standard"
        elif set_number == 3:
            set_name = "theoretical"
        elif set_number == 4:
            set_name = "mathematical"
        elif set_number == 5:
            set_name = "tab_exploration"
        else:
            set_name = "unknown"
        
        # Save the results
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"./data/training_results/all_results_{set_name}_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(all_results, f, indent=2)
    
    def load_iteration_results(self, iteration_number: int) -> Dict[str, Any]:
        """
        Load iteration results from disk
        
        Args:
            iteration_number: The iteration number
            
        Returns:
            results: Results dictionary
        """
        filename = f"./data/training_results/iteration_{iteration_number}_results.json"
        try:
            with open(filename, 'r') as f:
                return json.load(f)
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_summary_metrics(self) -> Dict[str, Any]:
        """
        Get summary metrics across all iterations
        
        Returns:
            metrics: Dictionary with summary metrics
        """
        if not self.current_results:
            # Try to load results from disk
            all_results = []
            for i in range(1, len(self.training_iterations) + 1):
                result = self.load_iteration_results(i)
                if result.get("success", False):
                    all_results.append(result)
            
            self.current_results = all_results
            
        if not self.current_results:
            return {
                "total_iterations": 0,
                "total_questions": 0,
                "total_passed": 0,
                "overall_pass_rate": 0,
                "avg_mathematical_score": 0,
                "avg_theoretical_score": 0,
                "avg_notational_score": 0,
                "avg_overall_score": 0
            }
        
        # Calculate metrics
        total_iterations = len(self.current_results)
        total_questions = sum(r.get("questions_total", 0) for r in self.current_results)
        total_passed = sum(r.get("questions_passed", 0) for r in self.current_results)
        
        # Calculate average scores
        mathematical_scores = []
        theoretical_scores = []
        notational_scores = []
        overall_scores = []
        
        for result in self.current_results:
            for qr in result.get("question_results", []):
                mathematical_scores.append(qr.get("mathematical_score", 0))
                theoretical_scores.append(qr.get("theoretical_score", 0))
                notational_scores.append(qr.get("notational_score", 0))
                overall_scores.append(qr.get("overall_score", 0))
        
        avg_mathematical = sum(mathematical_scores) / len(mathematical_scores) if mathematical_scores else 0
        avg_theoretical = sum(theoretical_scores) / len(theoretical_scores) if theoretical_scores else 0
        avg_notational = sum(notational_scores) / len(notational_scores) if notational_scores else 0
        avg_overall = sum(overall_scores) / len(overall_scores) if overall_scores else 0
        
        # Calculate overall pass rate
        overall_pass_rate = total_passed / total_questions if total_questions > 0 else 0
        
        return {
            "total_iterations": total_iterations,
            "total_questions": total_questions,
            "total_passed": total_passed,
            "overall_pass_rate": overall_pass_rate,
            "avg_mathematical_score": avg_mathematical,
            "avg_theoretical_score": avg_theoretical,
            "avg_notational_score": avg_notational,
            "avg_overall_score": avg_overall
        }

# Create a singleton instance
_training_runner = None

def get_training_runner():
    """Get or create the global TrainingRunner instance"""
    global _training_runner
    if _training_runner is None:
        _training_runner = TrainingRunner()
    return _training_runner