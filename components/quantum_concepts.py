import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS

def render_concepts():
    st.header("Quantum Computing Concepts")
    
    concept_tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Topological Protection",
        "Error Correction"
    ])
    
    with concept_tabs[0]:
        st.subheader("Quantum States")
        st.write("""
        Quantum states are the fundamental building blocks of quantum computation.
        They can exist in superposition of multiple classical states simultaneously.
        """)
        
    with concept_tabs[1]:
        st.subheader("Quantum Gates")
        st.write("""
        Quantum gates are the basic operations that can be performed on quantum bits.
        Common gates include:
        - Hadamard (H)
        - CNOT
        - Phase (S)
        - Toffoli
        """)
        
    with concept_tabs[2]:
        st.subheader("Topological Protection")
        st.write("""
        Topological protection provides stability to quantum states through
        geometric properties of the system.
        """)
        
    with concept_tabs[3]:
        st.subheader("Error Correction")
        st.write("""
        Quantum error correction is essential for maintaining quantum information
        integrity during computation.
        """)
