def render_compression_demo():
    """Main rendering function for the compression demonstration"""
    st.title("🌌 Quantum-Neural Compression System")

    # Create tabs for different sections
    tabs = st.tabs([
        "📊 Compression Calculator",
        "🎵 Audio Encoding",
        "🎨 Visual Encoding",
        "🌊 Tonal Method",
        "🔧 Arduino Implementation"
    ])

    # Compression Calculator Tab
    with tabs[0]:
        render_compression_calculator()

    # Audio Encoding Tab
    with tabs[1]:
        render_audio_encoding()

    # Visual Encoding Tab
    with tabs[2]:
        render_visual_encoding()
        
    # Tonal Method Tab
    with tabs[3]:
        render_tonal_method_section()
        
    # Arduino Implementation Tab
    with tabs[4]:
        render_arduino_implementation()

if __name__ == "__main__":
    render_compression_demo()
