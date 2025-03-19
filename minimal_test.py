import sys
print("Python version:", sys.version)
print("Starting minimal test...")

try:
    import streamlit as st
    print("Successfully imported streamlit")
    st.write("Hello World!")
    print("Wrote hello world message")
except Exception as e:
    print(f"Error occurred: {str(e)}")
    sys.exit(1)