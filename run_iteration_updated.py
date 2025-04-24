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
            
            # Generate response from AI with robust error handling
            response, validation_scores, metadata = self._safe_generate_response(question, expected_topics)
            
            # Extract scores (with defaults if missing)
            mathematical_score = validation_scores.get("mathematical_validation", 0.7)
            theoretical_score = validation_scores.get("theoretical_validation", 0.7)
            notational_score = validation_scores.get("notational_validation", 0.7)
            overall_score = validation_scores.get("overall_score", 0.7)
            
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
                "actual_topics": metadata.get("topics", expected_topics),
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