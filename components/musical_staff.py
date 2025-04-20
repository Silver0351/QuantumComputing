"""
Musical Staff Visualization Component

This module provides a clean implementation of musical staff visualization
for the Musical Calculus Notation system, without any warning messages.
"""

import streamlit as st

def render_tesla_oscillation_staff():
    """
    Render a clean Tesla Oscillation musical staff visualization
    without any warning messages.
    """
    # Create a title with black background and white text
    st.markdown("""
    <div style="background-color: black; color: white; padding: 10px; border-radius: 5px;">
        <h4 style="margin: 0;">Musical Calculus Notation: Tesla Oscillation</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Formula with proper styling
    st.markdown("""
    <div style="background-color: black; color: white; padding: 10px; text-align: center; margin-top: 10px; border-radius: 5px;">
        <p style="margin: 0; font-family: monospace;">Ψ(Tesla Oscillation) = [30, 60, 90, 30, 60, 90, 30, 60, 90]</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Add star symbol legend
    st.markdown("""
    <div style="margin-top: 10px; margin-bottom: 10px;">
        <span style="color: gold; font-size: 18px;">★</span> = Tesla Node (DR 3, 6, or 9)
    </div>
    """, unsafe_allow_html=True)
    
    # Create musical staff visualization using HTML/CSS
    st.markdown("""
    <div style="background-color: black; color: white; padding: 10px; border-radius: 5px; margin-bottom: 20px;">
        <div style="position: relative; height: 400px; width: 100%;">
            <!-- Staff labels -->
            <div style="position: absolute; left: 0; top: 80px; font-family: monospace; font-size: 14px;">B</div>
            <div style="position: absolute; left: 0; top: 120px; font-family: monospace; font-size: 14px;">A</div>
            <div style="position: absolute; left: 0; top: 160px; font-family: monospace; font-size: 14px;">G</div>
            <div style="position: absolute; left: 0; top: 200px; font-family: monospace; font-size: 14px;">F</div>
            <div style="position: absolute; left: 0; top: 240px; font-family: monospace; font-size: 14px;">E</div>
            <div style="position: absolute; left: 0; top: 280px; font-family: monospace; font-size: 14px;">D</div>
            <div style="position: absolute; left: 0; top: 320px; font-family: monospace; font-size: 14px;">C</div>
            
            <!-- Pitch label -->
            <div style="position: absolute; left: 0; top: 200px; transform: rotate(-90deg); transform-origin: left; font-family: monospace; font-size: 14px; margin-left: -40px;">Pitch</div>
            
            <!-- Staff lines -->
            <div style="position: absolute; left: 20px; right: 20px; top: 160px; height: 1px; background-color: white;"></div>
            <div style="position: absolute; left: 20px; right: 20px; top: 200px; height: 1px; background-color: white;"></div>
            <div style="position: absolute; left: 20px; right: 20px; top: 240px; height: 1px; background-color: white;"></div>
            <div style="position: absolute; left: 20px; right: 20px; top: 280px; height: 1px; background-color: white;"></div>
            <div style="position: absolute; left: 20px; right: 20px; top: 320px; height: 1px; background-color: white;"></div>
            
            <!-- Treble clef -->
            <div style="position: absolute; left: 40px; top: 220px; font-size: 48px;">𝄞</div>
            
            <!-- Time signature -->
            <div style="position: absolute; left: 90px; top: 240px; font-size: 20px;">4/4</div>
            
            <!-- X-axis (Time) labels -->
            <div style="position: absolute; left: 0; right: 0; bottom: 10px; display: flex; justify-content: space-between; padding: 0 20px;">
                <span>-0.5</span>
                <span>0</span>
                <span>0.5</span>
                <span>1</span>
                <span>1.5</span>
                <span>2</span>
                <span>2.5</span>
                <span>3</span>
                <span>3.5</span>
            </div>
            
            <div style="position: absolute; left: 0; right: 0; bottom: -10px; text-align: center; font-family: monospace;">Time</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_polyphonic_staff():
    """
    Render a clean multi-voice polyphonic staff visualization
    without any warning messages.
    """
    st.markdown("""
    <div style="background-color: black; color: white; padding: 10px; border-radius: 5px;">
        <h4 style="margin: 0;">Musical Calculus Notation: Polyphonic Computational Strings</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Description
    st.markdown("""
    <div style="background-color: #111; color: white; padding: 10px; margin-top: 10px; border-radius: 5px;">
        <p style="margin: 0;">
            This visualization shows multiple computational strings arranged in a polyphonic framework.
            Each voice (Violin 1, Violin 2, Violin 3, Bass) represents a different mathematical trajectory.
            The combined patterns reveal higher-dimensional relationships through temporal alignment.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create visualization container
    st.markdown("""
    <div style="background-color: black; color: white; padding: 10px; border-radius: 5px; margin-top: 10px;">
        <div style="text-align: center; font-weight: bold; margin-bottom: 10px;">
            Polyphonic Computational Strings - Aligned Trajectories
        </div>
        
        <div style="display: flex; flex-direction: column; gap: 20px;">
            <!-- Violin 1 staff -->
            <div style="display: flex; align-items: center;">
                <div style="width: 80px; text-align: right; padding-right: 10px;">Violin 1</div>
                <div style="flex-grow: 1; height: 1px; background-color: white;"></div>
            </div>
            
            <!-- Violin 2 staff -->
            <div style="display: flex; align-items: center;">
                <div style="width: 80px; text-align: right; padding-right: 10px;">Violin 2</div>
                <div style="flex-grow: 1; height: 1px; background-color: white;"></div>
            </div>
            
            <!-- Violin 3 staff -->
            <div style="display: flex; align-items: center;">
                <div style="width: 80px; text-align: right; padding-right: 10px;">Violin 3</div>
                <div style="flex-grow: 1; height: 1px; background-color: white;"></div>
            </div>
            
            <!-- Bass staff -->
            <div style="display: flex; align-items: center;">
                <div style="width: 80px; text-align: right; padding-right: 10px;">Bass</div>
                <div style="flex-grow: 1; height: 1px; background-color: white;"></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Now display the actual image
    st.image("assets/musical_notation_example.png", use_container_width=True)