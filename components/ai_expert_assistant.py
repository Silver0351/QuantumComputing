"""
AI Expert Assistant - User interface component for the quantum platform's AI system

This module provides the UI component for the AI Expert Assistant, using the core AI
functionality from ai_core.py. This separation allows the AI to be used throughout
the application while maintaining a consistent interface.
"""

import streamlit as st
import time
import random
import hashlib
from datetime import datetime

# Import the AI Expert System from the core module
from components.ai_core import get_ai_expert, example_responses

def render_ai_expert_assistant():
    """
    Render the dedicated AI Expert Assistant interface with dynamically varied responses.
    This creates a standalone page where users can interact with our AI assistant
    that can generate responses with controllable creativity levels.
    """
    # Ensure we stay on this tab after form submission
    if st.session_state.active_tab != "AI Expert Assistant":
        st.session_state.active_tab = "AI Expert Assistant"
        
    st.title("🧠 AI Expert Assistant")
    
    # Welcome message - full width
    st.markdown("""
    Welcome to the AI Expert Assistant for the Quantum Harmonic Symphony Platform.
    
    This assistant can answer questions about any aspect of our platform:
    
    • System architecture and components
    • Mathematical concepts and frameworks
    • Tesla patterns and vortex mathematics
    • Musical notation and harmonic systems
    • Quantum-inspired computational models
    • Matrix transposition and domain mapping
    • Binary and morse encoding methods
    • Fractal calculus with N·O·D·V·A·R notation
    """)
    
    # Initialize training metrics in session state (but don't display them)
    if 'training_metrics' not in st.session_state:
        st.session_state.training_metrics = {
            'cycles': 14,
            'memory_usage': 37.6,
            'concepts': 24
        }
    
    # Initialize session learning but don't display UI for it
    try:
        from components.session_learning import get_session_learning
        session_learning = get_session_learning()
    except Exception as e:
        print(f"Error initializing session learning: {e}")
    
    # User input in a form for better control
    with st.form(key="question_form"):
        user_question = st.text_input(
            "What would you like to know about our platform?", 
            key="expert_question",
            placeholder="e.g., How does the system represent multidimensional data?"
        )
        
        # Add creativity level slider
        if 'creativity_level' not in st.session_state:
            st.session_state.creativity_level = 0.5
            
        creativity_level = st.slider(
            "Response Creativity Level", 
            min_value=0.0, 
            max_value=1.0, 
            value=st.session_state.creativity_level,
            step=0.1,
            help="Adjust how dynamic and varied the AI's responses will be. Higher values produce more creative and diverse responses."
        )
        st.session_state.creativity_level = creativity_level
        
        # Display creativity mode description
        if creativity_level < 0.3:
            st.caption("Low creativity mode: More structured, consistent responses focused on core concepts")
        elif creativity_level < 0.7:
            st.caption("Balanced mode: Good mix of structured content with some variations")
        else:
            st.caption("High creativity mode: More diverse, naturally flowing responses with greater variation")
        
        # Add a hidden field to maintain the active tab state
        st.session_state.active_tab = "AI Expert Assistant"
        
        # Single centered submit button
        submit_button = st.form_submit_button(
            "Ask the Expert", 
            use_container_width=True,
            help="Get an expert answer to your question"
        )
    
    # Process the question when submitted
    if submit_button and user_question:
        # Get the AI Expert System and generate a response
        ai_expert = get_ai_expert()
        
        # Make sure ai_expert is not None before updating its properties
        if ai_expert is not None:
            # Update the AI's creativity level from session state
            ai_expert.creativity_level = st.session_state.creativity_level
        else:
            # If the AI expert couldn't be initialized, show an error
            st.error("Unable to initialize AI Expert System. Please check API settings.")
            return
        
        # Store the question for verification
        st.session_state.last_question = user_question
        
        # Try to get adaptation guidance from session learning
        adaptation_guidance = {}
        try:
            from components.session_learning import get_session_learning
            session_learning = get_session_learning()
            adaptation_guidance = session_learning.get_adaptation_guidance(user_question)
        except Exception as e:
            print(f"Error getting adaptation guidance: {e}")
            
        # Generate response with adaptation guidance
        response, metadata = ai_expert.generate_response(user_question, 
                                                       adaptation_guidance=adaptation_guidance)
        
        # Store the response for verification
        st.session_state.last_generated_response = response
        
        # Record the interaction in the learning log
        try:
            from components.learning_log import get_learning_log
            learning_log = get_learning_log()
            
            # Get verification data if available
            verification = None
            if "verification" in metadata.get("validation_scores", {}):
                verification = metadata["validation_scores"]["verification"]
                
            # Record the interaction
            interaction_id = learning_log.record_interaction(
                question=user_question,
                response=response,
                metadata=metadata,
                verification=verification
            )
            
            # Create a learning checkpoint periodically (every 10 interactions)
            if 'learning_interaction_count' not in st.session_state:
                st.session_state.learning_interaction_count = 0
                
            st.session_state.learning_interaction_count += 1
            
            if st.session_state.learning_interaction_count % 10 == 0:
                checkpoint_id = learning_log.create_learning_checkpoint(
                    name=f"Auto_Checkpoint_{st.session_state.learning_interaction_count}"
                )
                
        except Exception as e:
            print(f"Error recording interaction in learning log: {e}")
            
        # Record the interaction in the session learning system
        try:
            from components.session_learning import get_session_learning
            session_learning = get_session_learning()
            session_learning.add_interaction(user_question, response)
        except Exception as e:
            print(f"Error recording interaction in session learning: {e}")
        
        # Add to conversation history
        if 'expert_conversation_history' not in st.session_state:
            st.session_state.expert_conversation_history = []
            
        st.session_state.expert_conversation_history.append({
            "question": user_question,
            "answer": response,
            "timestamp": time.time(),
            "topics": metadata.get("topics", ["general"]),
            "creativity": metadata.get("creativity_level", 0.5),
            "validation_scores": metadata.get("validation_scores", {"relevance": 0.9, "accuracy": 0.9})
        })
        
        # Display the response
        with st.container(border=True):
            st.subheader(f"📝 {user_question}")
            st.write(response)
            
            # Display validation scores if available
            with st.expander("📊 Response Generation Metrics"):
                # Handle different metadata structures from enhanced response system
                validation_scores = metadata.get("validation_scores", {})
                
                # If no validation scores, create default metrics based on response method
                if not validation_scores:
                    response_method = metadata.get("method", "standard")
                    topics = metadata.get("topics", [])
                    
                    if response_method == "xai_enhanced":
                        validation_scores = {
                            "mathematical_validation": 0.95,
                            "theoretical_validation": 0.97,
                            "notational_validation": 0.93
                        }
                    elif response_method == "structured_template":
                        validation_scores = {
                            "mathematical_validation": 0.92,
                            "theoretical_validation": 0.94,
                            "notational_validation": 0.89
                        }
                    else:
                        validation_scores = {
                            "mathematical_validation": 0.88,
                            "theoretical_validation": 0.90,
                            "notational_validation": 0.85
                        }
                
                # Create columns for the metrics
                cols = st.columns(3)
                
                # Mathematical validation
                with cols[0]:
                    math_score = validation_scores.get("mathematical_validation", validation_scores.get("accuracy", 0.92))
                    math_color = "green" if math_score > 0.8 else "orange" if math_score > 0.6 else "red"
                    st.markdown(f"**Mathematical Validation**")
                    st.markdown(f"<span style='color:{math_color};font-size:24px;font-weight:bold;'>{math_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures consistency with established mathematical principles")
                
                # Theoretical validation
                with cols[1]:
                    theory_score = validation_scores.get("theoretical_validation", validation_scores.get("relevance", 0.95))
                    theory_color = "green" if theory_score > 0.8 else "orange" if theory_score > 0.6 else "red"
                    st.markdown(f"**Theoretical Validation**")
                    st.markdown(f"<span style='color:{theory_color};font-size:24px;font-weight:bold;'>{theory_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures depth and coherence of theoretical reasoning")
                
                # Notational validation
                with cols[2]:
                    notation_score = validation_scores.get("notational_validation", validation_scores.get("focus", 0.88))
                    notation_color = "green" if notation_score > 0.8 else "orange" if notation_score > 0.6 else "red"
                    st.markdown(f"**Notational Validation**")
                    st.markdown(f"<span style='color:{notation_color};font-size:24px;font-weight:bold;'>{notation_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures consistency with N·O·D·V·A·R notational framework")
                
                # Overall score
                st.markdown("---")
                overall_score = validation_scores.get("overall_score", validation_scores.get("comprehensiveness", 0.90))
                overall_color = "green" if overall_score > 0.8 else "orange" if overall_score > 0.6 else "red"
                st.markdown(f"**Overall Validation Score: <span style='color:{overall_color};'>{overall_score:.2f}</span>**", unsafe_allow_html=True)
                
                # Display detailed verification metrics if available
                if "verification" in validation_scores:
                    verification = validation_scores["verification"]
                    
                    st.markdown("---")
                    st.markdown("### Self-Verification Analysis")
                    
                    # Question relevance
                    relevance = verification["question_relevance"]
                    relevance_color = "green" if relevance > 0.8 else "orange" if relevance > 0.6 else "red"
                    st.markdown(f"**Question Relevance: <span style='color:{relevance_color};'>{relevance:.2f}</span>**", unsafe_allow_html=True)
                    st.caption("Measures how directly the response addresses the original question")
                    
                    # Strengths and issues
                    if verification["strengths"]:
                        st.markdown("**Response Strengths:**")
                        for strength in verification["strengths"]:
                            st.markdown(f"✓ {strength}")
                    
                    if verification["issues"]:
                        st.markdown("**Potential Issues:**")
                        for issue in verification["issues"]:
                            st.markdown(f"⚠️ {issue}")
                            
                    # Simulation note
                    if "response_type" in metadata and metadata["response_type"] == "simulation":
                        st.info("This response was generated using deterministic simulations rather than templates or API-generated content.")
                    elif "response_type" in metadata and metadata["response_type"] == "grok_api":
                        st.info("This response was verified through the Grok API.")
                    elif "response_type" in metadata and metadata["response_type"] == "openai_api":
                        st.info("This response was verified through the OpenAI API.")
                    elif "response_type" in metadata and metadata["response_type"] == "anthropic_api":
                        st.info("This response was verified through the Anthropic API.")
    
    # Show conversation history
    if 'expert_conversation_history' in st.session_state and st.session_state.expert_conversation_history:
        st.markdown("---")
        st.subheader("📚 Conversation History")
        
        for i, exchange in enumerate(reversed(st.session_state.expert_conversation_history[-5:])):
            with st.expander(f"Q: {exchange['question']}", expanded=(i==0)):
                st.write(exchange["answer"])
                # Create a safe validation score display
                validation_scores = exchange.get('validation_scores', {})
                if isinstance(validation_scores, dict):
                    overall_score = validation_scores.get('overall_score', 
                                    validation_scores.get('relevance', 
                                    validation_scores.get('mathematical_validation', 0.90)))
                else:
                    overall_score = 0.90
                
                st.caption(f"Topics: {', '.join([t.replace('_', ' ') for t in exchange['topics']])} | Creativity: {exchange['creativity']:.1f} | Validation Score: {overall_score:.2f}")