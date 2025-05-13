"""
Image Analysis Tab Component

This component provides an interface for analyzing images using either OpenAI's GPT-4o
or xAI's Grok-vision models. Users can upload images and get detailed analyses.
"""

import streamlit as st
import os
import time
import tempfile
from datetime import datetime
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from PIL import Image, ImageOps, ImageEnhance
import matplotlib.pyplot as plt
import cv2

# Import the AI integrations
import sys
import importlib.util

# Dynamically import the OpenAI and xAI modules if they exist
openai_integration = None
xai_integration = None

try:
    import openai_integration
except ImportError:
    try:
        # Try dynamic import if standard import fails
        if os.path.exists("openai_integration.py"):
            spec = importlib.util.spec_from_file_location("openai_integration", "openai_integration.py")
            if spec and spec.loader:
                openai_integration = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(openai_integration)
    except Exception as e:
        print(f"Error importing OpenAI integration: {e}")

try:
    import xai_integration
except ImportError:
    try:
        # Try dynamic import if standard import fails
        if os.path.exists("xai_integration.py"):
            spec = importlib.util.spec_from_file_location("xai_integration", "xai_integration.py")
            if spec and spec.loader:
                xai_integration = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(xai_integration)
    except Exception as e:
        print(f"Error importing xAI integration: {e}")


def render_image_analysis_tab():
    """Render the image analysis tab in the Streamlit app"""
    
    st.header("🖼️ Quantum Image Analysis")
    
    # Check if we have access to either API
    have_openai = openai_integration is not None and os.environ.get("OPENAI_API_KEY") is not None
    have_xai = xai_integration is not None and os.environ.get("XAI_API_KEY") is not None
    
    if not (have_openai or have_xai):
        st.warning("No AI vision API keys available. Please add OPENAI_API_KEY or XAI_API_KEY to your environment variables.")
        return
    
    # Create tabs for different analysis options
    tab1, tab2, tab3 = st.tabs(["🧠 Basic Analysis", "🔄 Comparative Analysis", "⚙️ Advanced Processing"])
    
    with tab1:
        st.subheader("Basic Image Analysis")
        st.write("Upload an image to analyze its quantum and mathematical properties")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Image upload
            uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png", "bmp"])
            
            # Model selection
            model_options = []
            if have_openai:
                model_options.append("OpenAI GPT-4o")
            if have_xai:
                model_options.append("xAI Grok-vision")
                
            if len(model_options) > 1:
                selected_model = st.radio("Select Vision Model", model_options)
            else:
                selected_model = model_options[0] if model_options else None
            
            # Analysis prompt
            custom_prompt = st.text_area(
                "Custom analysis prompt (optional)", 
                "Analyze this image in the context of quantum physics, resonant circuits, and vortex mathematics. Identify any patterns related to the digital root system or Tesla nodes (3,6,9).",
                height=100
            )
            
            # Analysis button
            analyze_button = st.button("🔍 Analyze Image", type="primary")
        
        with col2:
            if uploaded_file is not None:
                # Display uploaded image
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image", use_container_width=True)
                
                # Save the uploaded file to a temporary file
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                temp_file_path = temp_file.name
                temp_file.close()
                
                # Save the image to the temporary file
                image.save(temp_file_path)
                
                # Create placeholder for analysis result
                analysis_result = st.empty()
                
                # Perform analysis when button is clicked
                if analyze_button:
                    with st.spinner("Analyzing image..."):
                        try:
                            if selected_model == "OpenAI GPT-4o" and have_openai and openai_integration and hasattr(openai_integration, 'analyze_image'):
                                result = openai_integration.analyze_image(temp_file_path, custom_prompt)
                            elif selected_model == "xAI Grok-vision" and have_xai and xai_integration and hasattr(xai_integration, 'analyze_image'):
                                result = xai_integration.analyze_image(temp_file_path, custom_prompt)
                            else:
                                result = "Error: Selected model is not available"
                                
                            # Display the analysis result
                            analysis_result.markdown(f"### Analysis Results\n{result}")
                            
                            # Save analysis to session state for future reference
                            if "analysis_history" not in st.session_state:
                                st.session_state.analysis_history = []
                                
                            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            st.session_state.analysis_history.append({
                                "timestamp": timestamp,
                                "model": selected_model,
                                "result": result,
                                "image_path": temp_file_path  # Store path for reference
                            })
                            
                        except Exception as e:
                            analysis_result.error(f"Error analyzing image: {str(e)}")
                            # Clean up the temporary file
                            if os.path.exists(temp_file_path):
                                os.unlink(temp_file_path)
            else:
                st.info("Please upload an image to analyze")
    
    with tab2:
        st.subheader("Comparative Analysis")
        
        if not (have_openai and have_xai):
            st.warning("Comparative analysis requires both OpenAI and xAI API keys")
        else:
            st.write("Upload an image to analyze with both OpenAI GPT-4o and xAI Grok models for comparison")
            
            uploaded_file_comp = st.file_uploader("Choose an image file for comparison", type=["jpg", "jpeg", "png", "bmp"], key="comp_file")
            
            if uploaded_file_comp is not None:
                # Display uploaded image
                image_comp = Image.open(uploaded_file_comp)
                st.image(image_comp, caption="Uploaded Image for Comparison", width=400)
                
                # Save the uploaded file to a temporary file
                temp_file_comp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
                temp_file_path_comp = temp_file_comp.name
                temp_file_comp.close()
                
                # Save the image to the temporary file
                image_comp.save(temp_file_path_comp)
                
                # Comparison prompt
                comp_prompt = st.text_area(
                    "Comparison prompt", 
                    "Compare this image to known quantum resonance patterns, including Tesla nodes, enneagonal structures, and vortex mathematics. Identify visual representations of digital root patterns if present.",
                    height=100,
                    key="comp_prompt"
                )
                
                # Analysis button
                comp_button = st.button("🔄 Compare Analyses", type="primary", key="comp_button")
                
                if comp_button:
                    col1, col2 = st.columns(2)
                    
                    with st.spinner("Performing comparative analysis..."):
                        try:
                            # Get analyses from both models with error handling
                            openai_result = "OpenAI analysis not available" 
                            xai_result = "xAI analysis not available"
                            
                            if openai_integration and hasattr(openai_integration, 'analyze_image'):
                                openai_result = openai_integration.analyze_image(temp_file_path_comp, comp_prompt)
                            
                            if xai_integration and hasattr(xai_integration, 'analyze_image'):
                                xai_result = xai_integration.analyze_image(temp_file_path_comp, comp_prompt)
                            
                            # Display results side by side
                            with col1:
                                st.markdown("### OpenAI GPT-4o Analysis")
                                st.markdown(openai_result)
                                
                            with col2:
                                st.markdown("### xAI Grok-vision Analysis")
                                st.markdown(xai_result)
                                
                            # Save comparative analysis to session state
                            if "comparative_history" not in st.session_state:
                                st.session_state.comparative_history = []
                                
                            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            st.session_state.comparative_history.append({
                                "timestamp": timestamp,
                                "openai_result": openai_result,
                                "xai_result": xai_result,
                                "image_path": temp_file_path_comp
                            })
                            
                        except Exception as e:
                            st.error(f"Error performing comparative analysis: {str(e)}")
                            
                        finally:
                            # Clean up the temporary file when done
                            if os.path.exists(temp_file_path_comp):
                                os.unlink(temp_file_path_comp)
            else:
                st.info("Please upload an image for comparative analysis")
    
    with tab3:
        st.subheader("Advanced Image Processing")
        st.write("Apply quantum-inspired image processing techniques")
        
        uploaded_file_adv = st.file_uploader("Choose an image file for processing", type=["jpg", "jpeg", "png", "bmp"], key="adv_file")
        
        if uploaded_file_adv is not None:
            # Read the image
            image_adv = Image.open(uploaded_file_adv)
            
            # Convert PIL Image to numpy array for OpenCV processing
            image_array = np.array(image_adv)
            
            # Create tabs for different processing options
            proc_tab1, proc_tab2, proc_tab3 = st.tabs(["Edge Detection", "Frequency Domain", "Digital Root Filter"])
            
            with proc_tab1:
                st.write("Apply edge detection to highlight structural patterns")
                
                edge_method = st.selectbox(
                    "Edge Detection Method", 
                    ["Canny", "Sobel", "Laplacian"]
                )
                
                if edge_method == "Canny":
                    threshold1 = st.slider("Threshold 1", 0, 255, 100)
                    threshold2 = st.slider("Threshold 2", 0, 255, 200)
                    
                    # Convert to grayscale
                    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) > 2 else image_array
                    
                    # Apply Canny edge detection
                    edges = cv2.Canny(gray, threshold1, threshold2)
                    
                    # Display original and processed images
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image_adv, caption="Original Image", use_container_width=True)
                    with col2:
                        st.image(edges, caption="Canny Edge Detection", use_container_width=True)
                        
                elif edge_method == "Sobel":
                    # Convert to grayscale
                    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) > 2 else image_array
                    
                    # Apply Sobel edge detection
                    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
                    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
                    sobel_combined = cv2.magnitude(sobelx, sobely)
                    
                    # Normalize the result for display
                    sobel_combined = cv2.normalize(sobel_combined, np.zeros_like(sobel_combined), 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
                    
                    # Display original and processed images
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image_adv, caption="Original Image", use_container_width=True)
                    with col2:
                        st.image(sobel_combined, caption="Sobel Edge Detection", use_container_width=True)
                        
                elif edge_method == "Laplacian":
                    # Convert to grayscale
                    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) > 2 else image_array
                    
                    # Apply Laplacian edge detection
                    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
                    
                    # Normalize the result for display
                    laplacian = cv2.normalize(laplacian, np.zeros_like(laplacian), 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
                    
                    # Display original and processed images
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image_adv, caption="Original Image", use_container_width=True)
                    with col2:
                        st.image(laplacian, caption="Laplacian Edge Detection", use_container_width=True)
            
            with proc_tab2:
                st.write("Analyze the image in the frequency domain using Fourier Transform")
                
                # Convert to grayscale
                gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) > 2 else image_array
                
                # Apply Fourier Transform
                f_transform = np.fft.fft2(gray)
                f_shift = np.fft.fftshift(f_transform)
                magnitude_spectrum = 20 * np.log(np.abs(f_shift) + 1)
                
                # Normalize for display
                magnitude_spectrum = cv2.normalize(magnitude_spectrum, np.zeros_like(magnitude_spectrum), 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
                
                # Display original and frequency domain images
                col1, col2 = st.columns(2)
                with col1:
                    st.image(image_adv, caption="Original Image", use_container_width=True)
                with col2:
                    st.image(magnitude_spectrum, caption="Frequency Domain (FFT)", use_container_width=True)
                    
                # Add Fourier analysis button
                if st.button("🔍 Analyze Frequency Patterns"):
                    # Create a plot of frequency distribution
                    fig, ax = plt.subplots(figsize=(10, 6))
                    
                    # Get a 1D profile of the frequency spectrum (center lines)
                    height, width = magnitude_spectrum.shape
                    center_row = magnitude_spectrum[height//2, :]
                    center_col = magnitude_spectrum[:, width//2]
                    
                    ax.plot(center_row, label="Horizontal Frequency Profile")
                    ax.plot(center_col, label="Vertical Frequency Profile")
                    ax.set_title("Frequency Distribution Profile")
                    ax.set_xlabel("Frequency")
                    ax.set_ylabel("Magnitude")
                    ax.legend()
                    ax.grid(True)
                    
                    st.pyplot(fig)
                    
                    # Display analysis text
                    st.markdown("### Frequency Analysis")
                    st.markdown("""
                    **Key Observations:**
                    - Central bright spot indicates the image's DC component (average brightness)
                    - Symmetric patterns show structural regularity in the image
                    - Bright areas away from center represent high-frequency details (edges, textures)
                    - The frequency distribution can reveal hidden patterns or periodicities
                    """)
            
            with proc_tab3:
                st.write("Apply a Digital Root Filter to highlight Tesla node patterns in the image")
                
                # Function to calculate digital root
                def digital_root(n):
                    """Calculate the digital root of a number (1-9)"""
                    if n == 0:
                        return 0
                    return 1 + ((n - 1) % 9)
                
                # Create filter to highlight Tesla nodes (3, 6, 9)
                gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) > 2 else image_array
                
                # Normalize pixel values to 1-9 range
                # Create a replacement for cv2.normalize to avoid errors
                min_val, max_val = gray.min(), gray.max()
                normalized = ((gray - min_val) / (max_val - min_val)) * (9 - 1) + 1
                
                # Apply digital root to each pixel
                dr_image = np.zeros_like(normalized)
                for i in range(normalized.shape[0]):
                    for j in range(normalized.shape[1]):
                        dr_image[i, j] = digital_root(int(normalized[i, j]))
                
                # Create a mask for Tesla nodes (3, 6, 9)
                tesla_mask = np.zeros_like(dr_image)
                tesla_mask[dr_image == 3] = 255
                tesla_mask[dr_image == 6] = 255
                tesla_mask[dr_image == 9] = 255
                
                # Apply the mask as an overlay
                overlay = image_array.copy() if len(image_array.shape) > 2 else cv2.cvtColor(image_array, cv2.COLOR_GRAY2RGB)
                overlay[:, :, 2] = np.maximum(overlay[:, :, 2], tesla_mask)  # Highlight in red channel
                
                # Create a heatmap of digital roots
                normalized_dr = cv2.normalize(dr_image, np.zeros_like(dr_image), 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
                heatmap = cv2.applyColorMap(normalized_dr, cv2.COLORMAP_JET)
                
                # Display results
                col1, col2 = st.columns(2)
                with col1:
                    st.image(image_adv, caption="Original Image", use_container_width=True)
                    st.image(overlay, caption="Tesla Nodes Overlay (3,6,9)", use_container_width=True)
                
                with col2:
                    # Create a legend for digital roots
                    fig, ax = plt.subplots(figsize=(6, 1))
                    cmap = plt.cm.get_cmap('jet', 9)
                    cbar = plt.colorbar(plt.cm.ScalarMappable(cmap=cmap), cax=ax, orientation='horizontal', ticks=np.arange(1, 10))
                    cbar.set_label('Digital Root Value')
                    st.pyplot(fig)
                    
                    st.image(heatmap, caption="Digital Root Heatmap", use_container_width=True)
                
                # Display Tesla node distribution
                tesla_distribution = {
                    3: np.sum(dr_image == 3),
                    6: np.sum(dr_image == 6),
                    9: np.sum(dr_image == 9)
                }
                total_pixels = dr_image.size
                tesla_total = sum(tesla_distribution.values())
                
                st.markdown("### Tesla Node Distribution")
                
                # Create a pie chart of digital root distribution
                fig = go.Figure(data=[go.Pie(
                    labels=['DR=1', 'DR=2', 'DR=3 (Tesla)', 'DR=4', 'DR=5', 
                            'DR=6 (Tesla)', 'DR=7', 'DR=8', 'DR=9 (Tesla)'],
                    values=[
                        np.sum(dr_image == 1),
                        np.sum(dr_image == 2),
                        np.sum(dr_image == 3),
                        np.sum(dr_image == 4),
                        np.sum(dr_image == 5),
                        np.sum(dr_image == 6),
                        np.sum(dr_image == 7),
                        np.sum(dr_image == 8),
                        np.sum(dr_image == 9)
                    ],
                    hole=.3,
                    marker_colors=['#CCCCCC', '#CCCCCC', '#FF5733', '#CCCCCC', '#CCCCCC', 
                                  '#FF5733', '#CCCCCC', '#CCCCCC', '#FF5733']
                )])
                
                fig.update_layout(title="Digital Root Distribution")
                st.plotly_chart(fig, use_container_width=True)
                
                st.markdown(f"""
                - **Total Tesla Nodes (3,6,9):** {tesla_total:,} pixels ({tesla_total / total_pixels * 100:.2f}% of image)
                - **Node 3:** {tesla_distribution[3]:,} pixels ({tesla_distribution[3] / total_pixels * 100:.2f}%)
                - **Node 6:** {tesla_distribution[6]:,} pixels ({tesla_distribution[6] / total_pixels * 100:.2f}%)
                - **Node 9:** {tesla_distribution[9]:,} pixels ({tesla_distribution[9] / total_pixels * 100:.2f}%)
                """)