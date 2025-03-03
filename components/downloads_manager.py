"""Downloads manager component with OPSWAT security scanning"""
import streamlit as st
import time
from typing import Dict, Any, Optional
from .tab_state_manager import tab_state_manager

def render_downloads_section():
    """Render the downloads page with OPSWAT security integration"""
    st.subheader("📥 Available Downloads")
    
    st.markdown("""
    Download secure packages of our quantum computing platform, 
    verified by OPSWAT MetaDefender for maximum security.
    """)
    
    # Initialize session state for scanning
    if 'scanning_in_progress' not in st.session_state:
        st.session_state.scanning_in_progress = False
    if 'scan_results' not in st.session_state:
        st.session_state.scan_results = {}

    # OPSWAT Security Integration
    st.markdown("""
    ### 🛡️ OPSWAT Security Verification
    Advanced malware detection and file security scanning powered by OPSWAT MetaDefender
    """)
    
    if st.button("Run OPSWAT Security Scan", key="opswat_scan_button"):
        st.session_state.scanning_in_progress = True
        st.session_state.scan_results = {}

    # Show scanning status and perform scans
    if st.session_state.scanning_in_progress:
        with st.spinner("Running OPSWAT MetaDefender scan..."):
            from ..main import (
                create_downloadable_package,
                create_bootable_package,
                create_native_executable,
                scan_package_with_opswat
            )
            
            # Create and scan packages
            standard_data = create_downloadable_package()
            bootable_data = create_bootable_package()
            native_data = create_native_executable()

            if standard_data:
                st.session_state.scan_results['standard_package'] = scan_package_with_opswat(
                    standard_data, "standard_package"
                )

            if bootable_data:
                st.session_state.scan_results['bootable_package'] = scan_package_with_opswat(
                    bootable_data, "bootable_package"
                )

            if native_data:
                st.session_state.scan_results['native_package'] = scan_package_with_opswat(
                    native_data, "native_package"
                )

            st.session_state.scanning_in_progress = False
            if standard_data and bootable_data and native_data:
                st.success("✅ OPSWAT security scan completed successfully!")

    # Standard package download section
    st.markdown("""
    #### Standard Installation Package
    Complete quantum simulation environment with web interface.
    Requirements:
    - Python 3.8+
    - 4GB RAM minimum
    """)

    standard_scan = st.session_state.scan_results.get('standard_package', {})
    if not st.session_state.scanning_in_progress:
        if standard_scan.get('clean'):
            st.success(f"✅ OPSWAT security scan passed at {time.ctime(standard_scan['scan_time'])}")

            # Create columns for download options
            col1, col2 = st.columns(2)

            # Python self-extracting package
            with col1:
                st.download_button(
                    "Download Python Package",
                    data=standard_scan['package_data'],
                    file_name="quantum_environment.py",
                    mime="application/x-python",
                    help="Self-extracting Python package. Run with Python to install."
                )

            # Native executable package
            with col2:
                if standard_scan.get('package_data'):
                    st.download_button(
                        "Download Executable",
                        data=standard_scan['package_data'],
                        file_name="quantum_environment.exe",
                        mime="application/x-msdownload",
                        help="Native executable package with setup scripts."
                    )

            st.info("""
            Choose your preferred installation method:
            1. Python Package: Self-extracting, automated setup
            2. Executable: Traditional installation with setup scripts
            """)

        elif 'error' in standard_scan:
            st.error(f"❌ Security scan failed: {standard_scan['error']}")
        elif not standard_scan:
            st.warning("⚠️ Please run security scan before downloading")

    # Bootable package download section
    st.markdown("""
    #### Bootable Environment Package
    Isolated testing environment with benchmarking tools.
    Requirements:
    - 8GB USB minimum
    - x86_64 processor
    """)

    bootable_scan = st.session_state.scan_results.get('bootable_package', {})
    if not st.session_state.scanning_in_progress:
        if bootable_scan.get('clean'):
            st.success(f"✅ Security scan passed at {time.ctime(bootable_scan['scan_time'])}")
            st.download_button(
                "Download Bootable Package",
                data=bootable_scan['package_data'],
                file_name="quantum_environment_bootable.zip",
                mime="application/zip",
                help="Download the bootable environment package"
            )
        elif 'error' in bootable_scan:
            st.error(f"❌ Security scan failed: {bootable_scan['error']}")
        elif not bootable_scan:
            st.warning("⚠️ Please run security scan before downloading")
