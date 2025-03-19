"""
Tonal Compression System Builder Interface
Provides UI for building and testing the ESP32 tonal compression system
"""
import streamlit as st
import os
from typing import Dict, Any

def render_system_info():
    """Display system information and current configuration"""
    st.markdown("""
    ### 🎵 Tonal Compression System
    
    Current system configuration:
    
    #### Phase Values
    - 0° (0)
    - 85° (85)
    - 170° (170)
    - 255° (255)
    
    #### Amplitude Values
    - Low: 128
    - Medium: 192
    - High: 255
    
    #### Frequency Range
    - Minimum: 100 Hz
    - Maximum: 1000 Hz
    - Step: 100 Hz
    """)

def render_build_section():
    """Render the build and deployment section"""
    st.markdown("### 🛠️ Build & Deploy")
    
    with st.expander("📱 LilyGo ESP32 S3 Setup", expanded=True):
        st.markdown("""
        1. **Hardware Requirements**
           - LilyGo ESP32 S3 board
           - SD Card (Class 10 recommended)
           - USB-C cable for programming
        
        2. **Software Setup**
           - Arduino IDE 2.0+
           - ESP32 board support
           - Required libraries installed
        """)
        
        # Download buttons for required files
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.download_button(
                "📥 Download Arduino Code",
                data=open("TonalCompression.ino").read(),
                file_name="TonalCompression.ino",
                mime="text/plain"
            ):
                st.success("Arduino code downloaded!")
                
        with col2:
            if st.download_button(
                "🔑 Download Key File",
                data=open("tonal_key.h").read(),
                file_name="tonal_key.h",
                mime="text/plain"
            ):
                st.success("Key file downloaded!")
                
        with col3:
            if st.download_button(
                "📖 Download Setup Guide",
                data=open("ARDUINO_INSTALL.md").read(),
                file_name="ARDUINO_INSTALL.md",
                mime="text/plain"
            ):
                st.success("Setup guide downloaded!")

def render_module_creator():
    """Render the module creation interface"""
    st.markdown("### 📦 Module Creator")
    
    # Module creation form
    with st.form("module_creator"):
        module_name = st.text_input("Module Name")
        module_data = st.text_area("Module Data (ASCII text)")
        output_dir = st.text_input("Output Directory", value="modules")
        
        if st.form_submit_button("Create Module"):
            if module_name and module_data:
                try:
                    # Ensure output directory exists
                    os.makedirs(output_dir, exist_ok=True)
                    
                    # Save module data
                    module_path = os.path.join(output_dir, f"{module_name}.tmod")
                    with open(module_path, "wb") as f:
                        f.write(module_data.encode())
                    
                    st.success(f"Module created successfully: {module_path}")
                except Exception as e:
                    st.error(f"Error creating module: {str(e)}")
            else:
                st.warning("Please provide both module name and data")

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
        st.markdown("### 🧪 System Testing")
        st.info("Testing interface coming soon...")

if __name__ == "__main__":
    render_tonal_builder()
