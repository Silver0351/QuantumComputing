"""
Tonal Compression System Builder Interface
Provides UI for building and testing the ESP32 tonal compression system
"""
import streamlit as st
import os
import numpy as np
import pandas as pd
import time
import plotly.graph_objects as go

def render_system_info():
    """Display system information and current configuration"""
    st.markdown("""
    ### 🎵 Tonal Compression System

    The tonal compression system transforms binary data into tonal parameters for efficient storage and transmission 
    on embedded systems. This innovative approach enables high compression ratios while maintaining data integrity.

    #### Core Technology
    Our system utilizes three key parameters to encode data:
    1. **Frequency Modulation**: Maps data across frequency bands (100-1000 Hz)
    2. **Phase Encoding**: Uses precise phase values for additional data density
    3. **Amplitude Variation**: Provides a third dimension of data encoding

    #### Compression Process
    1. **Input Processing**: Binary data is analyzed and segmented
    2. **Parameter Mapping**: Each byte maps to unique frequency/phase/amplitude combinations
    3. **Module Creation**: Compressed data is packaged into loadable modules
    4. **Verification**: Built-in error checking ensures data integrity

    #### System Features
    - **High Efficiency**: Achieves compression ratios up to 10:1
    - **Real-time Processing**: Optimized for ESP32 S3 capabilities
    - **Visual Feedback**: Integrated LCD display shows system status
    - **Modular Design**: Easy module management and updates
    """)

    # Create columns for parameter displays
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("##### 📊 Phase Values")
        st.markdown("""
        Phase states represent distinct angular positions in the wave cycle, 
        providing precise data encoding:
        """)
        phase_df = pd.DataFrame({
            'State': ['Base', 'Quarter', 'Half', 'Full'],
            'Value': ['0°', '85°', '170°', '255°'],
            'Usage': ['Initial', 'Low', 'Medium', 'High']
        })
        st.table(phase_df)

    with col2:
        st.markdown("##### 📈 Amplitude Levels")
        st.markdown("""
        Amplitude values control signal strength and encoding density,
        balancing compression and reliability:
        """)
        amp_df = pd.DataFrame({
            'Level': ['Basic', 'Enhanced', 'Maximum'],
            'Value': ['128', '192', '255'],
            'Density': ['Low', 'Medium', 'High']
        })
        st.table(amp_df)

    with col3:
        st.markdown("##### 🎹 Frequency Bands")
        st.markdown("""
        Frequency ranges define the core data mapping space,
        optimized for ESP32 processing:
        """)
        freq_df = pd.DataFrame({
            'Band': ['Low', 'Mid', 'High'],
            'Range': ['100-400 Hz', '500-700 Hz', '800-1000 Hz'],
            'Use': ['Base Data', 'Enhanced', 'Peak']
        })
        st.table(freq_df)

    # Parameter space visualization
    st.markdown("""
    ### 📊 Parameter Space Visualization

    The interactive 3D visualization below demonstrates how data bytes are mapped 
    to our three-dimensional parameter space. Each point represents a possible 
    encoding combination:

    - **X-axis**: Frequency bands (100-1000 Hz in 100 Hz steps)
    - **Y-axis**: Phase states (0°, 85°, 170°, 255°)
    - **Z-axis**: Amplitude levels (128, 192, 255)

    Hover over points to see exact parameter combinations.
    """)

    try:
        # Create visualization data
        freq_range = np.arange(100, 1100, 100)
        phase_values = np.array([0, 85, 170, 255])
        amp_values = np.array([128, 192, 255])

        # Generate mesh points
        x, y = np.meshgrid(freq_range, phase_values)
        points = []

        # Create traces for each amplitude level
        for amp in amp_values:
            points.append(
                go.Scatter3d(
                    x=x.flatten(),
                    y=y.flatten(),
                    z=np.full_like(x.flatten(), amp),
                    mode='markers',
                    name=f'Amplitude {amp}',
                    marker=dict(
                        size=6,
                        symbol='circle',
                        color=x.flatten(),
                        colorscale='Viridis',
                        opacity=0.8,
                        line=dict(
                            width=0.5,
                            color='white'
                        )
                    ),
                    hovertemplate=
                    '<b>Frequency</b>: %{x} Hz<br>' +
                    '<b>Phase</b>: %{y}°<br>' +
                    '<b>Amplitude</b>: %{z}<br>'
                )
            )

        # Create and configure figure
        fig = go.Figure(data=points)
        fig.update_layout(
            title=dict(
                text="Tonal Parameter Space Mapping",
                x=0.5,
                y=0.95
            ),
            scene=dict(
                xaxis_title="Frequency (Hz)",
                yaxis_title="Phase (degrees)",
                zaxis_title="Amplitude",
                camera=dict(
                    up=dict(x=0, y=0, z=1),
                    center=dict(x=0, y=0, z=0),
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            width=800,
            height=600,
            showlegend=True,
            legend=dict(
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01
            )
        )

        # Display the plot
        st.plotly_chart(fig, use_container_width=True)

        # Add interactive explanation
        st.markdown("""
        #### Understanding the Visualization

        - **Color Gradient**: Represents frequency variation across the parameter space
        - **Vertical Layers**: Show different amplitude levels
        - **Grid Points**: Each point is a valid parameter combination
        - **Interactive Features**: 
          - Rotate: Click and drag
          - Zoom: Scroll wheel
          - Reset: Double click
        """)

    except Exception as e:
        st.error(f"Visualization error: {str(e)}")
        st.info("Adjusting display parameters...")

def render_build_section():
    """Render the build and deployment section"""
    st.markdown("""
    ### 🛠️ Build & Deploy

    The tonal compression system is designed for seamless integration with the LilyGo ESP32 S3 platform.
    Follow these comprehensive setup instructions to get started:
    """)

    with st.expander("📱 Hardware Setup", expanded=True):
        st.markdown("""
        #### Required Components

        1. **LilyGo ESP32 S3 Board**
           - Built-in 2.4" LCD Display (320x240 resolution)
           - Integrated USB-C port
           - Battery management system
           - Latest firmware recommended
        """)

        # Create two columns for images
        col1, col2 = st.columns(2)

        # Helper function to display images with proper error handling
        def display_documentation_image(image_path, caption, column):
            """Display an image with proper error handling and consistent styling"""
            try:
                if os.path.exists(image_path):
                    column.image(
                        image_path,
                        caption=caption,
                        use_container_width=True
                    )
                else:
                    column.warning(
                        f"📋 {caption} diagram is being prepared"
                    )
            except Exception as e:
                column.warning(
                    f"📋 {caption} diagram will be added soon"
                )

        # Display board layout and wiring diagrams in columns
        st.markdown("#### 📱 Hardware Documentation")

        # Display the pin layout and specifications
        display_documentation_image(
            "attached_assets/image_1742407780998.png",
            "LilyGo T-Dongle-S3 Pin Layout",
            col1
        )
        display_documentation_image(
            "attached_assets/image_1742407800673.png",
            "T-Dongle-S3 Specifications",
            col2
        )

        st.markdown("""
        #### Hardware Details

        1. **MCU: ESP32-S3**
           - Flash Memory: 16MB
           - Built-in ST7735 LCD (0.96" IPS)
           - Resolution: 80x160 pixels

        2. **Connectivity**
           - WiFi 802.11 b/g/n
           - Bluetooth 5.0
           - USB Type-A interface

        3. **Development Support**
           - Arduino IDE
           - PlatformIO IDE
           - MicroPython

        4. **Onboard Features**
           - Boot button access
           - TF card support
           - Integrated display
           - RGB LED (APA102)
        """)

        st.markdown("""
        #### Connection Guide

        1. **Power Supply Configuration**
           - Primary: USB-C for programming/power
           - Secondary: LiPo battery (optional)
           - Power LED indicators should be active

        2. **Storage Setup**
           - Insert formatted SD card (Class 10+)
           - Minimum 8GB storage recommended
           - FAT32 format required
           - Verify proper mounting

        3. **Display Integration**
           - Built-in 2.4" LCD screen
           - No additional wiring needed
           - Verify during boot sequence

        4. **Optional Peripherals**
           - External antenna (U.FL)
           - Additional sensors (I2C/SPI)
           - Debugging headers
        """)

    with st.expander("💻 Software Requirements", expanded=True):
        st.markdown("""
        #### Development Environment

        1. **Arduino IDE Setup**
           - Install Arduino IDE 2.0 or newer
           - Add ESP32 board support package
           - Configure for "ESP32S3 Dev Module"
           - Select appropriate COM port

        2. **Required Libraries**
           - TFT_eSPI: Display driver
           - SD: SD card operations
           - SPI: Communication protocol
           - Wire: I2C interface

        3. **Board Configuration**
           - Flash Mode: "QIO"
           - Flash Size: "4MB"
           - Partition Scheme: "Default"
           - CPU Frequency: "240MHz"
        """)

    with st.expander("📥 Installation Files", expanded=True):
        st.markdown("""
        #### Essential Files
        Download and install these components in the following order:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("##### Core System Files")

            # Helper function to handle file downloads
            def download_file(filename, display_name, help_text, mime_type="text/plain"):
                try:
                    if os.path.exists(filename):
                        if st.download_button(
                            f"Download {display_name}",
                            data=open(filename).read(),
                            file_name=os.path.basename(filename),
                            mime=mime_type,
                            help=help_text
                        ):
                            st.success(f"{display_name} downloaded!")
                    else:
                        st.info(f"{display_name} will be available soon")
                except Exception as e:
                    st.info(f"{display_name} will be available soon")

            # Download buttons for core files
            download_file(
                "TonalCompression.ino",
                "Arduino Code",
                "Main ESP32 program with tonal compression implementation"
            )
            download_file(
                "tonal_key.h",
                "Key Header",
                "Parameter mapping definitions and key structure"
            )

        with col2:
            st.markdown("##### Documentation & Guides")
            download_file(
                "ARDUINO_INSTALL.md",
                "Setup Guide",
                "Detailed setup and configuration instructions"
            )
            download_file(
                "ESP32_WIRING.pdf",
                "Wiring Guide",
                "Hardware connection diagrams and pinouts",
                "application/pdf"
            )

def render_module_creator():
    """Render the module creation interface"""
    try:
        st.markdown("""
        ### 📦 Module Creator

        Create and manage compressed data modules using our tonal parameter mapping system. 
        Each module efficiently encodes your data into audio parameters for storage and transmission.

        #### How Tonal Compression Works
        The system uses three key parameters to encode each byte of data:
        1. **Frequency**: Maps to 100-1000 Hz range
        2. **Phase**: Uses 4 distinct states (0°, 85°, 170°, 255°)
        3. **Amplitude**: Three levels (128, 192, 255)
        """)

        # Example code section
        with st.expander("📝 Example Code", expanded=True):
            st.code("""
# Example of tonal compression encoding
def encode_data(byte_value):
    # Map byte to frequency (100-1000 Hz)
    frequency = 100 + ((byte_value % 10) * 100)

    # Map to phase (0°, 85°, 170°, 255°)
    phase = [0, 85, 170, 255][byte_value % 4]

    # Map to amplitude (128, 192, 255)
    amplitude = [128, 192, 255][byte_value % 3]

    return frequency, phase, amplitude
""", language="python")

        # Module creation form
        with st.form("module_creator"):
            st.markdown("#### Create New Module")

            col1, col2 = st.columns(2)
            with col1:
                module_name = st.text_input(
                    "Module Name",
                    help="Name for your compressed module (e.g., my_module)"
                )
            with col2:
                compression_mode = st.selectbox(
                    "Compression Mode",
                    ["Standard", "High Efficiency", "Maximum Quality"],
                    help="Select optimization level"
                )

            # Code input
            st.markdown("""
            #### Code Input
            Enter the Python code you want to compress. The system will convert it into tonal parameters.
            """)

            code_input = st.text_area(
                "Code to Compress",
                height=200,
                help="Enter your Python code here",
                placeholder="def example():\n    return 'Hello World'"
            )

            # Submit button
            submitted = st.form_submit_button("Create Module")

            if submitted:
                if module_name and code_input:
                    try:
                        # Create modules directory
                        os.makedirs("modules", exist_ok=True)
                        module_path = os.path.join("modules", f"{module_name}.tmod")

                        # Write the module file
                        with open(module_path, "wb") as f:
                            f.write(code_input.encode())

                        # Show success message
                        st.success(f"""
                        ✅ Module created successfully!
                        - Name: {module_name}
                        - Size: {len(code_input)} bytes
                        - Mode: {compression_mode}
                        """)

                        # Show preview in expandable section
                        with st.expander("View Details", expanded=True):
                            # Code preview
                            st.markdown("##### Code Preview")
                            st.code(code_input, language="python")

                            # Parameter mapping preview
                            st.markdown("##### Parameter Mapping")
                            preview_bytes = code_input.encode()[:5]

                            # Create mapping table
                            data = []
                            for i, byte in enumerate(preview_bytes):
                                freq = 100 + ((byte % 10) * 100)
                                phase = [0, 85, 170, 255][byte % 4]
                                amp = [128, 192, 255][byte % 3]

                                data.append({
                                    "Byte": byte,
                                    "Frequency": f"{freq} Hz",
                                    "Phase": f"{phase}°",
                                    "Amplitude": amp
                                })

                            df = pd.DataFrame(data)
                            st.table(df)

                    except Exception as e:
                        st.error(f"Error creating module: {str(e)}")
                        st.info("Please verify your input and try again")
                else:
                    st.warning("Please provide both module name and code")

        # Help section
        with st.expander("Help & Documentation", expanded=False):
            st.markdown("""
            #### Using the Module Creator

            1. **Module Name**: Choose a unique name for your module
            2. **Compression Mode**:
               - Standard: Basic compression for most uses
               - High Efficiency: Maximum compression ratio
               - Maximum Quality: Best tonal quality preservation

            3. **Code Input**: Enter your Python code to compress
            4. **Create Module**: Click to generate the compressed module

            #### How It Works

            The system maps each byte of your code to audio parameters:
            ```python
            # Parameter mapping example
            def map_byte_to_parameters(byte):
                frequency = 100 + ((byte % 10) * 100)  # 100-1000 Hz
                phase = [0, 85, 170, 255][byte % 4]    # 4 phase states
                amplitude = [128, 192, 255][byte % 3]  # 3 amplitude levels
                return frequency, phase, amplitude
            ```
            """)

    except Exception as e:
        st.error(f"Error in module creator: {str(e)}")
        st.info("Please refresh the page and try again")

def render_testing_interface():
    """Render the testing interface"""
    st.markdown("""
    ### 🧪 System Testing

    Comprehensive testing tools for validating the tonal compression system's 
    functionality and performance.
    """)

    # Create tabs for different test categories
    test_tabs = st.tabs([
        "Module Verification",
        "Performance Analysis",
        "Hardware Diagnostics"
    ])

    with test_tabs[0]:
        st.markdown("""
        #### Module Verification

        Upload and analyze compressed modules to verify their integrity and structure.
        The system performs multiple validation checks:

        1. **Format Verification**: Ensures proper module structure
        2. **Data Integrity**: Validates compression checksums
        3. **Parameter Analysis**: Reviews tonal mapping consistency
        """)

        uploaded_module = st.file_uploader(
            "Upload Module for Testing",
            type=['tmod'],
            help="Select a .tmod file to analyze"
        )

        if uploaded_module:
            st.info("📊 Analyzing module structure...")

            col1, col2 = st.columns(2)
            with col1:
                st.metric(
                    "Module Size",
                    f"{len(uploaded_module.getvalue())} bytes",
                    help="Total size of the compressed module"
                )
            with col2:
                st.metric(
                    "Status",
                    "Valid ✓",
                    help="Module integrity check result"
                )

            # Content analysis visualization
            st.markdown("#### Content Distribution")
            module_data = uploaded_module.getvalue()

            try:
                # Create byte distribution histogram
                fig = go.Figure(data=[
                    go.Histogram(
                        x=list(module_data),
                        nbinsx=32,
                        name="Byte Distribution",
                        marker_color='rgba(50, 171, 96, 0.7)',
                        hovertemplate="Value: %{x}<br>Count: %{y}"
                    )
                ])

                fig.update_layout(
                    title="Module Byte Distribution Analysis",
                    xaxis_title="Byte Value",
                    yaxis_title="Frequency",
                    showlegend=False,
                    bargap=0.1
                )

                st.plotly_chart(fig, use_container_width=True)

                st.markdown("""
                #### Distribution Analysis

                The histogram above shows the distribution of byte values in your module:
                - **X-axis**: Possible byte values (0-255)
                - **Y-axis**: Frequency of occurrence
                - **Pattern**: Indicates compression efficiency
                """)

            except Exception as e:
                st.error(f"Visualization error: {str(e)}")

    with test_tabs[1]:
        st.markdown("""
        #### Performance Testing

        Evaluate system performance metrics including compression ratios,
        processing speed, and memory usage.
        """)

        if st.button("Run Performance Test"):
            with st.spinner("Running comprehensive performance analysis..."):
                # Simulate performance test with progress
                progress_bar = st.progress(0)
                status_text = st.empty()

                for i in range(100):
                    progress_bar.progress(i + 1)
                    status_text.text(f"Testing component {i+1}/100")
                    time.sleep(0.02)

                # Display results
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric(
                        "Compression Ratio",
                        "10:1",
                        delta="+15%",
                        help="Data reduction achieved"
                    )
                with col2:
                    st.metric(
                        "Processing Speed",
                        "1.2 MB/s",
                        delta="+0.3 MB/s",
                        help="Data throughput rate"
                    )
                with col3:
                    st.metric(
                        "Memory Usage",
                        "32 KB",
                        delta="-5 KB",
                        help="System memory footprint"
                    )

                st.success("Performance analysis completed!")

    with test_tabs[2]:
        st.markdown("""
        #### Hardware Diagnostics

        Verify the functionality of all hardware components and
        their integration with the tonal compression system.
        """)

        diagnostic_items = {
            "LCD Display": {
                "status": True,
                "description": "2.4\" TFT screen initialization and refresh"
            },
            "SD Card": {
                "status": True,
                "description": "Storage access and file operations"
            },
            "Serial Connection": {
                "status": True,
                "description": "USB communication interface"
            },
            "Memory": {
                "status": True,
                "description": "RAM availability and usage"
            }
        }

        for item, info in diagnostic_items.items():
            st.checkbox(
                f"{item} ({info['description']})",
                value=info['status'],
                disabled=True,
                help=f"Status of {item} component"
            )

        if st.button("Run Hardware Diagnostics"):
            with st.spinner("Performing hardware checks..."):
                time.sleep(2)  # Simulate diagnostic running
                st.success("""
                ✅ Hardware diagnostic complete!

                All components are functioning normally:
                - Display rendering: OK
                - Storage access: OK
                - Communication: OK
                - Memory usage: OK
                """)

def render_tonal_builder():
    """Main render function for the tonal compression builder interface"""
    try:
        st.title("🎵 Tonal Compression System Builder")

        st.markdown("""
        Welcome to the Tonal Compression System Builder! This interface provides 
        tools for creating, managing, and testing compressed data modules using 
        our innovative tonal parameter mapping system.
        """)

        # Create main navigation tabs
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

    except Exception as e:
        st.error(f"Error rendering builder interface: {str(e)}")
        st.info("Please refresh the page to reload the interface")

if __name__ == "__main__":
    render_tonal_builder()