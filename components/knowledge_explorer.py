"""
Interactive Quantum Tutor - Learning System with Knowledge Explorer

This module provides a comprehensive tutorial interface that functions as both:
1. A knowledge explorer for the 231 training questions organized by categories
2. An interactive tutor with adaptive learning paths and guided explanations
3. A system that uses metaphors and analogies to explain complex concepts

The tutor leverages our AI's deep understanding of our specialized domain to 
provide intuitive explanations with concrete examples that make abstract concepts 
accessible and builds progressive learning paths from foundational to advanced topics.
"""

import streamlit as st
import pandas as pd
import random
from typing import List, Dict, Any, Tuple
import json
import os

# Import our components
from components.ai_training_iterations import (
    get_advanced_training_iterations,
    get_theoretical_training_iterations,
    get_mathematical_validation_iterations
)
from components.ai_core import get_ai_expert
from components.response_verifier import get_response_verifier
from components.learning_log import get_learning_log

class QuantumTutor:
    """
    Interactive tutoring system that combines knowledge exploration with
    guided learning paths, adaptive explanations, and intuitive metaphors
    to help users understand our complex theoretical framework
    """
    
    def __init__(self):
        """Initialize the knowledge explorer"""
        self.ai_expert = get_ai_expert()
        self.verifier = get_response_verifier()
        self.learning_log = get_learning_log()
        
        # Load all training questions
        self.standard_iterations = get_advanced_training_iterations()
        self.theoretical_iterations = get_theoretical_training_iterations()
        self.mathematical_iterations = get_mathematical_validation_iterations()
        
        # Extract all questions with metadata
        self.all_questions = self._extract_all_questions()
        
        # Create topic mapping
        self.topics = self._extract_topics()
        
        # Load cached responses if available
        self.cached_responses = self._load_cached_responses()
    
    def _extract_all_questions(self) -> List[Dict[str, Any]]:
        """Extract all questions with their metadata"""
        all_questions = []
        
        # Process standard iterations
        for i, iteration in enumerate(self.standard_iterations):
            for question_data in iteration:
                question_info = {
                    "question": question_data["question"],
                    "expected_topics": question_data["expected_topics"],
                    "min_mathematical_score": question_data.get("min_mathematical_score", 0.8),
                    "min_theoretical_score": question_data.get("min_theoretical_score", 0.8),
                    "min_notational_score": question_data.get("min_notational_score", 0.8),
                    "set": "Standard",
                    "iteration": i + 1,
                    "category": self._categorize_question(question_data["question"])
                }
                all_questions.append(question_info)
        
        # Process theoretical iterations
        for i, iteration in enumerate(self.theoretical_iterations):
            for question_data in iteration:
                question_info = {
                    "question": question_data["question"],
                    "expected_topics": question_data["expected_topics"],
                    "min_mathematical_score": question_data.get("min_mathematical_score", 0.8),
                    "min_theoretical_score": question_data.get("min_theoretical_score", 0.8),
                    "min_notational_score": question_data.get("min_notational_score", 0.8),
                    "set": "Theoretical Innovation",
                    "iteration": i + 1,
                    "category": self._categorize_question(question_data["question"])
                }
                all_questions.append(question_info)
        
        # Process mathematical iterations
        for i, iteration in enumerate(self.mathematical_iterations):
            for question_data in iteration:
                question_info = {
                    "question": question_data["question"],
                    "expected_topics": question_data["expected_topics"],
                    "min_mathematical_score": question_data.get("min_mathematical_score", 0.8),
                    "min_theoretical_score": question_data.get("min_theoretical_score", 0.8),
                    "min_notational_score": question_data.get("min_notational_score", 0.8),
                    "set": "Mathematical Validation",
                    "iteration": i + 1,
                    "category": self._categorize_question(question_data["question"])
                }
                all_questions.append(question_info)
        
        return all_questions
    
    def _categorize_question(self, question: str) -> str:
        """
        Automatically categorize a question based on its content
        """
        # Dictionary mapping keywords to categories
        category_keywords = {
            "N·O·D·V Framework": ["nodv", "note", "octave", "duration", "velocity", "musical notation", "quaternary"],
            "N·O·D·V·A·R Extension": ["nodvar", "azimuth", "radius", "extension", "fractal divergence"],
            "Tesla Patterns": ["tesla", "369", "3,6,9", "nodal properties", "oscillation"],
            "DR9 Convergence": ["dr9", "digital root", "convergent", "convergence"],
            "Golden Ratio": ["golden ratio", "phi", "φ", "maximum coherence"],
            "Harmonic Gradient": ["harmonic gradient", "gradient flow", "harmonics"],
            "Gravitational Models": ["gravitational", "gravity", "minimum energy"],
            "Fractal Systems": ["fractal", "self-similar", "depth", "recursive"],
            "Toroidal Structures": ["toroidal", "torus", "structure"],
            "Temporal Resolution": ["temporal resolution", "time step", "adaptive", "time"],
            "Logarithmic Mapping": ["logarithmic", "mapping", "coherence"],
            "9-fold Symmetry": ["9-fold", "symmetry", "40°", "azimuthal angles"],
            "Transformation Matrices": ["transformation", "matrix", "formula", "[T]", "bidirectional"],
            "Mathematical Proofs": ["prove", "theorem", "proof", "mathematical calculus theorem"],
            "Holographic Encoding": ["holographic", "hologram", "encoding"],
            "Quantum Integration": ["quantum", "qubit", "entanglement"],
            "Musical Calculus": ["musical calculus", "musical", "harmony"]
        }
        
        # Check for keywords in the question
        for category, keywords in category_keywords.items():
            for keyword in keywords:
                if keyword.lower() in question.lower():
                    return category
        
        # Default category if no match found
        return "General Concepts"
    
    def _extract_topics(self) -> Dict[str, List[str]]:
        """Extract unique topics from all questions"""
        topics = {}
        
        for question_info in self.all_questions:
            category = question_info["category"]
            if category not in topics:
                topics[category] = []
            
            # Extract key topics from the question
            question = question_info["question"]
            expected_topics = question_info["expected_topics"]
            
            # Add to topics list for this category
            for topic in expected_topics:
                formatted_topic = topic.replace("_", " ").title()
                if formatted_topic not in topics[category]:
                    topics[category].append(formatted_topic)
        
        return topics
    
    def _load_cached_responses(self) -> Dict[str, Dict[str, Any]]:
        """Load cached responses from disk"""
        cache_file = "./data/knowledge_explorer_cache.json"
        
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r') as f:
                    return json.load(f)
            except Exception:
                return {}
        else:
            return {}
    
    def _save_response_to_cache(self, question: str, response_data: Dict[str, Any]) -> None:
        """Save a response to the cache"""
        cache_file = "./data/knowledge_explorer_cache.json"
        
        # Create directory if it doesn't exist
        os.makedirs("./data", exist_ok=True)
        
        # Load existing cache
        cached_responses = self._load_cached_responses()
        
        # Add new response
        cached_responses[question] = response_data
        
        # Save back to disk
        with open(cache_file, 'w') as f:
            json.dump(cached_responses, f, indent=2)
        
        # Update in-memory cache
        self.cached_responses = cached_responses
    
    def get_question_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get all questions in a specific category"""
        return [q for q in self.all_questions if q["category"] == category]
    
    def get_categories(self) -> List[str]:
        """Get all available categories"""
        return sorted(list(self.topics.keys()))
    
    def get_topics_for_category(self, category: str) -> List[str]:
        """Get all topics for a specific category"""
        return sorted(self.topics.get(category, []))
    
    def generate_expert_response(self, question: str, use_cache: bool = True, 
                               learning_level: str = "intermediate",
                               use_analogies: bool = True) -> Tuple[str, Dict[str, Any]]:
        """
        Generate an expert response with adaptive explanations based on learning level
        
        Args:
            question: The question to answer
            use_cache: Whether to use cached responses
            learning_level: The learning level ("beginner", "intermediate", "advanced")
            use_analogies: Whether to use metaphors and analogies in the explanation
            
        Returns:
            response: The expert response
            metadata: Response metadata including verification scores
        """
        # Create a cache key that includes the learning level
        cache_key = f"{question}_{learning_level}_{use_analogies}"
        
        # Check cache first if enabled
        if use_cache and cache_key in self.cached_responses:
            return (
                self.cached_responses[cache_key]["response"],
                self.cached_responses[cache_key]["metadata"]
            )
        
        # Adjust explanation style based on learning level
        level_instructions = {
            "beginner": """
                Explain this as if to someone with no previous knowledge of our system.
                Break down complex terms into simple concepts and start with familiar 
                real-world examples. Avoid technical jargon unless absolutely necessary, 
                and when used, define each term simply.
            """,
            "intermediate": """
                Provide a balanced explanation assuming some familiarity with our basic concepts.
                Introduce more detailed connections while still providing sufficient context.
                Technical terms can be used with brief explanations when first introduced.
            """,
            "advanced": """
                Deliver a sophisticated explanation that explores nuanced implications and connections.
                You can use specialized terminology freely and discuss theoretical implications.
                Focus on mathematical relationships, proofs, and system-level interactions.
            """
        }
        
        # Analogy instructions based on preference
        analogy_instructions = """
            Use concrete metaphors and analogies to make abstract concepts tangible and intuitive.
            For example, compare mathematical relationships to physical objects or everyday experiences,
            or use visual analogies to explain complex spatial or temporal concepts.
        """ if use_analogies else ""
        
        # Generate response with enhanced prompt for the appropriate learning level
        enhanced_prompt = f"""
        {question}
        
        {level_instructions.get(learning_level, level_instructions["intermediate"])}
        {analogy_instructions}
        
        Structure your explanation with:
        1. A clear introduction that frames the concept 
        2. Core explanation with progressive complexity
        3. Practical implications or applications
        4. A concise summary that reinforces key points
        
        Ensure your explanation bridges technical accuracy with accessible language.
        """
        
        response, metadata = self.ai_expert.generate_response(enhanced_prompt)
        
        # Record in learning log
        self.learning_log.record_interaction(
            question=question,
            response=response,
            metadata=metadata,
            context={"learning_level": learning_level, "use_analogies": use_analogies}
        )
        
        # Cache the response
        self._save_response_to_cache(cache_key, {
            "response": response,
            "metadata": metadata
        })
        
        return response, metadata
        
    def generate_learning_path(self, target_topic: str) -> List[Dict[str, Any]]:
        """
        Generate a progressive learning path that builds toward understanding a target topic
        
        Args:
            target_topic: The topic to create a learning path for
            
        Returns:
            learning_path: List of questions in recommended learning order
        """
        all_categories = self.get_categories()
        
        # Find which category contains this topic
        target_category = None
        for category in all_categories:
            topics = self.get_topics_for_category(category)
            formatted_topics = [t.lower() for t in topics]
            if target_topic.lower() in formatted_topics:
                target_category = category
                break
        
        if not target_category:
            # If no exact match, find the closest category
            for category in all_categories:
                if target_topic.lower() in category.lower():
                    target_category = category
                    break
        
        if not target_category:
            # Still no match, default to the first category
            if all_categories:
                target_category = all_categories[0]
            else:
                return []
        
        # Get all questions for this category
        category_questions = self.get_question_by_category(target_category)
        
        # Define prerequisite relationships between topics
        # Format: {topic: [prerequisite_topics]}
        prerequisites = {
            "N·O·D·V Framework": [],  # Fundamental starting point
            "Tesla Patterns": ["N·O·D·V Framework"], 
            "DR9 Convergence": ["Tesla Patterns"],
            "N·O·D·V·A·R Extension": ["N·O·D·V Framework"],
            "Harmonic Gradient": ["N·O·D·V Framework", "Tesla Patterns"],
            "Golden Ratio": ["Harmonic Gradient"],
            "Logarithmic Mapping": ["Harmonic Gradient", "Golden Ratio"],
            "9-fold Symmetry": ["Tesla Patterns", "Harmonic Gradient"],
            "Fractal Systems": ["N·O·D·V·A·R Extension"],
            "Temporal Resolution": ["Fractal Systems"],
            "Toroidal Structures": ["9-fold Symmetry", "Tesla Patterns"],
            "Gravitational Models": ["Harmonic Gradient", "Golden Ratio"],
            "Transformation Matrices": ["N·O·D·V·A·R Extension", "Logarithmic Mapping"],
            "Holographic Encoding": ["Transformation Matrices"],
            "Quantum Integration": ["Logarithmic Mapping", "Toroidal Structures"],
            "Musical Calculus": ["N·O·D·V Framework", "Harmonic Gradient", "Golden Ratio"],
            "Mathematical Proofs": ["Musical Calculus", "Transformation Matrices", "Gravitational Models"]
        }
        
        # Helper function to get difficulty level
        def get_question_difficulty(question_info):
            # Theoretical questions are more advanced
            if question_info["set"] == "Theoretical Innovation":
                return 2
            # Mathematical validation questions are most advanced
            elif question_info["set"] == "Mathematical Validation":
                return 3
            # Standard questions are more basic
            else:
                return 1
        
        # Sort questions by difficulty level and prerequisites
        sorted_questions = sorted(
            category_questions, 
            key=lambda q: (get_question_difficulty(q), q["iteration"])
        )
        
        # If the target category has prerequisites, add those first
        learning_path = []
        
        if target_category in prerequisites:
            for prereq in prerequisites[target_category]:
                # Find questions for each prerequisite
                prereq_questions = self.get_question_by_category(prereq)
                # Sort prerequisite questions by difficulty
                sorted_prereq = sorted(
                    prereq_questions,
                    key=lambda q: (get_question_difficulty(q), q["iteration"])
                )
                # Add a few questions from each prerequisite (max 2)
                for q in sorted_prereq[:2]:
                    if q not in learning_path:
                        learning_path.append(q)
        
        # Then add the target category questions
        for q in sorted_questions:
            if q not in learning_path:
                learning_path.append(q)
        
        return learning_path
    
    def render_quantum_tutor(self):
        """Render the Quantum Tutor interface in Streamlit"""
        st.title("Quantum Tutor")
        st.write("""
        Your interactive guide to understanding our quantum computing framework.
        Access explanations for 231 concepts across 47 learning modules, with
        intuitive analogies and progressive learning paths tailored to your knowledge level.
        """)
        
        # Sidebar for navigation
        st.sidebar.title("Navigation")
        view_mode = st.sidebar.radio(
            "View Mode",
            ["Tutorial Mode", "By Category", "By Training Set", "Search"]
        )
        
        if view_mode == "Tutorial Mode":
            self._render_tutorial_view()
        elif view_mode == "By Category":
            self._render_category_view()
        elif view_mode == "By Training Set":
            self._render_training_set_view()
        else:  # Search mode
            self._render_search_view()
            
    def _render_tutorial_view(self):
        """Render the guided tutorial interface"""
        st.header("Guided Learning Path")
        
        # Choose starting point
        st.write("""
        ### Begin Your Learning Journey
        
        Select a topic you're interested in learning about, and I'll create
        a personalized learning path that builds the foundational concepts 
        you need to fully understand it.
        """)
        
        # Get all categories for selection
        all_categories = self.get_categories()
        
        # Two-column layout
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Select a category to focus on
            selected_category = st.selectbox(
                "Select a Topic Area",
                all_categories
            )
            
            if selected_category:
                # Get topics for this category
                topics = self.get_topics_for_category(selected_category)
                
                # Select a specific topic
                selected_topic = st.selectbox(
                    "Select a Specific Topic",
                    topics
                )
                
                # Learning level selection
                learning_level = st.radio(
                    "Select Your Knowledge Level",
                    ["Beginner", "Intermediate", "Advanced"],
                    index=1
                )
                
                # Metaphor preference
                use_analogies = st.checkbox("Use metaphors and analogies in explanations", value=True)
                
                # Button to generate learning path
                if st.button("Generate Learning Path", key="gen_path_btn"):
                    if selected_topic:
                        with st.spinner("Creating your personalized learning path..."):
                            # Generate learning path
                            learning_path = self.generate_learning_path(selected_topic)
                            
                            if learning_path:
                                # Store in session state
                                if 'current_learning_path' not in st.session_state:
                                    st.session_state.current_learning_path = learning_path
                                else:
                                    st.session_state.current_learning_path = learning_path
                                
                                if 'current_learning_level' not in st.session_state:
                                    st.session_state.current_learning_level = learning_level.lower()
                                else:
                                    st.session_state.current_learning_level = learning_level.lower()
                                    
                                if 'current_use_analogies' not in st.session_state:
                                    st.session_state.current_use_analogies = use_analogies
                                else:
                                    st.session_state.current_use_analogies = use_analogies
                                
                                if 'current_learning_index' not in st.session_state:
                                    st.session_state.current_learning_index = 0
                                else:
                                    st.session_state.current_learning_index = 0
                                
                                st.success(f"Created a learning path with {len(learning_path)} concepts!")
                                st.experimental_rerun()
        
        with col2:
            st.write("### How the Tutor Works")
            st.write("""
            1. **Select a topic** that interests you
            2. **Choose your knowledge level** so explanations match your background
            3. **Generate a learning path** that builds concepts progressively
            4. **Explore each concept** with detailed explanations
            5. **Test your understanding** by answering reflection questions
            """)
            
            st.write("### Benefits of Tutorial Mode")
            st.write("""
            - **Structured progression** through related concepts
            - **Adaptive explanations** based on your knowledge level
            - **Concrete examples** and intuitive metaphors 
            - **Visual aids** where appropriate
            - **Progressive complexity** building toward advanced topics
            """)
        
        # If a learning path exists in session state, show it
        if 'current_learning_path' in st.session_state and st.session_state.current_learning_path:
            self._display_current_learning_step()
            
    def _display_current_learning_step(self):
        """Display the current step in the learning path"""
        
        learning_path = st.session_state.current_learning_path
        current_index = st.session_state.current_learning_index
        learning_level = st.session_state.current_learning_level
        use_analogies = st.session_state.current_use_analogies
        
        if current_index < len(learning_path):
            current_question = learning_path[current_index]
            
            st.write("---")
            st.subheader(f"Learning Step {current_index + 1} of {len(learning_path)}")
            
            # Create progress bar
            progress = (current_index + 1) / len(learning_path)
            st.progress(progress)
            
            # Display current question
            st.write("### Concept to Learn")
            st.write(current_question["question"])
            st.write(f"**Category:** {current_question['category']}")
            st.write(f"**Related Topics:** {', '.join(current_question['expected_topics'])}")
            
            # Generate response button
            if st.button("Show Explanation", key=f"explain_btn_{current_index}"):
                with st.spinner("Generating detailed explanation..."):
                    response, metadata = self.generate_expert_response(
                        current_question["question"],
                        learning_level=learning_level,
                        use_analogies=use_analogies
                    )
                    
                    st.write("### Explanation")
                    st.write(response)
                    
                    # Show validation scores if available
                    if "validation_scores" in metadata:
                        scores = metadata["validation_scores"]
                        st.write("#### Understanding Check")
                        col1, col2, col3, col4 = st.columns(4)
                        col1.metric("Mathematical Clarity", f"{scores.get('mathematical_validation', 0):.2f}")
                        col2.metric("Theoretical Depth", f"{scores.get('theoretical_validation', 0):.2f}")
                        col3.metric("Conceptual Clarity", f"{scores.get('notational_validation', 0):.2f}")
                        col4.metric("Overall Quality", f"{scores.get('overall_score', 0):.2f}")
                    
                    # Add reflection question
                    st.write("### Reflection Questions")
                    st.write("""
                    Take a moment to reflect on the explanation above:
                    1. How does this concept relate to concepts you already understand?
                    2. What aspect of the explanation was most helpful?
                    3. What questions do you still have about this topic?
                    """)
                    
                    reflection = st.text_area("Your reflections (optional)")
                    
                    # Navigation buttons
                    col1, col2, col3 = st.columns([1, 2, 1])
                    
                    # Previous button
                    if current_index > 0:
                        if col1.button("Previous Concept", key=f"prev_{current_index}"):
                            st.session_state.current_learning_index = current_index - 1
                            st.experimental_rerun()
                    
                    # Next button
                    if current_index < len(learning_path) - 1:
                        if col3.button("Next Concept", key=f"next_{current_index}"):
                            st.session_state.current_learning_index = current_index + 1
                            st.experimental_rerun()
                    else:
                        if col3.button("Complete Learning Path", key="complete_path"):
                            st.balloons()
                            st.success("Congratulations on completing this learning path!")
                            # Reset path
                            st.session_state.current_learning_path = None
                            st.session_state.current_learning_index = 0
                            st.experimental_rerun()
            
            # Navigation buttons outside explanation
            st.write("---")
            col1, col2, col3 = st.columns([1, 2, 1])
            
            # Previous button
            if current_index > 0:
                if col1.button("Previous", key=f"prev_outside_{current_index}"):
                    st.session_state.current_learning_index = current_index - 1
                    st.experimental_rerun()
            
            # Next button without explanation
            if current_index < len(learning_path) - 1:
                if col3.button("Skip to Next", key=f"next_outside_{current_index}"):
                    st.session_state.current_learning_index = current_index + 1
                    st.experimental_rerun()
            else:
                if col3.button("Finish Learning Path", key="finish_path"):
                    st.balloons()
                    st.success("Learning path complete! Start a new one.")
                    # Reset path
                    st.session_state.current_learning_path = None
                    st.session_state.current_learning_index = 0
                    st.experimental_rerun()
    
    def _render_category_view(self):
        """Render category-based view"""
        st.header("Browse by Category")
        
        # Get all categories
        categories = self.get_categories()
        
        # Category selection
        selected_category = st.selectbox(
            "Select a Category",
            categories
        )
        
        if selected_category:
            st.subheader(f"{selected_category}")
            
            # Get topics for this category
            topics = self.get_topics_for_category(selected_category)
            
            # Display topics
            st.write("### Key Topics")
            for topic in topics:
                st.write(f"- {topic}")
            
            # Get questions for this category
            category_questions = self.get_question_by_category(selected_category)
            
            # Display questions
            st.write("### Questions")
            
            # Create tabs for different iterations
            iterations = sorted(list(set([q["iteration"] for q in category_questions])))
            
            # Group questions by training set
            training_sets = sorted(list(set([q["set"] for q in category_questions])))
            
            for training_set in training_sets:
                st.write(f"#### {training_set} Training Set")
                
                # Filter questions for this training set
                set_questions = [q for q in category_questions if q["set"] == training_set]
                
                # Display as expandable sections
                for i, question_info in enumerate(set_questions):
                    with st.expander(f"Question {i+1}: {question_info['question'][:100]}..."):
                        st.write(question_info["question"])
                        st.write(f"**Training Set:** {question_info['set']}")
                        st.write(f"**Iteration:** {question_info['iteration']}")
                        st.write(f"**Expected Topics:** {', '.join(question_info['expected_topics'])}")
                        
                        # Add button to generate expert response
                        if st.button(f"Generate Expert Response {i+1}", key=f"btn_{selected_category}_{i}"):
                            with st.spinner("Generating detailed response with metaphors and analogies..."):
                                response, metadata = self.generate_expert_response(
                                    question_info["question"]
                                )
                                
                                st.write("### Expert Response")
                                st.write(response)
                                
                                # Show validation scores if available
                                if "validation_scores" in metadata:
                                    scores = metadata["validation_scores"]
                                    st.write("#### Validation Scores")
                                    col1, col2, col3, col4 = st.columns(4)
                                    col1.metric("Mathematical", f"{scores.get('mathematical_validation', 0):.2f}")
                                    col2.metric("Theoretical", f"{scores.get('theoretical_validation', 0):.2f}")
                                    col3.metric("Notational", f"{scores.get('notational_validation', 0):.2f}")
                                    col4.metric("Overall", f"{scores.get('overall_score', 0):.2f}")
    
    def _render_training_set_view(self):
        """Render view by training set"""
        st.header("Browse by Training Set")
        
        # Training set selection
        training_set = st.selectbox(
            "Select Training Set",
            ["Standard", "Theoretical Innovation", "Mathematical Validation"]
        )
        
        if training_set:
            # Filter questions by training set
            set_questions = [q for q in self.all_questions if q["set"] == training_set]
            
            # Group by iteration
            iterations = sorted(list(set([q["iteration"] for q in set_questions])))
            
            # Create tabs for iterations
            tab_labels = [f"Iteration {i}" for i in iterations]
            tabs = st.tabs(tab_labels)
            
            for i, tab in enumerate(tabs):
                iteration = iterations[i]
                
                # Filter questions for this iteration
                iteration_questions = [q for q in set_questions if q["iteration"] == iteration]
                
                with tab:
                    st.write(f"### Iteration {iteration}")
                    
                    # Display questions
                    for j, question_info in enumerate(iteration_questions):
                        with st.expander(f"Question {j+1}: {question_info['question'][:100]}..."):
                            st.write(question_info["question"])
                            st.write(f"**Category:** {question_info['category']}")
                            st.write(f"**Expected Topics:** {', '.join(question_info['expected_topics'])}")
                            
                            # Add button to generate expert response
                            if st.button(f"Generate Expert Response {j+1}", key=f"btn_{training_set}_{iteration}_{j}"):
                                with st.spinner("Generating detailed response with metaphors and analogies..."):
                                    response, metadata = self.generate_expert_response(
                                        question_info["question"]
                                    )
                                    
                                    st.write("### Expert Response")
                                    st.write(response)
                                    
                                    # Show validation scores if available
                                    if "validation_scores" in metadata:
                                        scores = metadata["validation_scores"]
                                        st.write("#### Validation Scores")
                                        col1, col2, col3, col4 = st.columns(4)
                                        col1.metric("Mathematical", f"{scores.get('mathematical_validation', 0):.2f}")
                                        col2.metric("Theoretical", f"{scores.get('theoretical_validation', 0):.2f}")
                                        col3.metric("Notational", f"{scores.get('notational_validation', 0):.2f}")
                                        col4.metric("Overall", f"{scores.get('overall_score', 0):.2f}")
    
    def _render_search_view(self):
        """Render search view"""
        st.header("Search Knowledge Base")
        
        # Search input
        search_query = st.text_input("Search for concepts, topics, or questions")
        
        if search_query:
            # Perform search
            search_results = self._search_knowledge_base(search_query)
            
            st.write(f"Found {len(search_results)} results")
            
            # Display results
            for i, question_info in enumerate(search_results):
                with st.expander(f"Result {i+1}: {question_info['question'][:100]}..."):
                    st.write(question_info["question"])
                    st.write(f"**Category:** {question_info['category']}")
                    st.write(f"**Training Set:** {question_info['set']}")
                    st.write(f"**Iteration:** {question_info['iteration']}")
                    st.write(f"**Expected Topics:** {', '.join(question_info['expected_topics'])}")
                    
                    # Add button to generate expert response
                    if st.button(f"Generate Expert Response {i+1}", key=f"btn_search_{i}"):
                        with st.spinner("Generating detailed response with metaphors and analogies..."):
                            response, metadata = self.generate_expert_response(
                                question_info["question"]
                            )
                            
                            st.write("### Expert Response")
                            st.write(response)
                            
                            # Show validation scores if available
                            if "validation_scores" in metadata:
                                scores = metadata["validation_scores"]
                                st.write("#### Validation Scores")
                                col1, col2, col3, col4 = st.columns(4)
                                col1.metric("Mathematical", f"{scores.get('mathematical_validation', 0):.2f}")
                                col2.metric("Theoretical", f"{scores.get('theoretical_validation', 0):.2f}")
                                col3.metric("Notational", f"{scores.get('notational_validation', 0):.2f}")
                                col4.metric("Overall", f"{scores.get('overall_score', 0):.2f}")
    
    def _search_knowledge_base(self, query: str) -> List[Dict[str, Any]]:
        """
        Search the knowledge base for the given query
        
        Args:
            query: The search query
            
        Returns:
            search_results: List of matching question info dictionaries
        """
        query = query.lower()
        search_results = []
        
        for question_info in self.all_questions:
            # Search in question text
            if query in question_info["question"].lower():
                search_results.append(question_info)
                continue
            
            # Search in category
            if query in question_info["category"].lower():
                search_results.append(question_info)
                continue
            
            # Search in expected topics
            for topic in question_info["expected_topics"]:
                if query in topic.lower():
                    search_results.append(question_info)
                    break
        
        return search_results
    
    def get_random_question(self, category: str = None) -> Dict[str, Any]:
        """
        Get a random question, optionally filtered by category
        
        Args:
            category: Optional category to filter by
            
        Returns:
            question_info: Random question info dictionary
        """
        if category:
            category_questions = self.get_question_by_category(category)
            if category_questions:
                return random.choice(category_questions)
            else:
                return None
        else:
            return random.choice(self.all_questions) if self.all_questions else None

# Create a singleton instance
_quantum_tutor = None

def get_quantum_tutor():
    """Get or create the global QuantumTutor instance"""
    global _quantum_tutor
    if _quantum_tutor is None:
        _quantum_tutor = QuantumTutor()
    return _quantum_tutor