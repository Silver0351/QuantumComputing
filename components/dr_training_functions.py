"""
Digital Root Training Functions

This module implements training functions for:
1. Digital Root Wave Fusion Framework
2. Digital Root Configuration Components

These are specialized functions that integrate with the AI Training Tab interface
and utilize the xAI/Grok API for improved training capabilities.
"""

import os
import streamlit as st
from datetime import datetime
import time

# Import for XAI/Grok API integration
from components.new_training_functions import (
    run_dr_wave_fusion_training_new,
    run_dr_wave_fusion_proofs_training_new,
    run_dr_configuration_training_new,
    run_dr_configuration_proofs_training_new
)

def run_dr_wave_fusion_training_function():
    """Run training on the Digital Root Wave Fusion Framework"""
    st.write("Running Digital Root Wave Fusion Framework training...")
    
    try:
        # Check if we have a valid API key for XAI
        if not os.environ.get("XAI_API_KEY"):
            st.error("XAI_API_KEY environment variable not found. Please set this API key to use the Grok API.")
            return False
            
        # Call the imported function with progress updates
        with st.spinner("Running Digital Root Wave Fusion Framework training using xAI/Grok..."):
            results = run_dr_wave_fusion_training_new()
            
            if results:
                st.success("✅ Digital Root Wave Fusion Framework training completed successfully!")
                return True
            else:
                st.warning("⚠️ Digital Root Wave Fusion Framework training produced no results.")
                return False
    except Exception as e:
        st.error(f"❌ Error during Digital Root Wave Fusion Framework training: {str(e)}")
        st.write("Make sure you have valid API keys set in your environment variables (XAI_API_KEY recommended).")
        return False

def run_dr_wave_fusion_proofs_training_function():
    """Run training on the Digital Root Wave Fusion Framework mathematical proofs"""
    st.write("Running Digital Root Wave Fusion Framework mathematical proofs training...")
    
    try:
        # Check if we have a valid API key for XAI
        if not os.environ.get("XAI_API_KEY"):
            st.error("XAI_API_KEY environment variable not found. Please set this API key to use the Grok API.")
            return False
            
        # Call the imported function with progress updates
        with st.spinner("Running Digital Root Wave Fusion Framework mathematical proofs training using xAI/Grok..."):
            results = run_dr_wave_fusion_proofs_training_new()
            
            if results:
                st.success("✅ Digital Root Wave Fusion Framework mathematical proofs training completed successfully!")
                return True
            else:
                st.warning("⚠️ Digital Root Wave Fusion Framework mathematical proofs training produced no results.")
                return False
    except Exception as e:
        st.error(f"❌ Error during Digital Root Wave Fusion Framework mathematical proofs training: {str(e)}")
        st.write("Make sure you have valid API keys set in your environment variables (XAI_API_KEY recommended).")
        return False

def run_dr_configuration_training_function():
    """Run training on the Digital Root Configuration Components"""
    st.write("Running Digital Root Configuration Components training...")
    
    try:
        # Check if we have a valid API key for XAI
        if not os.environ.get("XAI_API_KEY"):
            st.error("XAI_API_KEY environment variable not found. Please set this API key to use the Grok API.")
            return False
            
        # Call the imported function with progress updates
        with st.spinner("Running Digital Root Configuration Components training using xAI/Grok..."):
            results = run_dr_configuration_training_new()
            
            if results:
                st.success("✅ Digital Root Configuration Components training completed successfully!")
                return True
            else:
                st.warning("⚠️ Digital Root Configuration Components training produced no results.")
                return False
    except Exception as e:
        st.error(f"❌ Error during Digital Root Configuration Components training: {str(e)}")
        st.write("Make sure you have valid API keys set in your environment variables (XAI_API_KEY recommended).")
        return False

def run_dr_configuration_proofs_training_function():
    """Run training on the Digital Root Configuration Components mathematical proofs"""
    st.write("Running Digital Root Configuration Components mathematical proofs training...")
    
    try:
        # Check if we have a valid API key for XAI
        if not os.environ.get("XAI_API_KEY"):
            st.error("XAI_API_KEY environment variable not found. Please set this API key to use the Grok API.")
            return False
            
        # Call the imported function with progress updates
        with st.spinner("Running Digital Root Configuration Components mathematical proofs training using xAI/Grok..."):
            results = run_dr_configuration_proofs_training_new()
            
            if results:
                st.success("✅ Digital Root Configuration Components mathematical proofs training completed successfully!")
                return True
            else:
                st.warning("⚠️ Digital Root Configuration Components mathematical proofs training produced no results.")
                return False
    except Exception as e:
        st.error(f"❌ Error during Digital Root Configuration Components mathematical proofs training: {str(e)}")
        st.write("Make sure you have valid API keys set in your environment variables (XAI_API_KEY recommended).")
        return False