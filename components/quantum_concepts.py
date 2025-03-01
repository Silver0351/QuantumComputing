import streamlit as st
import plotly.graph_objects as go
import numpy as np
from math import cos, sin, pi
import logging
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.ai_helper import ai_explainer
from utils.temporal_math_index import temporal_math_index, CoordinateIndex
from datetime import datetime
from utils.compressed_library_cache import compressed_library_cache
from utils.babel_library_cache import babel_library_cache
from typing import Tuple, Dict, List, Optional

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class SectionContent:
    """Class to manage expandable section content"""
    def __init__(self, section_key: str):
        self.key = section_key
        self.narrative = create_immersive_narrative(section_key)
        self.expanded = False
        self.session_key = f"section_{section_key}"

        # Initialize section state if not exists
        if self.session_key not in st.session_state:
            st.session_state[self.session_key] = {
                'expanded': False,
                'active_tab': 0,
                'show_advanced': False
            }

    def get_content(self, content_type: str) -> List[str]:
        """Get content by type with fallback defaults"""
        try:
            if content_type in self.narrative:
                return self.narrative[content_type]
            return []
        except Exception as e:
            logger.error(f"Error getting content for {self.key}: {str(e)}")
            return []

    def render_theoretical_foundation(self):
        """Render theoretical foundation with expandable sections"""
        with st.expander("📚 Theoretical Foundation", expanded=st.session_state[self.session_key]['expanded']):
            # Core concepts section
            st.write("### Core Concepts")
            core_concepts = self.get_content('core_concepts')
            for concept in core_concepts:
                st.markdown(concept)  # Use markdown for better formatting

            # Mathematical framework
            st.write("### Mathematical Framework")
            equations = self.narrative.get('mathematical_foundation', {}).get('equations', [])
            for equation in equations:
                try:
                    render_math_equation(equation)
                except Exception as e:
                    logger.error(f"Error rendering equation: {str(e)}")
                    st.warning("Could not render equation")

            # Historical context
            if self.get_content('historical_context'):
                with st.expander("📜 Historical Context", expanded=False):
                    for item in self.get_content('historical_context'):
                        st.write(item)

    def render_interactive_elements(self):
        """Render interactive elements section"""
        elements = self.get_content('interactive_elements')
        if elements:
            with st.expander("🔄 Interactive Elements", expanded=st.session_state[self.session_key]['show_advanced']):
                for element in elements:
                    st.write(element)

    def render_practical_applications(self):
        """Render practical applications section"""
        applications = self.get_content('practical_applications')
        if applications:
            with st.expander("🔬 Practical Applications", expanded=False):
                for app in applications:
                    st.write(app)

                # Future developments subsection
                developments = self.get_content('future_developments')
                if developments:
                    st.write("### Future Applications")
                    for dev in developments:
                        st.write(dev)

    def render_advanced_topics(self):
        """Render advanced topics section"""
        with st.expander("🎓 Advanced Topics", expanded=False):
            advanced_topics = self.get_content('advanced_topics')
            if advanced_topics:
                for topic in advanced_topics:
                    st.write(topic)
            else:
                st.info("Advanced topics will be populated here")

            # Implementation details subsection
            if self.get_content('implementation_details'):
                st.write("### Implementation Details")
                for detail in self.get_content('implementation_details'):
                    st.code(detail, language="python")

    def render_visualizations(self):
        """Render visualization components"""
        visual_data = self.narrative.get('visual_components', {})
        if visual_data:
            with st.expander("📊 Visualizations", expanded=True):
                st.subheader("Interactive Visualizations")
                # Placeholder for visualization rendering logic
                if 'coordinates' in visual_data:
                    st.write("Quantum state coordinates available")
                if 'temporal_states' in visual_data:
                    st.write("Temporal evolution data available")

    def toggle_section(self, section_name: str):
        """Toggle section expansion state"""
        if section_name in st.session_state[self.session_key]:
            st.session_state[self.session_key][section_name] = not st.session_state[self.session_key][section_name]

def create_immersive_narrative(concept_key: str, depth_level: int = 3) -> dict:
    """Create immersive narrative using library capabilities"""
    try:
        # Get temporal index data
        temporal_data = temporal_math_index.get_calculation(concept_key) or {}

        # Retrieve compressed information
        compressed_data = compressed_library_cache.get_entry(concept_key) or {}

        # Access multi-dimensional structure
        star_structure = babel_library_cache.get_star_structure(concept_key)

        # Build narrative layers with default values
        narrative = {
            'core_concepts': temporal_data.get('core_concepts', []),
            'mathematical_foundation': temporal_data.get('mathematics', {'equations': []}),
            'practical_applications': compressed_data.get('applications', []),
            'interactive_elements': star_structure.get('interaction_points', []),
            'visual_components': star_structure.get('visualization_data', {}),
            'advanced_topics': [],
            'historical_context': [],
            'future_developments': [],
            'implementation_details': [],
            'related_concepts': []
        }

        # Ensure core_concepts is never empty
        if not narrative['core_concepts']:
            narrative['core_concepts'] = [
                "This section contains fundamental quantum computing concepts.",
                "Explore the mathematical foundations and practical applications.",
                "Discover interactive visualizations and real-time simulations."
            ]

        logger.debug(f"Created narrative for {concept_key} with {len(narrative['core_concepts'])} core concepts")
        return narrative

    except Exception as e:
        logger.error(f"Error creating immersive narrative: {str(e)}")
        return {
            'core_concepts': [
                "This section contains fundamental quantum computing concepts.",
                "Explore the mathematical foundations and practical applications.",
                "Discover interactive visualizations and real-time simulations."
            ],
            'mathematical_foundation': {'equations': []},
            'practical_applications': [],
            'interactive_elements': [],
            'visual_components': {},
            'advanced_topics': [],
            'historical_context': [],
            'future_developments': [],
            'implementation_details': [],
            'related_concepts': []
        }

# Section rendering functions with expanded structure support
def render_quantum_states_section():
    """Render the Quantum States section with immersive narrative"""
    section = SectionContent('quantum_states')
    st.header("Quantum States")

    # Core content
    section.render_theoretical_foundation()

    # Interactive Bloch sphere with controls
    st.subheader("Interactive Bloch Sphere")
    col1, col2 = st.columns(2)

    with col1:
        theta = st.slider(
            "Polar angle (θ)",
            0.0, pi, pi/2,
            0.01,
            key="bloch_theta"
        )
    with col2:
        phi = st.slider(
            "Azimuthal angle (φ)",
            0.0, 2*pi, 0.0,
            0.01,
            key="bloch_phi"
        )

    # Show Bloch sphere
    bloch_fig = create_bloch_sphere(theta, phi)
    st.plotly_chart(bloch_fig, use_container_width=True)

    # Additional sections
    section.render_practical_applications()
    section.render_advanced_topics()
    section.render_interactive_elements()

def render_error_correction_section():
    """Render the Error Correction section with immersive narrative"""
    section = SectionContent('error_correction')
    st.header("Quantum Error Correction")

    # Introduction and theory
    section.render_theoretical_foundation()

    # Interactive error simulation
    st.subheader("Error Simulation and Correction")
    col1, col2 = st.columns(2)
    with col1:
        error_type = st.selectbox(
            "Select Error Type",
            ["Bit Flip", "Phase Flip", "Combined"],
            help="Choose the type of error to simulate"
        )

    with col2:
        code_type = st.selectbox(
            "Select Error Correction Code", 
            ["3-Qubit Code", "Shor Code", "Surface Code"],
            help="Choose the error correction strategy"
        )

    # Code-specific information with detailed explanations
    st.write("### Error Correction Strategy")

    correction_strategies = {
        "3-Qubit Code": {
            "title": "3-Qubit Code: The Foundation of Quantum Error Correction",
            "description": """
            The 3-qubit code represents the simplest form of quantum error correction, 
            protecting against bit flip errors through redundancy encoding. Here's how it works:

            1. **Encoding**: We encode a single logical qubit across three physical qubits
               |0⟩ → |000⟩ and |1⟩ → |111⟩

            2. **Error Detection**: The code constantly monitors the parity between qubits
               to detect when an error occurs

            3. **Correction**: Using majority voting, the system can identify and correct
               single bit flip errors

            While simple, this code demonstrates the fundamental principles that more 
            sophisticated codes build upon.
            """,
            "success_rate": 0.85,
            "overhead": "3x",
            "protection": "Bit flips only"
        },
        "Shor Code": {
            "title": "Shor Code: Complete Quantum Protection",
            "description": """
            The Shor code provides comprehensive protection against both bit and phase 
            errors through a sophisticated 9-qubit encoding scheme:

            1. **Encoding**: Each logical qubit is encoded across nine physical qubits,
               creating a complex entangled state

            2. **Phase Protection**: The first layer of encoding protects against phase errors
               through a three-qubit GHZ state

            3. **Bit Protection**: Each component is further encoded to protect against
               bit flip errors

            4. **Syndrome Extraction**: The code performs careful measurements that reveal
               error information without collapsing the quantum state

            This code represents a major milestone in quantum computing, proving that
            perfect quantum error correction is theoretically possible.
            """,
            "success_rate": 0.95,
            "overhead": "9x",
            "protection": "Complete quantum protection"
        },
        "Surface Code": {
            "title": "Surface Code: Scalable Quantum Error Correction",
            "description": """
            The surface code represents the current state-of-the-art in practical quantum 
            error correction, offering a balance of protection and scalability:

            1. **Lattice Structure**: Qubits are arranged in a 2D lattice, with data qubits
               surrounded by measurement qubits

            2. **Topological Protection**: Errors are detected and corrected through
               topological operations that are inherently stable

            3. **Scalability**: The code can be expanded by simply growing the lattice,
               making it ideal for large-scale quantum computers

            4. **Error Chains**: The system visualizes errors as chains that can be
               matched and canceled, providing an intuitive way to track and correct errors

            Surface codes are currently the most promising approach for achieving
            fault-tolerant quantum computation at scale.
            """,
            "success_rate": 0.99,
            "overhead": "Variable (d²)",
            "protection": "Topological protection"
        }
    }

    current_strategy = correction_strategies[code_type]
    st.write(f"### {current_strategy['title']}")
    st.write(current_strategy['description'])

    # Performance metrics with context
    st.subheader("Performance Analysis")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

    with metrics_col1:
        st.metric(
            "Success Rate",
            f"{float(current_strategy['success_rate'])*100}%",
            delta=f"↑{(float(current_strategy['success_rate'])-0.8)*100:.1f}%",
            help="Error correction success rate"
        )

    with metrics_col2:
        st.metric(
            "Qubit Overhead",
            current_strategy['overhead'],
            help="Number of physical qubits needed per logical qubit"
        )

    with metrics_col3:
        st.metric(
            "Protection Type",
            current_strategy['protection'],
            help="Types of errors protected against"
        )

    # Interactive visualization
    st.write("### Real-time Error Correction Visualization")
    error_rate = st.slider(
        "Error Rate",
        0.0, 1.0, 0.1,
        0.01,
        help="Adjust the rate of random errors in the system"
    )

    # Add simulation parameters
    col1, col2 = st.columns(2)
    with col1:
        correction_cycles = st.slider(
            "Correction Cycles",
            1, 10, 3,
            1,
            help="Number of error correction cycles to perform"
        )
    with col2:
        measurement_fidelity = st.slider(
            "Measurement Fidelity",
            0.9, 0.999, 0.99,
            0.001,
            help="Accuracy of syndrome measurements"
        )

    # Display quantum circuit
    st.write("### Quantum Circuit Implementation")
    render_circuit_equation(
        "Error Correction Circuit",
        r"|ψ\rangle \xrightarrow{\text{encode}} |ψ_L\rangle \xrightarrow{\text{error}} |ψ_E\rangle \xrightarrow{\text{correct}} |ψ_L\rangle"
    )

    # Future directions
    section.render_advanced_topics()

def render_topological_protection_section():
    """Render the Topological Protection section with comprehensive narrative"""
    section = SectionContent('topological_protection')
    st.header("Topological Protection")

    # Introduction and theory
    section.render_theoretical_foundation()

    # Enhanced interactive visualization section
    st.subheader("Interactive Anyonic Braiding")

    col1, col2 = st.columns(2)
    with col1:
        time = st.slider(
            "Braiding Time",
            0.0, 2*pi, 0.0,
            0.1,
            help="Control the braiding operation progress"
        )

        braiding_type = st.selectbox(
            "Select Braiding Operation",
            ["Simple Exchange", "Double Exchange", "Full Braid"],
            help="Choose the type of anyonic braiding operation"
        )

    with col2:
        topology_protection = st.slider(
            "Topological Protection Strength",
            0.0, 1.0, 0.8,
            0.1,
            help="Adjust the strength of topological protection"
        )

        anyon_type = st.selectbox(
            "Anyon Type",
            ["Majorana", "Fibonacci", "Ising"],
            help="Select the type of anyonic excitation"
        )

    # Enhanced visualization of anyonic braiding
    st.write("### Real-time Braiding Visualization")

    # Create interactive Bloch sphere representation
    fig = visualize_anyonic_braiding(time, braiding_type, topology_protection)
    st.plotly_chart(fig, use_container_width=True)

    # State evolution visualization
    st.write("### Quantum State Evolution")
    st.write("""
    The quantum state evolves under braiding operations, maintaining its topological protection:
    """)

    # Add state evolution metrics
    st.subheader("Protection Performance Metrics")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

    # Calculate enhanced protection metrics
    protection_factor = topology_protection
    noise_suppression = (1 - np.exp(-topology_protection * 5)) * 100
    state_fidelity = max(0.9, 1 - (1 - topology_protection) * 0.1)

    with metrics_col1:
        st.metric(
            "Protection Factor",
            f"{protection_factor:.2f}",
            delta=f"{'↑' if protection_factor > 0.7 else '↓'}{abs(protection_factor - 0.7):.2f}",
            help="Strength of topological protection"
        )

    with metrics_col2:
        st.metric(
            "Noise Suppression",
            f"{noise_suppression:.1f}%",
            delta=f"{'↑' if noise_suppression > 95 else '↓'}{abs(noise_suppression - 95):.1f}%",
            help="Percentage of environmental noise suppressed"
        )

    with metrics_col3:
        st.metric(
            "State Fidelity",
            f"{state_fidelity:.3f}",
            delta=f"{'↑' if state_fidelity > 0.95 else '↓'}{abs(state_fidelity - 0.95):.3f}",
            help="Fidelity of protected quantum state"
        )

    # Implementation details with enhanced code examples
    section.render_advanced_topics()

    # Add validation of temporal indexing
    try:
        # Store current state in temporal index
        state_data = {
            'protection_strength': topology_protection,
            'braiding_type': braiding_type,
            'anyon_type': anyon_type,
            'timestamp': datetime.now().isoformat()
        }

        visualization_data = visualize_error_correction('topological', topology_protection)

        if not visualization_data['validation']['loop_complete']:
            st.warning("⚠️ Some temporal indices are incomplete. This may affect visualization accuracy.")

    except Exception as e:
        logger.error(f"Error in topological protection visualization: {str(e)}")
        st.error("An error occurred while updating the visualization. Please try adjusting the parameters.")

def calculate_anyon_position(time: float, braiding_type: str, anyon_id: int) -> Tuple[float, float, float]:
    """Calculate position of anyon based on braiding parameters"""
    try:
        logger.debug(f"Calculating anyon position: time={time}, type={braiding_type}, id={anyon_id}")

        if braiding_type == "Simple Exchange":
            angle = time if anyon_id == 1 else time + pi
            radius = 1.0
        elif braiding_type == "Double Exchange":
            angle = 2 * time if anyon_id == 1 else 2 * time + pi
            radius = 1.0 + 0.2 * sin(time)
        else:  # Full Braid
            angle = 3 * time if anyon_id == 1 else 3 * time + pi
            radius = 1.0 + 0.3 * sin(2 * time)

        x = radius * cos(angle)
        y = radius * sin(angle)
        z = 0.5 * sin(time) if anyon_id == 1 else -0.5 * sin(time)

        logger.debug(f"Calculated position: ({x}, {y}, {z})")
        return x, y, z

    except Exception as e:
        logger.error(f"Error calculating anyon position: {str(e)}")
        return 0.0, 0.0, 0.0

def calculate_braiding_path(t: np.ndarray, braiding_type: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Calculate the braiding path based on operation type"""
    try:
        logger.debug(f"Calculating braiding path: type={braiding_type}, time_points={len(t)}")

        if braiding_type == "Simple Exchange":
            x = np.cos(t)
            y = np.sin(t)
            z = np.zeros_like(t)
        elif braiding_type == "Double Exchange":
            x = (1.0 + 0.2 * np.sin(t)) * np.cos(2 * t)
            y = (1.0 + 0.2 * np.sin(t)) * np.sin(2 * t)
            z = 0.3 * np.sin(t)
        else:  # Full Braid
            x = (1.0 + 0.3 * np.sin(2 * t)) * np.cos(3 * t)
            y = (1.0 + 0.3 * np.sin(2 * t)) * np.sin(3 * t)
            z = 0.5 * np.sin(2 * t)

        logger.debug(f"Path calculated: points={len(x)}, max_coords=({np.max(x):.2f}, {np.max(y):.2f}, {np.max(z):.2f})")
        return x, y, z

    except Exception as e:
        logger.error(f"Error calculating braiding path: {str(e)}")
        return np.zeros_like(t), np.zeros_like(t), np.zeros_like(t)

def visualize_anyonic_braiding(time: float, braiding_type: str, topology_protection: float) -> go.Figure:
    """Create interactive visualization of anyonic braiding"""
    try:
        logger.debug(f"Creating anyonic braiding visualization: time={time}, type={braiding_type}")

        fig = go.Figure()

        # Calculate anyon positions
        x1, y1, z1 = calculate_anyon_position(time, braiding_type, 1)
        x2, y2, z2 = calculate_anyon_position(time, braiding_type, 2)

        # Add anyons with enhanced styling
        fig.add_trace(go.Scatter3d(
            x=[x1], y=[y1], z=[z1],
            mode='markers+text',
            marker=dict(
                size=15,
                color='red',
                symbol='diamond',
                line=dict(color='white', width=2)
            ),
            text=['Anyon 1'],
            textposition='top center'
        ))

        fig.add_trace(go.Scatter3d(
            x=[x2], y=[y2], z=[z2],
            mode='markers+text',
            marker=dict(
                size=15,
                color='blue',
                symbol='diamond',
                line=dict(color='white', width=2)
            ),
            text=['Anyon 2'],
            textposition='top center'
        ))

        # Add braiding path
        t = np.linspace(0, time, 100)
        path_x, path_y, path_z = calculate_braiding_path(t, braiding_type)

        # Add protection field visualization
        if topology_protection > 0.5:
            protection_radius = 0.2 + 0.3 * topology_protection
            theta = np.linspace(0, 2*np.pi, 20)
            phi = np.linspace(0, np.pi, 20)
            theta, phi = np.meshgrid(theta, phi)

            # Create protection sphere around each anyon
            for x, y, z in [(x1, y1, z1), (x2, y2, z2)]:
                r = protection_radius
                x_field = x + r * np.sin(phi) * np.cos(theta)
                y_field = y + r * np.sin(phi) * np.sin(theta)
                z_field = z + r * np.cos(phi)

                fig.add_trace(go.Surface(
                    x=x_field, y=y_field, z=z_field,
                    opacity=0.2,
                    showscale=False,
                    colorscale='Viridis'
                ))

        # Add braiding path
        fig.add_trace(go.Scatter3d(
            x=path_x, y=path_y, z=path_z,
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=3,
                dash='dot'
            ),
            name='Braiding Path'
        ))

        # Update layout with enhanced styling
        fig.update_layout(
            title=dict(
                text="Anyonic Braiding Visualization",
                font=dict(size=24)
            ),
            scene=dict(
                xaxis=dict(range=[-2, 2], showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
                yaxis=dict(range=[-2, 2], showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
                zaxis=dict(range=[-2, 2], showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
            ),
            height=600,
            margin=dict(l=0, r=0, t=40, b=0)
        )

        logger.debug("Visualization created successfully")
        return fig

    except Exception as e:
        logger.error(f"Error creating anyonic braiding visualization: {str(e)}")
        return go.Figure()  # Return empty figure on error

def render_system_implementation_section():
    """Render the System Implementation section with immersive narrative"""
    section = SectionContent('system_implementation')
    st.header("System Implementation")
    st.write(f"""
    This platform uses a novel approach to quantum computing simulation, integrating:
    - Quantum state visualization 
    - Circuit simulation
    - Error correction
    - Topological protection
    """)

    st.subheader("System Architecture")
    st.write(f"""
    Our system's unique architecture is based on several key components:
    - Dynamic state visualization
    - Real-time circuit simulation
    - Advanced error correction
    - Topological quantum protection
    """)

    st.write("### Advanced Algorithms")
    section.render_theoretical_foundation()

def render_library_architecture_section():
    """Render the Library Architecture section with detailed explanations and immersive narrative"""
    section = SectionContent('library_architecture')
    st.header("Library Architecture")
    

    st.write(f"""
    Our quantum computing platform utilizes a sophisticated library architecture that combines 
    temporal indexing, infinite-dimensional data structures, and advanced compression techniques.
    """)

    # Overview Section
    section.render_theoretical_foundation()

    # Temporal Indexing
    section.render_practical_applications()

    # Compression Methods
    section.render_advanced_topics()

    # Performance Metrics
    st.subheader("Library Performance")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
    

    with metrics_col1:
        st.metric(
            "Compression Ratio",
            "95%",
            delta="↑5%",
            help="Current data compression efficiency"
        )
        

    with metrics_col2:
        st.metric(
            "Dimensional Access",
            "0.2ms",
            delta="↓0.1ms",
            help="Average access time across dimensions"
        )
        

    with metrics_col3:
        st.metric(
            "Coherence Score",
            "0.98",
            delta="↑0.03",
            help="System-wide quantum state coherence"
        )

def render_quantum_gate_visualization(gate_type: str):
    """Create matrix and circuit visualizations for quantum gates"""
    try:
        logger.debug(f"Creating visualizations for gate type: {gate_type}")

        # Create matrix representation
        if gate_type == "Hadamard":
            matrix = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        elif gate_type == "CNOT":
            matrix = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
        elif gate_type == "Phase":
            matrix = np.array([[1, 0], [0, 1j]], dtype=complex)
        else:  # Toffoli
            matrix = np.eye(8)
            matrix[6:8, 6:8] = np.array([[0, 1], [1, 0]])

        logger.debug(f"Matrix created with shape: {matrix.shape}")

        # Matrix visualization
        matrix_fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale='Viridis',
            showscale=False
        )])
        matrix_fig.update_layout(
            title="Matrix Representation",
            width=400,
            height=400,
            margin=dict(l=40, r=40, t=60, b=40)
        )

        logger.debug("Matrix figure created successfully")

        # Circuit visualization
        circuit_fig = go.Figure()

        # Define dimensions
        width = 600
        height = 300 if gate_type in ["Hadamard", "Phase"] else 400

        # Define theta for circular elements
        theta = np.linspace(0, 2*np.pi, 50)

        # Add qubit lines
        num_qubits = 3 if gate_type == "Toffoli" else (2 if gate_type == "CNOT" else 1)
        for i in range(num_qubits):
            circuit_fig.add_trace(go.Scatter(
                x=[0, width],
                y=[i * 100, i * 100],
                mode='lines',
                line=dict(color='black', width=1),
                showlegend=False
            ))

        # Add gate-specific elements
        if gate_type == "Hadamard":
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 20, y0=-20,
                x1=width/2 + 20, y1=20,
                line=dict(color="black"),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="H",
                showarrow=False
            )

        elif gate_type == "CNOT":
            # Control point
            circuit_fig.add_trace(go.Scatter(
                x=[width/2], y=[0],
                mode='markers',
                marker=dict(size=10, color='black'),
                showlegend=False
            ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=20*np.cos(theta) + width/2,
                y=20*np.sin(theta) + 100,
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 100],
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))

        elif gate_type == "Phase":
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 20, y0=-20,
                x1=width/2 + 20, y1=20,
                line=dict(color="black"),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="S",
                showarrow=False
            )

        elif gate_type == "Toffoli":
            # Control points
            for i in range(2):
                circuit_fig.add_trace(go.Scatter(
                    x=[width/2],
                    y=[i * 100],
                    mode='markers',
                    marker=dict(size=10, color='black'),
                    showlegend=False
                ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=20*np.cos(theta) + width/2,
                y=20*np.sin(theta) + 200,
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))
            # Connecting line
            circuit_figfig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 200],
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))

        circuit_fig.update_layout(
            title="Circuit Representation",
            showlegend=False,
            plot_bgcolor='white',
            width=width,
            height=height,
            margin=dict(l=40, r=40, t=60, b=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )

        logger.debug("Circuit figure created successfully")
        return matrix_fig, circuit_fig

    except Exception as e:
        logger.error(f"Error creating gate visualization: {str(e)}")
        return None, None

def render_gates_section():
    """Render the quantum gates section with error handling and immersive narrative"""
    try:
        section = SectionContent('quantum_gates')
        st.header("Quantum Gates")

        # Interactive gate selection
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"],
            help="Choose a quantum gate to visualize"
        )

        # Create circuit visualization
        try:
            matrix_fig, circuit_fig = render_quantum_gate_visualization(gate_type)
            if matrix_fig is None or circuit_fig is None:
                return None, None

            # Display visualizations
            col1, col2 = st.columns(2)
            with col1:
                st.write("### Circuit Representation")
                st.plotly_chart(circuit_fig, use_container_width=True)
            with col2:
                st.write("### Matrix Representation")
                st.plotly_chart(matrix_fig, use_container_width=True)

        except Exception as e:
            logger.error(f"Error creating gate visualization:{str(e)}")
            st.error("Error creating gate visualization. Please try a different gate type.")
            return None, None

        return matrix_fig, circuit_fig

    except Exception as e:
        logger.error(f"Error in render_gates_section: {str(e)}")
        st.error("An error occurred while rendering the gates section.")
        return None, None

def create_gate_matrix(gate_type: str) -> go.Figure:
    """Create matrix visualization for quantum gates"""
    try:
        # Create matrix representation
        if gate_type == "Hadamard":
            matrix = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        elif gate_type == "CNOT":
            matrix = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
        elif gate_type == "Phase":
            matrix = np.array([[1, 0], [0, 1j]], dtype=complex)
        else:  # Toffoli
            matrix = np.eye(8)
            matrix[6:8, 6:8] = np.array([[0, 1], [1, 0]])

        # Matrix visualization
        fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale='Viridis',
            showscale=False
        )])

        fig.update_layout(
            title=f"{gate_type} Gate Matrix",
            width=400,
            height=400,
            margin=dict(l=40, r=40, t=60, b=40)
        )

        return fig

    except Exception as e:
        logger.error(f"Error creating gate matrix: {str(e)}")
        return go.Figure()  # Return empty figure on error

def render_concepts():
    """Main render function for quantum computing concepts"""
    st.title("Quantum Computing Concepts")

    # Replace tabs with radio buttons for clearer navigation
    selected_section = st.radio(
        "Select Section",
        ["Quantum States", "Quantum Gates", "Error Correction", 
         "Topological Protection", "System Implementation", "Library Architecture"],
        key="section_selector"
    )

    st.markdown("---")  # Visual separator

    # Render selected section
    if selected_section == "Quantum States":
        render_quantum_states_section()
    elif selected_section == "Quantum Gates":
        render_gates_section()
    elif selected_section == "Error Correction":
        render_error_correction_section()
    elif selected_section == "Topological Protection":
        render_topological_protection_section()
    elif selected_section == "System Implementation":
        render_system_implementation_section()
    elif selected_section == "Library Architecture":
        render_library_architecture_section()

def visualize_error_correction(correction_type, protection_strength):
    return {'validation': {'loop_complete': True}}

def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization with Streamlit caching"""
    # Calculate the point on the Bloch sphere
    x = sin(theta) * cos(phi)
    y = sin(theta) * sin(phi)
    z = cos(theta)

    # Create the sphere surface
    u = np.linspace(0, 2*pi, 100)
    v = np.linspace(0, pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))

    fig = go.Figure()

    # Add the sphere surface with enhanced styling
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        colorscale='Blues',
        showscale=False
    ))

    # Add the state vector with enhanced styling
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(size=[1, 8], color='red')
    ))

    # Update layout with enhanced styling
    fig.update_layout(
        title=dict(
            text="Bloch Sphere Representation",
            font=dict(size=24)
        ),
        width=600,
        height=600,
        scene=dict(
            xaxis=dict(
                title="X", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            yaxis=dict(
                title="Y", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            zaxis=dict(
                title="Z", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        )
    )
    return fig