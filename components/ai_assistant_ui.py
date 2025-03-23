"""AI Assistant UI Component for the Quantum Computing Educational Platform"""
import streamlit as st
import os
import asyncio
from utils.ai_assistant import ai_assistant, AIResponse
from utils.ai_helper import ai_explainer

# Set default topics that the AI assistant can address
DEFAULT_TOPICS = [
    "Quantum Computing Basics",
    "Triple Hybrid Engine",
    "Krebs Engine",
    "Holographic Storage",
    "Tonal Binary Encoding",
    "UFO Design Principles",
    "PETN Synthesis",
    "Stoichiometric Surplus",
]

# System knowledge about the Triple Hybrid Engine
SYSTEM_KNOWLEDGE = {
    "triple_hybrid_engine": """
    The Triple Hybrid Engine is an advanced propulsion system utilizing three energy sources:
    1. Stoichiometric surplus from controlled reactions
    2. Rotating disc-generated lift through electromagnetic principles
    3. Krebs Engine with enhanced thermodynamic efficiency
    
    Core parameters include:
    - Disc diameter: 24 meters
    - Disc RPM: 1200
    - Engine thrust: 85,000 Newtons per engine
    - Number of engines: 6
    - Power output: 85 MW
    - Hybrid efficiency: 89%
    """,
    
    "krebs_engine": """
    The Krebs Engine is a central component utilizing advanced stoichiometric reactions.
    Key features:
    - Uses both nitriloacetate (NTA, C₆H₉NO₆) and ammonium nitrate (NH₄NO₃)
    - Optimal stoichiometric ratio: 1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 0.5 C₆H₉NO₆ : 0.2 NH₄NO₃ : 4 H₂O + O₂
    - Metal-NTA complexes act as homogeneous catalysts throughout reaction chamber
    - Multi-stage PETN synthesis using ammonium nitrate improves efficiency by 22-28%
    - Near-perpetual operation in atmosphere under certain conditions
    """,
    
    "stoichiometric_surplus": """
    Stoichiometric surplus is the energy gain from precisely balanced chemical reactions.
    In the Triple Hybrid Engine:
    - Primary reactants include glucose, ethanol, citric acid, NTA, and ammonium nitrate
    - Catalytic enhancement through metal-NTA complexes increases rates by 28-32%
    - Controlled decomposition pathway for ammonium nitrate (NH₄NO₃) serves as primary nitration source
    - PETN (Pentaerythritol tetranitrate) micro-synthesis utilizes surplus nitrogen compounds
    - System maintains perfect balance between exothermic and endothermic processes
    """
}

def render_ai_assistant():
    """Render the AI assistant interface"""
    st.title("🤖 AI Assistant")
    
    st.markdown("""
    This AI assistant can help answer your questions about the quantum computing platform
    and explain complex concepts related to the Triple Hybrid Engine, Krebs Engine,
    stoichiometric surplus, and other advanced technologies.
    """)
    
    # Initialize the chat history in session state if not present
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Create two columns for the chat interface: topics and chat
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.subheader("Suggested Topics")
        topic_clicked = False
        
        # Show suggested topics as buttons
        for topic in DEFAULT_TOPICS:
            if st.button(topic):
                user_question = f"Tell me about {topic}"
                st.session_state.chat_history.append({"role": "user", "content": user_question})
                topic_clicked = True
                
        # Display system stats
        st.divider()
        st.subheader("System Parameters")
        
        st.markdown("**Triple Hybrid Engine**")
        st.markdown("- Engines: 6")
        st.markdown("- Thrust: 85,000 N/engine")
        st.markdown("- Efficiency: 89%")
        
        st.markdown("**Krebs Engine**")
        st.markdown("- Cycle efficiency: 94.8%")
        st.markdown("- Reaction rate: 28-32% enhanced")
    
    with col2:
        st.subheader("Ask a Question")
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for chat in st.session_state.chat_history:
                if chat["role"] == "user":
                    st.markdown(f"**You:** {chat['content']}")
                else:
                    st.markdown(f"**Assistant:** {chat['content']}")
        
        # User input for question
        user_question = st.text_input("Type your question here:")
        
        # Process user question
        if user_question or topic_clicked:
            if user_question:  # Only add new question if it's not from a topic button
                st.session_state.chat_history.append({"role": "user", "content": user_question})
            
            # Show "thinking" indicator
            with st.spinner("Processing your question..."):
                # Get the last user question
                last_question = next((chat["content"] for chat in reversed(st.session_state.chat_history) 
                                     if chat["role"] == "user"), "")
                
                # Get AI response based on available API keys
                response = get_ai_response(last_question)
                
                # Add response to chat history
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            
            # Force refresh to show the new messages
            st.rerun()
        
        # Clear chat button
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()

def get_ai_response(question: str) -> str:
    """Get AI response to a user question"""
    # Check if question is about our system-specific knowledge
    if any(keyword in question.lower() for keyword in ["triple hybrid", "engine", "krebs", "stoichiometric", "petn", "synthesis"]):
        # Use system knowledge for specific topics
        if "triple hybrid" in question.lower() or "engine performance" in question.lower():
            system_info = SYSTEM_KNOWLEDGE["triple_hybrid_engine"]
        elif "krebs" in question.lower():
            system_info = SYSTEM_KNOWLEDGE["krebs_engine"]
        elif "stoichiometric" in question.lower() or "surplus" in question.lower():
            system_info = SYSTEM_KNOWLEDGE["stoichiometric_surplus"]
        else:
            # Combine all knowledge for general questions
            system_info = "\n\n".join(SYSTEM_KNOWLEDGE.values())
            
        # Try using any available API-based AI model
        if has_api_key():
            try:
                response = asyncio.run(get_api_response(question, system_info))
                if response:
                    return response
            except Exception as e:
                st.error(f"Error accessing AI service: {str(e)}")
        
        # Fallback to system knowledge
        return generate_fallback_response(question, system_info)
    else:
        # For general quantum computing questions
        try:
            # Try using any available AI assistant
            if has_api_key():
                response = asyncio.run(get_api_response(question))
                if response:
                    return response
            
            # Use the AI explainer as fallback
            explanation = ai_explainer.explain_concept(question)
            if explanation:
                return explanation
            
            # Very basic fallback
            return "I'm sorry, I don't have specific information about that topic. Please ask about the Triple Hybrid Engine, Krebs Engine, stoichiometric surplus, or basic quantum computing concepts."
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            return "I encountered an error while processing your question. Please try again."

async def get_api_response(question: str, system_info: str = "") -> str:
    """Get response from API-based AI models"""
    # Format the prompt with system information if available
    prompt = question
    if system_info:
        prompt = f"Based on this system information:\n\n{system_info}\n\nQuestion: {question}\n\nAnswer:"
    
    # Get analysis from any available AI model
    responses = await ai_assistant.analyze_code(prompt, "Explain quantum computing concepts")
    
    if responses:
        # Return the highest confidence response
        responses.sort(key=lambda x: x.confidence, reverse=True)
        return responses[0].content
    
    return ""

def generate_fallback_response(question: str, system_info: str) -> str:
    """Generate a response based on system knowledge when AI services are unavailable"""
    # Extract key terms from the question
    question_lower = question.lower()
    
    # Basic response templates
    if "triple hybrid" in question_lower:
        return f"""The Triple Hybrid Engine is an advanced propulsion system that combines three energy sources:
        1. Stoichiometric surplus from precisely controlled chemical reactions
        2. Rotating disc technology generating lift through electromagnetic principles
        3. The Krebs Engine which provides enhanced thermodynamic efficiency
        
        The system operates at 89% efficiency with 6 engines providing 85,000 Newtons of thrust each."""
        
    elif "krebs engine" in question_lower:
        return f"""The Krebs Engine is a central component of our propulsion system that utilizes advanced 
        stoichiometric reactions with nitriloacetate (NTA, C₆H₉NO₆) and ammonium nitrate (NH₄NO₃).
        It maintains the optimal stoichiometric ratio of 1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 0.5 C₆H₉NO₆ : 0.2 NH₄NO₃ : 4 H₂O + O₂,
        which allows for near-perpetual operation under certain atmospheric conditions."""
        
    elif "stoichiometric" in question_lower:
        return f"""Stoichiometric surplus in our system refers to the energy gain from precisely balanced chemical reactions.
        The primary reactants include glucose, ethanol, citric acid, NTA, and ammonium nitrate.
        Metal-NTA complexes serve as homogeneous catalysts, increasing reaction rates by 28-32%.
        The system maintains perfect balance between exothermic and endothermic processes."""
        
    elif "petn" in question_lower or "synthesis" in question_lower:
        return f"""Our advanced PETN (Pentaerythritol tetranitrate) micro-synthesis process now uses ammonium nitrate as the
        primary nitration source through a controlled decomposition pathway. This improved synthesis method
        has increased efficiency by 22-28% compared to traditional methods."""
    
    else:
        # Generic response for other questions about the system
        return f"""The quantum computing platform includes numerous advanced technologies including the Triple Hybrid Engine,
        Krebs Engine, and stoichiometric surplus energy generation. The system operates with six engines,
        each providing 85,000 Newtons of thrust at 89% efficiency. Could you please ask a more specific
        question about one of these components?"""

def has_api_key() -> bool:
    """Check if any AI service API key is available"""
    return bool(os.getenv("ANTHROPIC_API_KEY") or 
                os.getenv("OPENAI_API_KEY") or 
                os.getenv("GOOGLE_API_KEY"))