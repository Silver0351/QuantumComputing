"""Main application entry point"""
import sys
import logging
import streamlit as st

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Starting Streamlit application...")

try:
    # Must be first Streamlit command
    st.set_page_config(
        page_title="Quantum Computing Platform",
        page_icon="🌌",
        layout="wide"
    )
    logger.info("Page config set successfully")
except Exception as e:
    logger.error(f"Failed to set page config: {str(e)}")
    sys.exit(1)

logger.info("Importing quantum_compression module...")
try:
    from components.quantum_compression import render_compression_demo
    logger.info("Successfully imported quantum_compression module")
except Exception as e:
    logger.error(f"Error importing quantum_compression: {str(e)}")
    sys.exit(1)

def main():
    """Main application entry point"""
    logger.info("Entering main function")
    try:
        logger.info("Attempting to render compression demo...")
        render_compression_demo()
        logger.info("Successfully rendered compression demo")
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        st.error(f"An error occurred while rendering the application: {str(e)}")

if __name__ == "__main__":
    logger.info("Starting main execution")
    main()
    logger.info("Main execution completed")