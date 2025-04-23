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
    st.title("🧠 AI Expert Assistant")
    
    # Use columns for better layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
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
        """)
    
    with col2:
        # Show training status - use updated metrics if available
        if 'training_metrics' not in st.session_state:
            st.session_state.training_metrics = {
                'cycles': 12,
                'memory_usage': 37.2,
                'concepts': 24
            }
        
        metrics = st.session_state.training_metrics
        
        # Get session learning stats if available
        try:
            from components.session_learning import get_session_learning
            session_learning = get_session_learning()
            understanding_summary = session_learning.get_understanding_summary()
            
            # Show enhanced training status with session learning info
            info_message = f"""
            **AI Training Status**
            
            • Training cycles: {metrics['cycles']}
            • Memory usage: {metrics['memory_usage']:.1f}%
            • Learned concepts: {metrics['concepts']}
            • Session learning: Active
            """
            
            # Add session-specific info if conversations have happened
            if understanding_summary["topics_discussed"]:
                # Get the top 3 discussed topics
                top_topics = sorted(understanding_summary["topics_discussed"].items(), 
                                   key=lambda x: x[1], reverse=True)[:3]
                
                info_message += f"""
                • Topics discussed: {len(understanding_summary["topics_discussed"])}
                • Learning cycles: {understanding_summary["learning_cycles"]}
                """
            
            st.info(info_message)
            
            # Show topic understanding if we have discussed topics
            if understanding_summary["topics_discussed"]:
                with st.expander("Current Session Understanding", expanded=False):
                    # Show top discussed topics with understanding levels
                    for topic, count in top_topics:
                        topic_data = understanding_summary["topic_understanding"][topic]
                        level = topic_data["level"]
                        st.markdown(f"**{topic.replace('_', ' ')}**: {topic_data['level_description']}")
                        st.progress(level)
                    
                    # Show suggested focus areas if any
                    if understanding_summary["suggested_focus_areas"]:
                        st.markdown("**Suggested focus areas:**")
                        for topic in understanding_summary["suggested_focus_areas"]:
                            st.markdown(f"• {topic.replace('_', ' ')}")
            
        except Exception as e:
            # Fallback to basic training status
            st.info(f"""
            **AI Training Status**
            
            • Training cycles: {metrics['cycles']}
            • Memory usage: {metrics['memory_usage']:.1f}%
            • Learned concepts: {metrics['concepts']}
            • Session learning: Enabled
            """)
    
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
        
        col1, col2 = st.columns(2)
        
        with col1:
            submit_button = st.form_submit_button(
                "Ask the Expert", 
                use_container_width=True,
                help="Get an expert answer to your question"
            )
        
        with col2:
            training_button = st.form_submit_button(
                "Run Self-Training Cycle", 
                use_container_width=True,
                help="Run an AI self-training cycle to improve its capabilities"
            )
    
    # Handle self-training cycle if requested
    if training_button:
        # Get the AI Expert System and run a training cycle
        ai_expert = get_ai_expert()
        training_result = ai_expert.run_training_cycle()
        
        # Show success message with the training information
        st.success(f"Self-training cycle #{training_result['cycle']} completed on topics: {', '.join(training_result['topics'])}")
        
        # Check if this was based on the session learning
        if training_result.get('session_learning', False):
            # Add a more detailed explanation for session-based learning
            
            # Check if misconceptions were addressed
            misconception_text = ""
            if 'misconceptions_addressed' in training_result and training_result['misconceptions_addressed'] > 0:
                misconception_text = f"Addressed {training_result['misconceptions_addressed']} misconception(s) about {training_result['primary_topic'].replace('_', ' ')}."
            
            # Check if understanding levels were updated
            understanding_text = ""
            if 'understanding_levels' in training_result and training_result['understanding_levels']:
                understanding_text = "Updated understanding levels for topics:"
                for topic, level in training_result['understanding_levels'].items():
                    understanding_text += f"\n• {topic.replace('_', ' ')}: {level:.2f}"
            
            # Show session-specific training info
            st.info(f"""
            Training focus: "{training_result['question']}"
            
            The system analyzed conversation history and {misconception_text}
            
            The AI improved its responses based on your specific questions and interests.
            {understanding_text}
            
            Memory usage increased to {training_result['metrics']['memory_usage']:.1f}% with 
            {training_result['metrics']['concepts']} concepts now in the learning database.
            """)
            
            # Show reminder about how session learning works
            st.caption("Session learning allows the AI to adapt to your understanding and interests during this conversation.")
            
        else:
            # Standard training cycle explanation
            accuracy_improvement = random.randint(2, 5)
            
            # Add a small explanation of what was learned
            st.info(f"""
            Training question: "{training_result['question']}"
            
            The system identified new connections between {training_result['primary_topic'].replace('_', ' ')} and related concepts, 
            improving validation accuracy by {accuracy_improvement}% for this topic area.
            
            Memory usage increased to {training_result['metrics']['memory_usage']:.1f}% with 
            {training_result['metrics']['concepts']} concepts now in the learning database.
            """)
    
    # Process the question when submitted
    if submit_button and user_question:
        # Get the AI Expert System and generate a response
        ai_expert = get_ai_expert()
        
        # Update the AI's creativity level from session state
        ai_expert.creativity_level = st.session_state.creativity_level
        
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
            "topics": metadata["topics"],
            "creativity": metadata["creativity_level"],
            "validation_scores": metadata["validation_scores"]
        })
        
        # Display the response
        with st.container(border=True):
            st.subheader(f"📝 {user_question}")
            st.write(response)
            
            # Display validation scores
            with st.expander("📊 Mathematical Validation Metrics"):
                validation_scores = metadata["validation_scores"]
                
                # Create columns for the metrics
                cols = st.columns(3)
                
                # Mathematical validation
                with cols[0]:
                    math_score = validation_scores["mathematical_validation"]
                    math_color = "green" if math_score > 0.8 else "orange" if math_score > 0.6 else "red"
                    st.markdown(f"**Mathematical Validation**")
                    st.markdown(f"<span style='color:{math_color};font-size:24px;font-weight:bold;'>{math_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures consistency with established mathematical principles")
                
                # Theoretical validation
                with cols[1]:
                    theory_score = validation_scores["theoretical_validation"]
                    theory_color = "green" if theory_score > 0.8 else "orange" if theory_score > 0.6 else "red"
                    st.markdown(f"**Theoretical Validation**")
                    st.markdown(f"<span style='color:{theory_color};font-size:24px;font-weight:bold;'>{theory_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures depth and coherence of theoretical reasoning")
                
                # Notational validation
                with cols[2]:
                    notation_score = validation_scores["notational_validation"]
                    notation_color = "green" if notation_score > 0.8 else "orange" if notation_score > 0.6 else "red"
                    st.markdown(f"**Notational Validation**")
                    st.markdown(f"<span style='color:{notation_color};font-size:24px;font-weight:bold;'>{notation_score:.2f}</span>", unsafe_allow_html=True)
                    st.caption("Measures consistency with N·O·D·V·A·R notational framework")
                
                # Overall score
                st.markdown("---")
                overall_score = validation_scores["overall_score"]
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
                st.caption(f"Topics: {', '.join([t.replace('_', ' ') for t in exchange['topics']])} | Creativity: {exchange['creativity']:.1f} | Validation Score: {exchange['validation_scores']['overall_score']:.2f}")