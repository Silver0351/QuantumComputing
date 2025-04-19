"""
Theory diagrams for Quantum Logarithmic Harmonic Logging
This module stores the base64-encoded theory diagram images used in the application.
"""

import base64
from io import BytesIO
from PIL import Image
import requests
import streamlit as st

# Base64 encoded theory diagrams to avoid dependency on external files
HARMONIC_GRID_URL = "https://raw.githubusercontent.com/replit/attachments/main/1745099403980_image.png"
TETRAHELIX_URL = "https://raw.githubusercontent.com/replit/attachments/main/1745099413368_image.png"
MUSIC_SYSTEM_URL = "https://raw.githubusercontent.com/replit/attachments/main/1745099421679_image.png"

def get_image_from_url(url):
    """Download an image from a URL and return it as a PIL Image object"""
    response = requests.get(url)
    if response.status_code == 200:
        return Image.open(BytesIO(response.content))
    return None

def image_to_base64(img):
    """Convert a PIL Image to a base64-encoded string"""
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def load_theory_diagrams():
    """Load theory diagrams from URLs and convert to base64 strings"""
    harmonic_grid = get_image_from_url(HARMONIC_GRID_URL)
    tetrahelix = get_image_from_url(TETRAHELIX_URL)
    music_system = get_image_from_url(MUSIC_SYSTEM_URL)
    
    return {
        'harmonic_grid': image_to_base64(harmonic_grid) if harmonic_grid else None,
        'tetrahelix': image_to_base64(tetrahelix) if tetrahelix else None,
        'music_system': image_to_base64(music_system) if music_system else None
    }

@st.cache_data
def get_theory_diagram_descriptions():
    """Get descriptions for theory diagrams"""
    return {
        'harmonic_grid': """
        **Harmonic Grid Analysis**
        
        The harmonic grid represents a multidimensional analysis of information flow through interconnected nodes. 
        The left diagram shows a star-like structure where key tonal centers (labeled A-G#) form pathways for information 
        to traverse with minimal resistance. The right diagram reveals the three-dimensional nature of these relationships, 
        with Tesla nodes (3-6-9) positioned at critical junctions.
        
        This grid serves as the foundation for our system's ability to:
        1. Map binary information to spatial coordinates
        2. Identify optimal Tesla pathways for information flow
        3. Calculate gravitational gradients between information domains
        4. Establish coherent harmonic relationships between data states
        
        In the Quantum Logarithmic Harmonic Logging system, this grid structure enables us to efficiently 
        compress and transmit complex information through naturally occurring mathematical harmonics.
        """,
        
        'tetrahelix': """
        **Tetrahelix Recursive Fractal Structure**
        
        The tetrahelix represents a recursive fractal structure that allows our system to map information across 
        multiple dimensions. Key properties include:
        
        1. **Recursive Coiling**: The helix structure enables information to "fold" into higher dimensions through 
           logarithmic spiraling based on the 3-6-9 Tesla sequence.
        
        2. **Tetrahedral Nodes**: Each triangular face represents a potential state in our information space, with 
           the 60 total faces (30 turns of ribbon) corresponding to key musical intervals.
        
        3. **Proportional Scaling**: The tetrahedral column maintains consistent mathematical proportions (3:2:1) that 
           align with the golden ratio and musical harmonic intervals.
        
        4. **10-Fold Torus Knot**: The circular representation shows how the system forms closed loops of perfectly 
           balanced information flow.
        
        This structure enables our system to establish a direct mathematical relationship between physical measurements, 
        musical harmonics, and quantum information states.
        """,
        
        'music_system': """
        **12-Tone Harmonic System Integration**
        
        The 12-tone music system reveals the tritone duality that forms the foundation of our harmonic logging approach:
        
        1. **Tonal Symmetry**: The 12 chromatic tones are arranged in a perfectly symmetrical pattern where opposing 
           keys intersect through shared tritone relationships.
        
        2. **Color-Coded Harmonics**: The spectrum representation maps frequency relationships to a visual color gradient, 
           enabling direct visualization of consonance and dissonance.
        
        3. **Geometric Encoding**: The geometric patterns formed by these relationships create a mathematical basis for 
           encoding information in wave functions.
        
        4. **Tritone Intersections**: These points of intersection (augmented 4th/diminished 5th intervals) create 
           natural "portals" between information domains.
        
        Our system leverages these musical relationships to establish a mathematical framework for efficient 
        information encoding, where consonant relationships (simple frequency ratios) enable more coherent state 
        transitions and information flow.
        """
    }

def get_theory_diagram_integration_description():
    """Get description of how the theory diagrams integrate with the logging system"""
    return """
    ## Integrated Theoretical Framework
    
    These three diagrams represent the core mathematical principles underlying our Quantum Logarithmic Harmonic Logging system:
    
    1. The **Harmonic Grid** enables spatial mapping of binary information and identification of Tesla pathways.
    
    2. The **Tetrahelix Structure** provides the recursive fractal framework for multidimensional information mapping.
    
    3. The **12-Tone Harmonic System** establishes the mathematical basis for translating between binary codes and harmonic states.
    
    Together, these frameworks create a cohesive system where information flows through naturally occurring mathematical 
    pathways, guided by Tesla sequences (3-6-9), compressed through fractal mapping, and translated via harmonic relationships.
    
    When a log entry is processed, it traverses this entire theoretical framework:
    
    1. Text → Morse → Binary (basic encoding)
    2. Binary → Vortex Pattern → Tesla Pathways (harmonic grid analysis)
    3. Pattern → Fractal Mapping → Dimensional Folding (tetrahelix recursion)
    4. Binary → Musical Notes → Harmonic Relationships (12-tone system integration)
    5. Combined → Gravitational Gradients → Cymatic Structures (volumetric visualization)
    
    The result is a system that achieves remarkable information density while maintaining retrieval efficiency 
    through natural mathematical harmonics.
    """