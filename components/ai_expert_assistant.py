"""
AI Expert Assistant - Standalone Component

This component provides a dedicated interface for interacting with our AI assistant,
leveraging the knowledge gained from its training to provide expert-level responses
about our N·O·D·V·A·R framework and related concepts.

The assistant uses a sophisticated reasoning system to:
1. Analyze questions for key topics
2. Create reasoning paths through related concepts
3. Generate dynamic responses based on identified topics
4. Incorporate training insights into responses
"""

import streamlit as st
import time
import json

# Import AI utilities from unified_ai_analysis (which contains our existing AI response system)
from components.unified_ai_analysis import ask_about_framework, AI_KNOWLEDGE_BASE

def render_ai_expert_assistant():
    """
    Render the dedicated AI Expert Assistant interface.
    This creates a standalone page where users can interact with our AI assistant
    without the constraints of the tabbed interface.
    """
    st.title("🧠 AI Expert Assistant")
    
    st.markdown("""
    Welcome to the AI Expert Assistant for the Quantum Harmonic Symphony Platform. 
    I can answer questions about our N·O·D·V·A·R Framework and related mathematical concepts.
    
    The AI has been trained on the complete mathematical foundation of our system and has deep understanding of:
    
    - Musical calculus (N·O·D·V) notation system
    - Tetryonic geometric representation
    - Matrix transposition between domains
    - Tesla nodes (3,6,9) and their significance
    - Golden ratio optimization
    - Digital root properties
    - Logarithmic tracking of trajectories
    - Dimensional extensions (A·R parameters)
    - Quantum gravity mechanics
    - Harmonic Gravitational Symphony
    - Binary/Morse hash method
    
    Ask a question below to tap into this knowledge repository.
    """)
    
    # Create a visual divider
    st.markdown("<hr style='margin-top: 1.5em; margin-bottom: 1.5em'>", unsafe_allow_html=True)
    
    # User input
    user_question = st.text_input("Your question about our framework:", key="expert_question", 
                                placeholder="e.g., How does matrix transposition work between musical and geometric domains?")
    
    # Submit button
    if st.button("Ask the Expert", key="expert_submit", use_container_width=True):
        if user_question:
            with st.spinner("Analyzing your question..."):
                # Access the AI self-trainer to incorporate its learned knowledge if available
                if 'ai_self_trainer' in st.session_state:
                    trainer = st.session_state.ai_self_trainer
                    
                    # Incorporate AI's training metrics to enhance the response
                    understanding_level = trainer.performance_metrics['conceptual_understanding']
                    cross_domain_level = trainer.performance_metrics['cross_domain_connections']
                    familiarity_level = trainer.performance_metrics['framework_familiarity']
                    
                    # Add context from training records if available
                    training_context = ""
                    if trainer.training_records:
                        # Find relevant training records that might contain information about this topic
                        for cycle in trainer.training_records:
                            for i, q in enumerate(cycle.get('questions', [])):
                                # Check if this training question is relevant to the current user question
                                if any(term in user_question.lower() and term in q.lower() 
                                       for term in ['tesla', 'nodvar', 'musical', 'calculus', 'matrix', 
                                                    'golden ratio', 'digital root', 'azimuth', 'radius']):
                                    # Found relevant training data
                                    training_context += f"\nRelevant training insight: {cycle.get('responses', [])[i] if i < len(cycle.get('responses', [])) else ''}"
                    
                    # Get AI response with enhanced context from training
                    ai_response = ask_about_framework(
                        user_question, 
                        enable_learning=True,
                        training_context=training_context,
                        understanding_metrics={
                            'conceptual_understanding': understanding_level,
                            'cross_domain_connections': cross_domain_level,
                            'framework_familiarity': familiarity_level,
                            'training_cycles_completed': trainer.current_training_cycle
                        }
                    )
                else:
                    # Fallback if no self-trainer is available
                    ai_response = ask_about_framework(user_question)
                
                # Initialize conversation history in session state if it doesn't exist
                if 'expert_conversation_history' not in st.session_state:
                    st.session_state.expert_conversation_history = []
                
                # Add to conversation history
                st.session_state.expert_conversation_history.append({
                    "question": user_question,
                    "answer": ai_response,
                    "timestamp": time.time()
                })
    
    # Create a visual divider before showing any responses
    if 'expert_conversation_history' in st.session_state and st.session_state.expert_conversation_history:
        st.markdown("<hr style='margin-top: 1.5em; margin-bottom: 1.5em'>", unsafe_allow_html=True)
        
        # Display the most recent conversation directly (not in an expander)
        latest = st.session_state.expert_conversation_history[-1]
        st.markdown(f"### Response to: \"{latest['question']}\"")
        st.markdown(latest['answer'])
        
        # Display previous conversations in expanders if there are any
        if len(st.session_state.expert_conversation_history) > 1:
            st.markdown("### Previous Questions")
            for exchange in list(reversed(st.session_state.expert_conversation_history))[1:]:
                with st.expander(f"Q: {exchange['question']}"):
                    st.markdown(exchange['answer'])
    
    # Example questions as suggestions
    st.markdown("### Example Questions")
    col1, col2 = st.columns(2)
    
    example_questions = [
        "What is the significance of Tesla nodes (3,6,9) in the framework?",
        "How does matrix transposition work between musical and geometric domains?",
        "Why is the 9-fold symmetry with 40° intervals important?",
        "How does the concept of digital root relate to musical notation?",
        "What advantages does this framework provide for multidimensional calculations?",
        "How does the Golden Ratio contribute to system coherence?",
        "What is the N·O·D·V·A·R framework and how does it work?",
        "How does the framework handle quantum gravity?"
    ]
    
    with col1:
        for i in range(0, len(example_questions), 2):
            if i < len(example_questions):
                if st.button(example_questions[i], key=f"expert_example_{hash(example_questions[i])}", use_container_width=True):
                    # When an example is clicked, set it as the question
                    st.session_state.expert_question = example_questions[i]
                    st.experimental_rerun()
    
    with col2:
        for i in range(1, len(example_questions), 2):
            if i < len(example_questions):
                if st.button(example_questions[i], key=f"expert_example_{hash(example_questions[i])}", use_container_width=True):
                    # When an example is clicked, set it as the question
                    st.session_state.expert_question = example_questions[i]
                    st.experimental_rerun()