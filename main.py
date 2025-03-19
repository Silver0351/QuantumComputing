"""Main application entry point"""
import sys
import streamlit as st

print("Starting Streamlit application...")

# Must be first Streamlit command
st.set_page_config(
    page_title="Quantum Computing Platform",
    page_icon="🌌",
    layout="wide"
)

print("Importing quantum_compression module...")
try:
    from components.quantum_compression import render_compression_demo
    print("Successfully imported quantum_compression module")
except Exception as e:
    print(f"Error importing quantum_compression: {str(e)}")
    sys.exit(1)

def main():
    """Main application entry point"""
    print("Entering main function")
    try:
        print("Attempting to render compression demo...")
        render_compression_demo()
        print("Successfully rendered compression demo")
    except Exception as e:
        print(f"Error in main: {str(e)}")
        st.error(f"An error occurred while rendering the application: {str(e)}")

if __name__ == "__main__":
    print("Starting main execution")
    main()
    print("Main execution completed")