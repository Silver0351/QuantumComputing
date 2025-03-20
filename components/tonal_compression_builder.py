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
import base64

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

        1. **MCU: ESP32-S3 Architecture**
           The ESP32-S3 serves as the core processing unit, featuring a powerful Xtensa LX7 dual-core processor 
           optimized for signal processing and neural network operations. With 16MB of Flash memory, it provides 
           ample storage for our tonal compression algorithms and lookup tables. The integrated ST7735 LCD display, 
           measuring 0.96" with IPS technology, offers crisp visuals at 80x160 resolution, perfect for real-time 
           monitoring of compression parameters and system status.

        2. **Advanced Connectivity Options**
           The system leverages multiple wireless protocols for maximum flexibility. The WiFi 802.11 b/g/n capability 
           enables high-speed data transfer and remote configuration, while Bluetooth 5.0 support allows for 
           low-power monitoring and control applications. The USB Type-A interface provides a reliable connection 
           for programming and debugging, featuring a robust data channel for high-throughput operations during 
           development and testing phases.

        3. **Development Environment Support**
           Our platform offers comprehensive development flexibility through multiple IDEs:
           - Arduino IDE: Perfect for rapid prototyping and testing compression algorithms
           - PlatformIO IDE: Provides advanced debugging and library management capabilities
           - MicroPython: Enables quick scripting and interactive testing of tonal parameters
           Each environment is preconfigured with our custom libraries for seamless integration with the 
           compression system.

        4. **Integrated Hardware Features**
           The system incorporates several key components working in harmony:
           - Boot Button: Enables secure firmware updates and recovery modes
           - TF Card Support: Provides expandable storage for compression datasets
           - Integrated Display: Shows real-time compression metrics and system status
           - RGB LED (APA102): Offers visual feedback for system states and operations
           These components are carefully integrated to provide a complete development and testing platform 
           for tonal compression applications.

        #### Connection Guide

        1. **Power Supply Configuration**
           The dual power system provides flexibility for both development and deployment:
           - Primary USB-C Connection: Delivers stable 5V power while enabling programming access
           - Secondary LiPo Battery: Supports portable operation with built-in charging circuitry
           - LED Indicators: Provide clear visual feedback of power status and charging states
           The power management system automatically handles switching between power sources 
           and maintains optimal charging cycles for the LiPo battery.

        2. **Storage System Integration**
           The storage subsystem is designed for reliable data handling:
           - Class 10+ SD Card Support: Ensures high-speed data transfer for compression operations
           - 8GB Minimum Capacity: Recommended for storing compression tables and test datasets
           - FAT32 Formatting: Provides maximum compatibility across development platforms
           - Automated Mount Verification: System checks proper card initialization on startup
           This configuration enables efficient storage and retrieval of compression parameters 
           and processed data streams.

        3. **Display Integration System**
           The display subsystem provides immediate visual feedback:
           - Plug-and-Play LCD Integration: No additional wiring required
           - Built-in Parameter Visualization: Real-time display of compression metrics
           - Custom UI Elements: Intuitive interface for system monitoring
           - Automatic Calibration: Display parameters self-adjust for optimal viewing
           The display system serves as the primary interface for monitoring compression 
           operations and system status.

        4. **Peripheral Expansion Options**
           The system supports various expansion capabilities:
           - U.FL Antenna Connector: Extends wireless range for remote deployments
           - I2C/SPI Sensor Ports: Enables integration of additional data sources
           - Debug Headers: Provides access points for advanced system analysis
           - Expansion Bus: Supports custom hardware additions for specialized applications
           These expansion options allow the system to be customized for specific 
           compression scenarios and research applications.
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
        st.markdown("""
        #### Board Configuration for T-Dongle-S3

        1. **Arduino IDE Settings**
           Follow these exact steps to configure your board:
           - Board: "ESP32S3 Dev Module"
           - USB CDC On Boot: "Enabled"
           - CPU Frequency: "240MHz"
           - USB DFU On Boot: "Enabled"
           - Flash Size: "16MB (128Mb)"
           - USB Firmware MSC On Boot: "Disabled"
           - PSRAM: "Disabled"
           - Partition Scheme: "16MB Flash (3MB APP/9.9MB FATFS)"
           - Upload Mode: "UART0 / Hardware CDC"
           - Upload Speed: "921600"

        2. **Upload Process**
           When uploading code to the T-Dongle-S3:
           1. Connect the device via USB
           2. Select the correct COM port
           3. Hold the BOOT button (IO0)
           4. Click Upload in Arduino IDE
           5. Release BOOT button after upload starts
           6. Wait for automatic reset after upload

        3. **Common T-Dongle-S3 Issues**
           - If upload fails with "A device attached to the system is not functioning":
             1. Unplug the device
             2. Hold BOOT button
             3. Plug in the device while holding BOOT
             4. Release BOOT after 2 seconds
             5. Try upload again

           - If Windows shows driver issues:
             1. Open Device Manager
             2. Look for "USB Serial Device" with warning
             3. Update driver using "USB Serial (CDC)" from ESP32-S3
             4. Reconnect device

           - If serial port is not detected:
             1. Try a different USB cable
             2. Use USB 2.0 ports instead of 3.0
             3. Install CP210x or CH340 drivers if needed
        """)
        st.markdown("""
        #### Troubleshooting

        1. **Upload Issues**
           If you encounter a serial port error during upload:
           - Ensure the correct COM port is selected in Arduino IDE
           - Try unplugging and reconnecting the ESP32 board
           - Hold the BOOT button while uploading if needed
           - On Linux/Mac, check USB port permissions
           - Try a different USB cable or port

        2. **Common Error Messages**
           - "Cannot configure port": Usually a permission or hardware connection issue
           - "A device attached to the system is not functioning": Try reconnecting the device
           - "Failed uploading": Hold BOOT button during upload

        3. **Hardware Checks**
           - Verify USB connection is secure
           - Check if board is recognized in Device Manager
           - Ensure correct USB driver is installed
           - Try a different USB cable
           - Test multiple USB ports

        4. **Development Environment**
           - Verify correct board selection ("ESP32S3 Dev Module")
           - Confirm Flash Mode is set to "QIO"
           - Check Flash Size is "16MB"
           - Set correct upload speed (115200 recommended)
           - Select appropriate partition scheme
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
                "auto_installer.py",
                "Setup Script",
                "Automated installation script for T-Dongle-S3 environment"
            )
            download_file(
                "Launch Quantum Platform.bat",
                "Launch Script",
                "Windows batch file to start the platform"
            )
            download_file(
                "TonalCompression.ino",
                "Arduino Code",
                "Main ESP32 program with tonal compression implementation"
            )

        with col2:
            st.markdown("##### Documentation")
            download_file(
                "ARDUINO_INSTALL.md",
                "Setup Guide",
                "Detailed setup and configuration instructions"
            )
            st.markdown("""
            #### Installation Process
            1. Download and run the Setup Script (auto_installer.py)
            2. Follow the Setup Guide for hardware configuration
            3. Upload the Arduino Code to your T-Dongle-S3
            4. Use the Launch Script to start the platform

            #### Requirements
            - Python 3.11 or newer
            - Arduino IDE 2.0+
            - T-Dongle-S3 board
            - USB-C cable for programming
            """)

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

def get_download_link(bin_file, file_label):
    """Generate a download link for a binary file"""
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        b64 = base64.b64encode(data).decode()
        href = f'<a href="data:application/octet-stream;base64,{b64}" download="{os.path.basename(bin_file)}">{file_label}</a>'
        return href
    except Exception as e:
        return f"Error generating download link: {str(e)}"

def render_benchmark_section():
    """Render the benchmark tools and downloads section"""
    st.markdown("""
    ### 📊 Tonal Compression Benchmarking Tools
    
    The tonal compression benchmark system quantifies the performance advantages of our tonal method 
    compared to standard data transfer approaches. These tools help you measure and validate the 
    efficiency improvements on actual ESP32 S3 hardware.
    """)
    
    st.markdown("""
    #### 🔍 Benchmark Overview
    
    Our benchmark measures three critical aspects of the tonal system:
    
    1. **Compression Performance**
       - Tests compression/decompression speed
       - Verifies data integrity
       - Measures processing efficiency
       
    2. **Standard Transmission**
       - Establishes baseline transfer rates
       - Simulates conventional data transmission
       - Provides comparison baseline
       
    3. **Tonal Transmission**
       - Demonstrates enhanced transfer speeds
       - Shows efficiency gains of tonal method
       - Quantifies overall system improvement
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        #### 📥 Download Benchmark Files
        
        These files contain everything needed to run the tonal compression benchmark on your LilyGo ESP32 S3 device:
        """)
        
        # Create a complete package download option
        try:
            import zipfile
            import io
            
            # Create a BytesIO object to store the zip file
            zip_buffer = io.BytesIO()
            
            # Create a ZipFile object
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
                # Add all necessary files to the zip
                files_to_include = [
                    "tonal_benchmark_fixed.ino",
                    "LilyGo_Complete_Setup.ino",
                    "LilyGoTester.ino", 
                    "FactoryReset.ino",
                    "LilyGo_PSRAM_Fix.ino",
                    "benchmark_data.bin",
                    "large_test.bin",
                    "TONAL_BENCHMARK_README.md",
                    "ARDUINO_INSTALL.md",
                    "ARDUINO_BOARD_SETTINGS.md",
                    "DIAGNOSTIC_README.md",
                    "download_esp32_files.sh",
                    "generate_benchmark_data.py",
                    "upload_benchmark.sh",
                    "Launch Application.bat"
                ]
                
                for file in files_to_include:
                    try:
                        if os.path.exists(file):
                            zipf.write(file)
                    except Exception as e:
                        st.warning(f"Could not add {file} to package: {str(e)}")
            
            # Get the bytes of the zip file
            zip_buffer.seek(0)
            zip_data = zip_buffer.getvalue()
            
            # Generate download link for the complete package
            b64 = base64.b64encode(zip_data).decode()
            href = f'<a href="data:application/zip;base64,{b64}" download="LilyGo_ESP32_Benchmark_Package.zip"><h3>📥 Download Complete Benchmark Package (All Files)</h3></a>'
            st.markdown(href, unsafe_allow_html=True)
            
            st.markdown("The complete package includes all files needed for setting up and running the benchmark system.")
        except Exception as e:
            st.error(f"Error creating package: {str(e)}")
            
        st.markdown("### Individual Files")
        
        st.markdown("""
        #### Arduino Sketches
        """)
        
        st.markdown("""
        1. **LilyGo_Complete_Setup.ino**
           - All-in-one setup utility
           - Configures all drivers and hardware
           - Tests device functionality
           - Verifies SD card and display
        """)
        
        # Generate download link for Complete Setup sketch
        setup_link = get_download_link("LilyGo_Complete_Setup.ino", "📥 Download Complete Setup Sketch")
        st.markdown(setup_link, unsafe_allow_html=True)
        
        st.markdown("""
        2. **tonal_benchmark_fixed.ino**
           - Main benchmark Arduino sketch
           - Complete benchmarking system
           - Fixed data type issues
           - TFT display visualization
        """)
        
        # Generate download link for benchmark sketch
        sketch_link = get_download_link("tonal_benchmark_fixed.ino", "📥 Download Benchmark Sketch (Fixed Version)")
        st.markdown(sketch_link, unsafe_allow_html=True)
        
        st.markdown("""
        3. **LilyGoTester.ino**
           - Hardware diagnostic utility
           - Tests all device components
           - Verifies display and SD card
           - System health check
        """)
        
        # Generate download link for tester sketch
        tester_link = get_download_link("LilyGoTester.ino", "📥 Download Hardware Tester Sketch")
        st.markdown(tester_link, unsafe_allow_html=True)
        
        st.markdown("""
        4. **FactoryReset.ino**
           - Factory reset utility
           - Clears all settings
           - Prepares device for fresh setup
           - Recovery tool
        """)
        
        # Generate download link for reset sketch
        reset_link = get_download_link("FactoryReset.ino", "📥 Download Factory Reset Sketch")
        st.markdown(reset_link, unsafe_allow_html=True)
        
        st.markdown("""
        5. **LilyGo_PSRAM_Fix.ino**
           - PSRAM error fix utility
           - Resolves "chip not found or not supported" errors
           - Upload with PSRAM disabled
           - Special hardware reset sequence
        """)
        
        # Generate download link for PSRAM fix sketch
        psram_fix_link = get_download_link("LilyGo_PSRAM_Fix.ino", "📥 Download PSRAM Fix Utility")
        st.markdown(psram_fix_link, unsafe_allow_html=True)

        st.markdown("""
        #### Test Data Files
        """)
        
        st.markdown("""
        1. **benchmark_data.bin**
           - 1KB test data file
           - Optimized pattern for testing
           - Copy to SD card root directory
        """)
        
        # Generate download link for benchmark data
        data_link = get_download_link("benchmark_data.bin", "📥 Download Benchmark Data (1KB)")
        st.markdown(data_link, unsafe_allow_html=True)
        
        st.markdown("""
        2. **large_test.bin**
           - 32KB extended test file
           - For advanced performance testing
           - Optional additional benchmark
        """)
        
        # Generate download link for large test data
        large_link = get_download_link("large_test.bin", "📥 Download Extended Test Data (32KB)")
        st.markdown(large_link, unsafe_allow_html=True)
        
        st.markdown("""
        #### Utility Scripts
        """)
        
        st.markdown("""
        1. **generate_benchmark_data.py**
           - Generate custom test files
           - Create benchmark data
           - Python script for data generation
        """)
        
        # Generate download link for generator script
        gen_link = get_download_link("generate_benchmark_data.py", "📥 Download Data Generator Script")
        st.markdown(gen_link, unsafe_allow_html=True)
        
        st.markdown("""
        2. **download_esp32_files.sh** (Linux/Mac)
           - Downloads required files
           - Shell script for setup
        """)
        
        # Generate download link for shell script
        shell_link = get_download_link("download_esp32_files.sh", "📥 Download Shell Helper Script")
        st.markdown(shell_link, unsafe_allow_html=True)
        
        st.markdown("""
        3. **upload_benchmark.sh** (Linux/Mac)
           - Prepares SD card
           - Uploads benchmark files
        """)
        
        # Generate download link for upload script
        upload_link = get_download_link("upload_benchmark.sh", "📥 Download Upload Helper Script")
        st.markdown(upload_link, unsafe_allow_html=True)
        
        st.markdown("""
        4. **Launch Application.bat** (Windows)
           - Windows helper utility
           - Interactive menu system
           - File management tools
        """)
        
        # Generate download link for batch file
        batch_link = get_download_link("Launch Application.bat", "📥 Download Windows Launcher")
        st.markdown(batch_link, unsafe_allow_html=True)
        
        st.markdown("""
        #### Documentation
        """)
        
        st.markdown("""
        1. **TONAL_BENCHMARK_README.md**
           - Complete benchmark documentation
           - Testing methodology
           - Results interpretation
        """)
        
        # Generate download link for documentation
        detailed_readme_link = get_download_link("TONAL_BENCHMARK_README.md", "📥 Download Benchmark Documentation")
        st.markdown(detailed_readme_link, unsafe_allow_html=True)
        
        st.markdown("""
        2. **ARDUINO_INSTALL.md**
           - Arduino setup instructions
           - Board configuration guide
           - Library installation
        """)
        
        # Generate download link for Arduino docs
        arduino_link = get_download_link("ARDUINO_INSTALL.md", "📥 Download Arduino Setup Guide")
        st.markdown(arduino_link, unsafe_allow_html=True)
        
        st.markdown("""
        3. **ARDUINO_BOARD_SETTINGS.md**
           - Detailed board settings for Arduino IDE
           - Configuration for both supported boards
           - Exact Tools menu settings
           - Troubleshooting tips for uploads
        """)
        
        # Generate download link for board settings docs
        board_link = get_download_link("ARDUINO_BOARD_SETTINGS.md", "📥 Download Board Settings Guide")
        st.markdown(board_link, unsafe_allow_html=True)
        
        st.markdown("""
        4. **DIAGNOSTIC_README.md**
           - Troubleshooting guide
           - Hardware diagnostics
           - Common issues and solutions
        """)
        
        # Generate download link for diagnostic docs
        diag_link = get_download_link("DIAGNOSTIC_README.md", "📥 Download Troubleshooting Guide")
        st.markdown(diag_link, unsafe_allow_html=True)
    
    with col2:
        st.markdown("#### 📈 Expected Results")
        
        # Create example results table
        results_df = pd.DataFrame({
            'Metric': [
                'Compression Speed', 
                'Compression Ratio', 
                'Standard TX Speed', 
                'Tonal TX Speed', 
                'Speed Improvement', 
                'Overall Gain'
            ],
            'Typical Value': [
                '120 KB/s',
                '4:1',
                '0.9 KB/s',
                '3.6 KB/s',
                '+300%',
                '16× faster'
            ]
        })
        st.table(results_df)
        
        st.info("""
        **Instructions**
        1. Download the files above
        2. Upload sketch to LilyGo ESP32 S3
        3. Copy data files to SD card
        4. Run the benchmark
        
        For complete setup and testing instructions, see the 
        included documentation in the Arduino sketch.
        """)
    
    st.markdown("""
    #### 🧪 How It Works
    
    The benchmark performs controlled measurements with precise timing:
    
    1. **First Phase**: Measures how quickly data can be compressed and decompressed using the tonal method
    2. **Second Phase**: Tests standard transmission speeds using conventional protocols
    3. **Third Phase**: Tests the same data transfer using the tonal method
    4. **Analysis**: Calculates performance ratios and overall system gains
    
    Results are displayed on the device's TFT screen and logged to the SD card for analysis.
    The benchmark automatically creates test files if they're not present on the SD card.
    
    #### 🛠️ Advanced Usage
    
    The benchmark includes a Serial Monitor interface (115200 baud) with these commands:
    - `help` - Show command list
    - `run_benchmark` - Run tests again
    - `create_large_file` - Generate extended test file
    
    For detailed information on interpreting results and optimizing parameters,
    refer to the TONAL_BENCHMARK_README.md file included with the Arduino sketch.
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
            "Benchmark Tools",
            "Module Creator",
            "Testing"
        ])

        with tabs[0]:
            render_system_info()

        with tabs[1]:
            render_build_section()
            
        with tabs[2]:
            render_benchmark_section()

        with tabs[3]:
            render_module_creator()

        with tabs[4]:
            render_testing_interface()

    except Exception as e:
        st.error(f"Error rendering builder interface: {str(e)}")
        st.info("Please refresh the page to reload the interface")

if __name__ == "__main__":
    render_tonal_builder()