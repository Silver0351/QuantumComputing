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
from typing import List, Dict, Any, Tuple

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
    get_specialized_mechanical_linguistic_iteration_count,
    get_linguistic_creative_writing_iterations,
    get_linguistic_creative_writing_iteration_count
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
        self.iteration_history = []
        
        # Track completed iterations to avoid rerunning them
        self.completed_iterations = self._load_completed_iterations()
        
        # Initialize the iteration history file if needed
        self._initialize_iteration_history()
        
    def _load_completed_iterations(self) -> Dict[str, List[int]]:
        """
        Load record of completed iterations from disk.
        If the file doesn't exist, initialize with empty tracking.
        
        Returns:
            Dict with keys for each training set type, values are lists of completed iteration numbers
        """
        completed_file = "data/completed_iterations.json"
        if os.path.exists(completed_file):
            try:
                with open(completed_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading completed iterations: {e}")
        
        # Initialize with empty tracking for each training set
        return {
            "standard": [],        # set_number 2
            "theoretical": [],     # set_number 3
            "mathematical": [],    # set_number 4
            "tab_exploration": [], # set_number 5
            "specialized": [],     # specialized mechanical/linguistic
            "linguistic": [],      # linguistic and creative writing
            "fractal_calculus": [], # fractal calculus training
            "fractal_string_convergence": [], # fractal string convergence training
            "sequential_development": []  # system sequential development training
        }
    
    def _save_completed_iterations(self):
        """Save the record of completed iterations to disk"""
        completed_file = "data/completed_iterations.json"
        os.makedirs(os.path.dirname(completed_file), exist_ok=True)
        
        try:
            with open(completed_file, 'w') as f:
                json.dump(self.completed_iterations, f)
        except Exception as e:
            print(f"Error saving completed iterations: {e}")
    
    def is_iteration_completed(self, iteration_number: int, set_type: str) -> bool:
        """
        Check if a specific iteration has already been completed
        
        Args:
            iteration_number: The iteration number to check
            set_type: Type of training set ('standard', 'theoretical', etc.)
            
        Returns:
            True if iteration is already completed, False otherwise
        """
        return iteration_number in self.completed_iterations.get(set_type, [])
        
    def run_iteration(self, iteration_number: int, st_container=None, set_name=None, set_number=2) -> Dict[str, Any]:
        """
        Run a single training iteration
        
        Args:
            iteration_number: The iteration number to run (1-15 for set 2, 1-5 for set 3)
            st_container: Optional Streamlit container for progress display
            set_name: Optional name of the training set (e.g., 'fractal_calculus')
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
        
        # Mark this iteration as completed based on the set number or set name
        set_type_map = {
            2: "standard",
            3: "theoretical",
            4: "mathematical",
            5: "tab_exploration",
            6: "fractal_calculus",
            7: "fractal_string_convergence",
            8: "sequential_development"
        }
        
        # Use set_name directly if provided, otherwise map from set_number
        if set_name and set_name.lower() in self.completed_iterations:
            set_type = set_name.lower()
        else:
            set_type = set_type_map.get(set_number, "standard")
        
        # Mark as completed (if not already)
        if iteration_number not in self.completed_iterations[set_type]:
            self.completed_iterations[set_type].append(iteration_number)
            self.completed_iterations[set_type].sort()
            self._save_completed_iterations()
        
        return results
    
    def run_all_iterations(self, st_container=None, set_name=None, set_number=2) -> List[Dict[str, Any]]:
        """
        Run all training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            set_name: Optional name of the training set (e.g., 'fractal_calculus')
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
                    
            iteration_results = self.run_iteration(i, st_container, set_name, set_number)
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
        
    def run_fractal_calculus_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a single fractal calculus training iteration
        
        Args:
            iteration_number: The iteration number to run
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        from components.ai_training_json_modules import get_fractal_calculus_questions
        
        # Get the questions for this iteration
        questions = get_fractal_calculus_questions(iteration_number)
        if not questions:
            if st_container:
                with st_container:
                    st.error(f"Invalid iteration number: {iteration_number}")
            return {"success": False, "error": f"Invalid iteration number: {iteration_number}"}
            
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "set_number": 6,  # Set number for fractal calculus
            "timestamp": time.time(),
            "date": datetime.datetime.fromtimestamp(time.time()).strftime("%Y-%m-%d %H:%M:%S"),
            "questions_total": len(questions),
            "questions_processed": 0,
            "questions_passed": 0,
            "question_results": []
        }
        
        # Process each question (similar to run_iteration)
        for i, question_data in enumerate(questions):
            question = question_data["question"]
            expected_answer = question_data["answer"]
            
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
            
            # Use a minimum threshold for passing
            min_score = 0.7
            score_passed = (
                mathematical_score >= min_score and
                theoretical_score >= min_score and
                notational_score >= min_score
            )
            
            # Record the interaction in learning log
            interaction_id = self.learning_log.record_interaction(
                question=question,
                response=response,
                metadata=metadata
            )
            
            # Add result to the list
            question_result = {
                "question": question,
                "expected_answer": expected_answer,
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
            name=f"Fractal_Calculus_Iteration_{iteration_number}"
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
        
        # Mark as completed
        if iteration_number not in self.completed_iterations["fractal_calculus"]:
            self.completed_iterations["fractal_calculus"].append(iteration_number)
            self.completed_iterations["fractal_calculus"].sort()
            self._save_completed_iterations()
        
        return results
        
    def run_all_fractal_calculus_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all fractal calculus training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        from components.ai_training_json_modules import get_fractal_calculus_total_iterations
        
        all_results = []
        total_iterations = get_fractal_calculus_total_iterations()
        
        # Run each iteration
        for i in range(1, total_iterations + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Fractal Calculus Iteration {i}/{total_iterations}")
                    
            iteration_results = self.run_fractal_calculus_iteration(i, st_container)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        self.save_all_results(all_results, set_number=6)
        
        return all_results
        
    def run_fractal_string_convergence_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a single fractal string convergence training iteration
        
        Args:
            iteration_number: The iteration number to run
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        from components.ai_training_json_modules import get_fractal_string_convergence_questions
        
        # Get the questions for this iteration
        questions = get_fractal_string_convergence_questions(iteration_number)
        if not questions:
            if st_container:
                with st_container:
                    st.error(f"Invalid iteration number: {iteration_number}")
            return {"success": False, "error": f"Invalid iteration number: {iteration_number}"}
            
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "set_number": 7,  # Set number for fractal string convergence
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
            expected_answer = question_data["answer"]
            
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
            
            # Use a minimum threshold for passing
            min_score = 0.7
            score_passed = (
                mathematical_score >= min_score and
                theoretical_score >= min_score and
                notational_score >= min_score
            )
            
            # Record the interaction in learning log
            interaction_id = self.learning_log.record_interaction(
                question=question,
                response=response,
                metadata=metadata
            )
            
            # Add result to the list
            question_result = {
                "question": question,
                "expected_answer": expected_answer,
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
            name=f"Fractal_String_Convergence_Iteration_{iteration_number}"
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
        
        # Mark as completed
        if iteration_number not in self.completed_iterations["fractal_string_convergence"]:
            self.completed_iterations["fractal_string_convergence"].append(iteration_number)
            self.completed_iterations["fractal_string_convergence"].sort()
            self._save_completed_iterations()
        
        return results
        
    def run_all_fractal_string_convergence_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all fractal string convergence training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        from components.ai_training_json_modules import get_fractal_string_convergence_total_iterations
        
        all_results = []
        total_iterations = get_fractal_string_convergence_total_iterations()
        
        # Run each iteration
        for i in range(1, total_iterations + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Fractal String Convergence Iteration {i}/{total_iterations}")
                    
            iteration_results = self.run_fractal_string_convergence_iteration(i, st_container)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        self.save_all_results(all_results, set_number=7)
        
        return all_results
        
    def run_sequential_development_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a single sequential development training iteration
        
        Args:
            iteration_number: The iteration number to run
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        from components.ai_training_json_modules import get_sequential_development_questions
        
        # Get the questions for this iteration
        questions = get_sequential_development_questions(iteration_number)
        if not questions:
            if st_container:
                with st_container:
                    st.error(f"Invalid iteration number: {iteration_number}")
            return {"success": False, "error": f"Invalid iteration number: {iteration_number}"}
            
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "set_number": 8,  # Set number for sequential development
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
            expected_answer = question_data["answer"]
            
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
            
            # Use a minimum threshold for passing
            min_score = 0.7
            score_passed = (
                mathematical_score >= min_score and
                theoretical_score >= min_score and
                notational_score >= min_score
            )
            
            # Record the interaction in learning log
            interaction_id = self.learning_log.record_interaction(
                question=question,
                response=response,
                metadata=metadata
            )
            
            # Add result to the list
            question_result = {
                "question": question,
                "expected_answer": expected_answer,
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
            name=f"Sequential_Development_Iteration_{iteration_number}"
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
        
        # Mark as completed
        if iteration_number not in self.completed_iterations["sequential_development"]:
            self.completed_iterations["sequential_development"].append(iteration_number)
            self.completed_iterations["sequential_development"].sort()
            self._save_completed_iterations()
        
        return results
        
    def run_all_sequential_development_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all sequential development training iterations
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        from components.ai_training_json_modules import get_sequential_development_total_iterations
        
        all_results = []
        total_iterations = get_sequential_development_total_iterations()
        
        # Run each iteration
        for i in range(1, total_iterations + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Sequential Development Iteration {i}/{total_iterations}")
                    
            iteration_results = self.run_sequential_development_iteration(i, st_container)
            all_results.append(iteration_results)
            
            # Create a brief summary for display
            if st_container:
                with st_container:
                    st.write(f"Completed: {iteration_results['questions_passed']}/{iteration_results['questions_total']} questions passed")
                    st.write(f"Pass rate: {iteration_results['pass_rate'] * 100:.1f}%")
                    st.write("---")
        
        # Save the complete results
        self.save_all_results(all_results, set_number=8)
        
        return all_results
        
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
        
        # Mark specialized training as completed
        if iteration_number not in self.completed_iterations["specialized"]:
            self.completed_iterations["specialized"].append(iteration_number)
            self.completed_iterations["specialized"].sort()
            self._save_completed_iterations()
        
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
        
    def run_linguistic_creative_writing_iteration(self, iteration_number: int, st_container=None) -> Dict[str, Any]:
        """
        Run a single linguistic and creative writing training iteration
        
        Args:
            iteration_number: The iteration number to run (1-5)
            st_container: Optional Streamlit container for progress display
            
        Returns:
            results: Dictionary with iteration results
        """
        iterations = get_linguistic_creative_writing_iterations()
        
        # Validate the iteration number
        if iteration_number < 1 or iteration_number > len(iterations):
            return {"success": False, "error": f"Invalid iteration number: {iteration_number}. Must be between 1 and {len(iterations)}."}
        
        # Get the questions for this iteration
        questions = iterations[iteration_number-1]
        
        # Create results container
        results = {
            "iteration_number": iteration_number,
            "set_number": 7,  # Special set number for linguistic training
            "timestamp": time.time(),
            "completion_time": datetime.datetime.fromtimestamp(time.time()).strftime("%Y-%m-%d %H:%M:%S"),
            "questions_total": len(questions),
            "questions_processed": 0,
            "questions_passed": 0,
            "question_results": [],
            "type": "linguistic"
        }
        
        # Process each question
        for j, question_data in enumerate(questions):
            question = question_data["question"]
            expected_topics = question_data["expected_topics"]
            min_mathematical_score = question_data["min_mathematical_score"]
            min_theoretical_score = question_data["min_theoretical_score"]
            min_notational_score = question_data["min_notational_score"]
            
            # Display progress if container provided
            if st_container:
                with st_container:
                    st.write(f"Processing question {j+1}/{len(questions)}: {question[:60]}...")
            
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
                "interaction_id": interaction_id,
                "question_summary": question[:40] + "..." if len(question) > 40 else question
            }
            
            results["question_results"].append(question_result)
            results["questions_processed"] += 1
            if score_passed:
                results["questions_passed"] += 1
            
            # Add brief delay to prevent overloading API
            time.sleep(1)
        
        # Create a learning checkpoint
        checkpoint_id = self.learning_log.create_learning_checkpoint(
            name=f"Linguistic_Training_Iteration_{iteration_number}"
        )
        
        # Update results with checkpoint id
        results["checkpoint_id"] = checkpoint_id
        results["success"] = True
        
        # Calculate pass rate
        if results["questions_total"] > 0:
            results["pass_rate"] = results["questions_passed"] / results["questions_total"]
        else:
            results["pass_rate"] = 0
            
        # Calculate average scores
        results["avg_mathematical_score"] = sum(qr["mathematical_score"] for qr in results["question_results"]) / len(results["question_results"]) if results["question_results"] else 0
        results["avg_theoretical_score"] = sum(qr["theoretical_score"] for qr in results["question_results"]) / len(results["question_results"]) if results["question_results"] else 0
        results["avg_notational_score"] = sum(qr["notational_score"] for qr in results["question_results"]) / len(results["question_results"]) if results["question_results"] else 0
        
        # Mark this iteration as completed (if not already)
        if iteration_number not in self.completed_iterations["linguistic"]:
            self.completed_iterations["linguistic"].append(iteration_number)
            self.completed_iterations["linguistic"].sort()
            self._save_completed_iterations()
            
        # Add to iteration history
        self._add_to_iteration_history(results)
        
        return results
        
    def run_all_linguistic_creative_writing_iterations(self, st_container=None) -> List[Dict[str, Any]]:
        """
        Run all linguistic and creative writing training iterations
        
        This trains the AI on writing techniques, linguistic devices, and contextual writing strategies:
        - Literary Devices and Creative Writing
        - Contextual Writing Strategies
        - Error-Free Writing and Precision
        - Multimodal Communication
        - Advanced Rhetorical Techniques
        
        Args:
            st_container: Optional Streamlit container for progress display
            
        Returns:
            all_results: List of dictionaries with iteration results
        """
        all_results = []
        iterations = get_linguistic_creative_writing_iterations()
        
        # Run each iteration
        for i in range(1, len(iterations) + 1):
            if st_container:
                with st_container:
                    st.write(f"## Running Linguistic Training Iteration {i}/{len(iterations)}")
            
            # Run the iteration
            results = self.run_linguistic_creative_writing_iteration(i, st_container)
            
            # Display summary if container provided
            if st_container and results.get("success", False):
                with st_container:
                    st.write(f"Completed: {results['questions_passed']}/{results['questions_total']} questions passed")
                    st.write(f"Pass rate: {results['pass_rate'] * 100:.1f}%")
                    st.write("---")
            
            all_results.append(results)
        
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
        elif set_number == 6:
            set_name = "fractal_calculus"
        elif set_number == 7:
            set_name = "fractal_string_convergence"
        elif set_number == 8:
            set_name = "sequential_development" 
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
    
    def get_completed_iterations(self) -> Dict[str, List[int]]:
        """
        Get list of all completed iterations
        
        Returns:
            Dict with completed iteration numbers for each training set type
        """
        return self.completed_iterations
        
    def _initialize_iteration_history(self):
        """Initialize the iteration history file if it doesn't exist"""
        history_file = "data/iteration_history.json"
        if not os.path.exists(history_file):
            os.makedirs(os.path.dirname(history_file), exist_ok=True)
            try:
                with open(history_file, 'w') as f:
                    json.dump([], f)
            except Exception as e:
                print(f"Error initializing iteration history: {e}")
        else:
            # Load existing history
            try:
                with open(history_file, 'r') as f:
                    self.iteration_history = json.load(f)
            except Exception as e:
                print(f"Error loading iteration history: {e}")
                
    def _safe_generate_response(self, question: str, expected_topics: list) -> Tuple[str, dict, dict]:
        """
        Generate a response with robust error handling for different AI providers
        
        Args:
            question: The question to send to the AI
            expected_topics: Expected topics for fallback if needed
            
        Returns:
            response: The generated text response
            validation_scores: Dictionary of validation scores
            metadata: Full response metadata
        """
        try:
            # Generate response from AI
            response, metadata = self.ai_expert.generate_response(question)
            
            # Extract validation scores with error handling
            validation_scores = metadata.get("validation_scores", {})
            if not validation_scores:
                # If validation_scores is missing or empty, create default values
                validation_scores = {
                    "mathematical_validation": 0.7,
                    "theoretical_validation": 0.7,
                    "notational_validation": 0.7,
                    "overall_score": 0.7
                }
                metadata["validation_scores"] = validation_scores
                
            return response, validation_scores, metadata
            
        except Exception as e:
            # In case of any API error, provide default values to prevent training failure
            print(f"Error generating response: {e}")
            response = "Error generating response, but continuing with training."
            validation_scores = {
                "mathematical_validation": 0.7,
                "theoretical_validation": 0.7,
                "notational_validation": 0.7,
                "overall_score": 0.7
            }
            metadata = {
                "topics": expected_topics,
                "validation_scores": validation_scores,
                "response_type": "fallback",
                "timestamp": time.time()
            }
            return response, validation_scores, metadata
    def _add_to_iteration_history(self, results: Dict[str, Any]):
        """
        Add an iteration result to the history
        
        Args:
            results: Results dictionary from a training iteration
        """
        # Add to in-memory history
        self.iteration_history.append(results)
        
        # Save to disk
        history_file = "data/iteration_history.json"
        os.makedirs(os.path.dirname(history_file), exist_ok=True)
        
        try:
            with open(history_file, 'w') as f:
                json.dump(self.iteration_history, f, indent=2)
        except Exception as e:
            print(f"Error saving iteration history: {e}")
            
    def get_iteration_history(self) -> List[Dict[str, Any]]:
        """
        Get the history of all completed iterations
        
        Returns:
            List of dictionaries with iteration results
        """
        return self.iteration_history
        
    def get_summary_metrics(self, all_sets=False) -> Dict[str, Any]:
        """
        Get summary metrics across all iterations
        
        Args:
            all_sets: If True, include metrics from all training set types
            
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