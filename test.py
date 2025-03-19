import sys
import logging
import streamlit as st

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Starting test Streamlit application...")

try:
    # Must be first Streamlit command
    st.set_page_config(
        page_title="Test Application",
        page_icon="🔧",
        layout="wide"
    )
    logger.info("Page config set successfully")
except Exception as e:
    logger.error(f"Failed to set page config: {str(e)}")
    sys.exit(1)

logger.info("Setting up main page content...")
try:
    st.title("Test Application")
    st.write("Hello World! If you can see this, Streamlit is working correctly.")
    logger.info("Main page content rendered successfully")
except Exception as e:
    logger.error(f"Error rendering content: {str(e)}")
    sys.exit(1)

logger.info("Test application setup completed")