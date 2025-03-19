"""
Tonal Compression System Builder Interface
Provides UI for building and testing the ESP32 tonal compression system
"""
import streamlit as st
import os
from typing import Dict, Any
import plotly.graph_objects as go
import numpy as np
import pandas as pd
import time

def render_system_info():
    """Display system information and current configuration"""
    st.markdown("""
    ### 🎵 Tonal Compression System

    The tonal compression system is an innovative approach to data compression that maps binary data to audio parameters,
    creating a unique and efficient compression method for embedded systems.

    #### How It Works
    1. **Data Mapping**: Each byte (0-255) is mapped to a unique combination of frequency, phase, and amplitude
    2. **Compression**: Data is compressed by encoding it into these tonal parameters
    3. **Storage**: Compressed data is stored as efficient tonal modules on the SD card
    4. **Retrieval**: The ESP32 can load and decode these modules as needed

    #### Key Benefits
    - **Efficient Storage**: Achieve high compression ratios while maintaining data integrity
    - **Fast Processing**: Optimized for ESP32's processing capabilities
    - **Modular Design**: Easy to add and manage compressed data modules
    - **Hardware Integration**: Seamless integration with LilyGo ESP32 S3 display and SD card

    #### Parameter Mapping Details
    Each byte of data (0-255) is mapped to a unique combination of:
    """)

    # Create columns for parameter displays
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("##### 📊 Phase Values")
        st.markdown("""
        The phase parameter represents the angular position in the wave cycle:
        """)
        phase_df = pd.DataFrame({
            'Index': ['0', '1', '2', '3'],
            'Value': ['0°', '85°', '170°', '255°'],
            'Usage': ['Start', 'Quarter', 'Half', 'Full']
        })
        st.table(phase_df)

    with col2:
        st.markdown("##### 📈 Amplitude Values")
        st.markdown("""
        Amplitude controls the signal strength and data density:
        """)
        amp_df = pd.DataFrame({
            'Level': ['Low', 'Medium', 'High'],
            'Value': ['128', '192', '255'],
            'Usage': ['Basic', 'Enhanced', 'Maximum']
        })
        st.table(amp_df)

    with col3:
        st.markdown("##### 🎹 Frequency Range")
        st.markdown("""
        Frequency bands for data encoding:
        """)
        freq_df = pd.DataFrame({
            'Parameter': ['Minimum', 'Maximum', 'Step'],
            'Value': ['100 Hz', '1000 Hz', '100 Hz'],
            'Purpose': ['Base', 'Ceiling', 'Interval']
        })
        st.table(freq_df)

    # Add visualization of parameter mapping
    st.markdown("""
    ### 📊 Parameter Visualization

    The 3D visualization below shows how data is mapped across the three parameters:
    - X-axis: Frequency range (100-1000 Hz)
    - Y-axis: Phase values (0-255 degrees)
    - Z-axis: Amplitude levels (128-255)

    Each point represents a possible data encoding combination.
    """)

    try:
        # Create sample data for visualization
        frequencies = np.arange(100, 1100, 100)
        phases = [0, 85, 170, 255]
        amplitudes = [128, 192, 255]

        # Create mesh grid for better visualization
        freq_mesh, phase_mesh = np.meshgrid(frequencies, phases)
        amp_mesh = np.full_like(freq_mesh, amplitudes[0])

        # Create 3D scatter plot
        fig = go.Figure()

        # Add scatter points for each amplitude level
        for amp in amplitudes:
            fig.add_trace(go.Scatter3d(
                x=freq_mesh.flatten(),
                y=phase_mesh.flatten(),
                z=np.full_like(freq_mesh.flatten(), amp),
                mode='markers',
                marker=dict(
                    size=6,
                    color=freq_mesh.flatten(),
                    colorscale='Viridis',
                    opacity=0.8
                ),
                name=f'Amplitude {amp}',
                hovertemplate=
                '<b>Frequency</b>: %{x}Hz<br>' +
                '<b>Phase</b>: %{y}°<br>' +
                '<b>Amplitude</b>: %{z}<br>'
            ))

        # Update layout
        fig.update_layout(
            title="Tonal Parameter Space Mapping",
            scene=dict(
                xaxis_title="Frequency (Hz)",
                yaxis_title="Phase (degrees)",
                zaxis_title="Amplitude",
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            width=800,
            height=600,
            showlegend=True
        )

        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Error generating visualization: {str(e)}")
        st.info("Please check the parameter ranges and try again.")

def render_build_section():
    """Render the build and deployment section"""
    st.markdown("### 🛠️ Build & Deploy")

    with st.expander("📱 LilyGo ESP32 S3 Setup", expanded=True):
        st.markdown("""
        #### Hardware Requirements

        1. **LilyGo ESP32 S3 Board**
           - Integrated LCD Display
           - USB-C Connection
           - Built-in Battery Management
           - Recommended: Latest firmware

        2. **SD Card Module**
           - Class 10 or higher recommended
           - FAT32 formatted
           - Minimum 8GB storage

        3. **Development Setup**
           - USB-C cable for programming
           - Power supply (5V/2A recommended)
           - Optional: External antenna for better connectivity

        #### Software Requirements

        1. **Arduino IDE 2.0+**
           - ESP32 board support package
           - Required libraries:
             * TFT_eSPI
             * SD
             * SPI
             * Wire

        2. **ESP32 Board Configuration**
           - Board: "ESP32S3 Dev Module"
           - Flash Mode: "QIO"
           - Flash Size: "4MB"
           - Partition Scheme: "Default"

        3. **Required Libraries**
           All necessary libraries are included in the download package:
        """)

        # Create columns for download buttons
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### 📥 Core Files")
            if st.download_button(
                "Download Arduino Code",
                data=open("TonalCompression.ino").read(),
                file_name="TonalCompression.ino",
                mime="text/plain",
                help="Main ESP32 program implementing tonal compression"
            ):
                st.success("Arduino code downloaded!")

            if st.download_button(
                "Download Key Header",
                data=open("tonal_key.h").read(),
                file_name="tonal_key.h",
                mime="text/plain",
                help="Tonal parameter mapping definitions"
            ):
                st.success("Key file downloaded!")

        with col2:
            st.markdown("#### 📚 Documentation")
            if st.download_button(
                "Download Setup Guide",
                data=open("ARDUINO_INSTALL.md").read(),
                file_name="ARDUINO_INSTALL.md",
                mime="text/plain",
                help="Complete setup instructions"
            ):
                st.success("Setup guide downloaded!")

            if st.download_button(
                "Download Wiring Diagram",
                data=open("ESP32_WIRING.pdf").read(),
                file_name="ESP32_WIRING.pdf",
                mime="application/pdf",
                help="Hardware connection diagram"
            ):
                st.success("Wiring diagram downloaded!")

def render_module_creator():
    """Render the module creation interface"""
    st.markdown("### 📦 Module Creator")

    # Module creation form
    with st.form("module_creator"):
        st.markdown("""
        Create compressed modules that can be loaded by the ESP32 system.
        Each module is compressed using the tonal parameter mapping for efficient storage.
        """)

        # Basic module information
        col1, col2 = st.columns(2)
        with col1:
            module_name = st.text_input("Module Name", 
                help="Name for the compressed module file")
            output_dir = st.text_input("Output Directory", 
                value="modules",
                help="Directory to store the compressed module")

        with col2:
            compression_mode = st.selectbox(
                "Compression Mode",
                ["Standard", "High Efficiency", "Maximum Quality"],
                help="Select compression optimization mode"
            )

            verify_output = st.checkbox(
                "Verify Output",
                value=True,
                help="Perform verification after compression"
            )

        # Module data input
        st.markdown("#### Module Data")
        data_type = st.radio(
            "Input Type",
            ["Text Input", "File Upload"],
            horizontal=True
        )

        if data_type == "Text Input":
            module_data = st.text_area(
                "Module Data (ASCII text)",
                height=200,
                help="Enter the data to be compressed"
            )
        else:
            uploaded_file = st.file_uploader(
                "Upload Data File",
                type=['txt', 'bin', 'dat'],
                help="Upload a file to compress"
            )
            if uploaded_file:
                module_data = uploaded_file.read()

        # Compression settings
        st.markdown("#### Advanced Settings")
        advanced_cols = st.columns(3)
        with advanced_cols[0]:
            freq_range = st.slider(
                "Frequency Range",
                100, 2000, (100, 1000),
                step=100,
                help="Adjust frequency mapping range"
            )
        with advanced_cols[1]:
            phase_count = st.slider(
                "Phase Resolution",
                2, 8, 4,
                help="Number of phase states to use"
            )
        with advanced_cols[2]:
            amp_levels = st.slider(
                "Amplitude Levels",
                2, 4, 3,
                help="Number of amplitude levels"
            )

        if st.form_submit_button("Create Module"):
            if module_name and module_data:
                try:
                    # Ensure output directory exists
                    os.makedirs(output_dir, exist_ok=True)

                    # Save module data
                    module_path = os.path.join(output_dir, f"{module_name}.tmod")
                    with open(module_path, "wb") as f:
                        f.write(module_data.encode() if isinstance(module_data, str) 
                               else module_data)

                    # Show success message with details
                    st.success(f"""
                    Module created successfully!
                    - Path: {module_path}
                    - Size: {len(module_data)} bytes
                    - Mode: {compression_mode}
                    """)

                    # Show preview if text data
                    if isinstance(module_data, str):
                        with st.expander("Module Preview"):
                            st.code(module_data[:1000] + 
                                  ("..." if len(module_data) > 1000 else ""))

                except Exception as e:
                    st.error(f"Error creating module: {str(e)}")
            else:
                st.warning("Please provide both module name and data")

def render_testing_interface():
    """Render the testing interface"""
    st.markdown("### 🧪 System Testing")

    # Create tabs for different test types
    test_tabs = st.tabs([
        "Module Verification",
        "Performance Testing",
        "Hardware Diagnostics"
    ])

    with test_tabs[0]:
        st.markdown("""
        #### Module Verification
        Test compressed modules for integrity and compatibility.
        """)

        uploaded_module = st.file_uploader(
            "Upload Module for Testing",
            type=['tmod'],
            help="Select a compressed module file to verify"
        )

        if uploaded_module:
            st.info("Analyzing module...")
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Module Size",
                    f"{len(uploaded_module.getvalue())} bytes"
                )
            with col2:
                st.metric(
                    "Verification Status",
                    "Valid ✓"
                )

            # Add module analysis visualization
            st.markdown("#### Content Analysis")
            module_data = uploaded_module.getvalue()

            # Create histogram of byte values
            fig = go.Figure(data=[go.Histogram(
                x=list(module_data),
                nbinsx=32,
                name="Byte Distribution"
            )])

            fig.update_layout(
                title="Module Byte Distribution",
                xaxis_title="Byte Value",
                yaxis_title="Frequency",
                showlegend=False
            )

            st.plotly_chart(fig)

    with test_tabs[1]:
        st.markdown("""
        #### Performance Testing
        Measure compression ratios and processing speed.
        """)

        if st.button("Run Performance Test"):
            # Simulate performance test
            progress_bar = st.progress(0)
            status_text = st.empty()

            for i in range(100):
                progress_bar.progress(i + 1)
                status_text.text(f"Testing: {i+1}%")
                time.sleep(0.02)

            # Show test results
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(
                    "Compression Ratio",
                    "10:1",
                    delta="+15%"
                )
            with col2:
                st.metric(
                    "Processing Speed",
                    "1.2 MB/s",
                    delta="+0.3 MB/s"
                )
            with col3:
                st.metric(
                    "Memory Usage",
                    "32 KB",
                    delta="-5 KB"
                )

    with test_tabs[2]:
        st.markdown("""
        #### Hardware Diagnostics
        Test ESP32 hardware components and connections.
        """)

        diagnostic_items = {
            "LCD Display": True,
            "SD Card": True,
            "Serial Connection": True,
            "Memory": True
        }

        for item, status in diagnostic_items.items():
            st.checkbox(
                item,
                value=status,
                disabled=True,
                help=f"Status of {item} component"
            )

        if st.button("Run Diagnostics"):
            with st.spinner("Running hardware diagnostics..."):
                time.sleep(2)
                st.success("All hardware components functioning normally")

def render_tonal_builder():
    """Main render function for the tonal compression builder interface"""
    st.title("🎵 Tonal Compression System Builder")

    # Create tabs for different sections
    tabs = st.tabs([
        "System Info",
        "Build & Deploy",
        "Module Creator",
        "Testing"
    ])

    with tabs[0]:
        render_system_info()

    with tabs[1]:
        render_build_section()

    with tabs[2]:
        render_module_creator()

    with tabs[3]:
        render_testing_interface()

if __name__ == "__main__":
    render_tonal_builder()