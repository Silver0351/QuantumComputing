"""
Refractive Illusion Simulation (Optimized Version)

This script demonstrates our theory about how a shrinking void inside a black hole could create 
the appearance of an expanding universe through refractive illusion.

This version uses pre-rendered visualizations instead of interactive simulations for better performance.
"""

import streamlit as st
import os

# Import our optimized cosmic connections tab
from components.cosmic_connections_tab import render_cosmic_connections_tab

def main():
    """Main entry point for the refractive illusion simulation"""
    st.set_page_config(
        page_title="Black Hole Refractive Theory", 
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Add a title at the top
    st.title("Black Hole Refractive Illusion Theory")
    st.markdown("""
    ### Understanding the Cosmic Expansion Illusion
    
    This simulation demonstrates our theory that cosmic expansion might be an optical illusion created by 
    viewing the universe from inside a black hole with a shrinking central void.
    
    In this model, we explore:
    - The "Crystal Ball" refractive model
    - Cosmic zooming effect visualization 
    - Black hole collapse cycle
    - Gravity tunneling escape mechanism
    - Cosmic filter test for advanced civilizations
    
    Note: This is a theoretical exploration of speculative cosmological concepts.
    """)
    
    # Create a button to transition to the full interface
    if st.button("View Full Theory Explanation", type="primary"):
        st.session_state.show_full_interface = True
    else:
        st.session_state.show_full_interface = False
    
    # Either show simplified visualization or full tab
    if st.session_state.get('show_full_interface', False):
        render_cosmic_connections_tab()
    else:
        # Show a simplified version that leads into the full theory
        st.subheader("The Refractive Illusion Model: Key Concepts")
        
        st.markdown("""
        ### 1. Refractive Illusion
        
        If we consider the possibility that our universe exists within a black hole, with a shrinking void at its center, 
        the refractive properties could create an optical illusion of expansion. As the void shrinks, light paths bend 
        differently through the medium, making distant objects appear to be moving away from us.
        """)
        
        # Show placeholder image
        if os.path.exists("assets/crystal_ball_model.png"):
            st.image("assets/crystal_ball_model.png", 
                    caption="Crystal Ball Model of a Black Hole Universe", 
                    use_container_width=True)
        else:
            # Show placeholder if the image doesn't exist
            st.info("Pre-rendered visualization will appear here. The concept shows a spherical universe with a black void at the center, where light rays bend through the medium creating a refractive illusion.")
        
        st.markdown("""
        ### 2. Cosmic Evolution Filter
        
        If our model is correct, advanced civilizations would need to develop "gravity tunneling" technology to escape 
        the impending void collapse and big bang rebirth. This creates a natural selection mechanism where only the most 
        technologically advanced species can escape to the parent universe, while others are recycled in the new big bang.
        """)
        
        # Show placeholder image
        if os.path.exists("assets/recursive_universe_cycle.png"):
            st.image("assets/recursive_universe_cycle.png", 
                    caption="Recursive Universe Structure - Black Holes as Universe Generators", 
                    use_container_width=True)
        else:
            # Show placeholder if the image doesn't exist
            st.info("Pre-rendered visualization will appear here. The concept shows a hierarchical structure where black holes in one universe give birth to new universes when they collapse, creating a recursive cosmic structure.")
        
        st.caption("Click the 'View Full Theory Explanation' button above for the complete theoretical framework.")

if __name__ == "__main__":
    main()