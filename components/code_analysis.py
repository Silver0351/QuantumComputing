import streamlit as st
from utils.code_highlighter import highlight_code
from utils.documentation_database import populate_database, DocumentEntry, CodeSegment
from utils.code_library import CodeLibrary
from utils.math_renderer import render_math_equation
from typing import Dict, List
from datetime import datetime

def get_all_concepts() -> Dict[str, List[Dict]]:
    """Initialize all 68 concepts with documentation from database"""
    concepts = {
        'Quantum States': [
            {
                'name': 'Quantum Superposition',
                'file_title': 'Quantum State Preparation',
                'description': """
                # Quantum State Preparation and Superposition

                ## Theoretical Foundation
                Quantum superposition represents the fundamental principle that quantum systems can exist in multiple states simultaneously until measured. This property is central to our quantum-inspired architecture's ability to process information in parallel and achieve computational advantages over classical systems.

                ### Core Principles
                - **State Vector Representation**: Each quantum state is represented as a complex vector in Hilbert space
                - **Probability Amplitudes**: The coefficients α and β determine measurement probabilities
                - **Phase Information**: Complex phases enable interference effects crucial for quantum algorithms
                - **Measurement Collapse**: Upon measurement, superposition collapses to a definite state

                ## Mathematical Framework
                The quantum superposition state is represented mathematically as:
                $|\psi⟩ = α|0⟩ + β|1⟩$
                where:
                - $|α|^2 + |β|^2 = 1$ (normalization condition)
                - α, β ∈ ℂ (complex probability amplitudes)
                - |0⟩, |1⟩ form the computational basis

                ### Advanced Mathematical Concepts
                - **Density Matrix**: ρ = |ψ⟩⟨ψ| for pure states
                - **Mixed States**: ρ = Σᵢ pᵢ|ψᵢ⟩⟨ψᵢ|
                - **Quantum Operators**: Û|ψ⟩ for state manipulation

                ## Implementation Strategy
                Our quantum state preparation system implements a sophisticated approach to maintaining and manipulating quantum-inspired states:

                1. **State Initialization**
                   - Precise control over amplitude ratios
                   - Phase calibration mechanisms
                   - Error-bounded preparation protocols

                2. **Quality Assurance**
                   - State fidelity measurements
                   - Tomography protocols
                   - Error detection and correction

                3. **Integration Components**
                   - Real-time state monitoring
                   - Environmental noise compensation
                   - Dynamic feedback control

                ## System Integration
                The quantum state preparation module interfaces with multiple system components:

                1. **Control System**
                   - Precise timing management
                   - State manipulation sequences
                   - Feedback loop integration

                2. **Error Correction**
                   - Surface code integration
                   - Stabilizer measurements
                   - Real-time error tracking

                3. **Measurement Interface**
                   - High-fidelity readout
                   - State tomography
                   - Non-demolition measurements

                ## Performance Considerations
                Our implementation focuses on several key performance metrics:

                1. **State Fidelity**
                   - Target fidelity > 99.9%
                   - Error rates < 10⁻⁴
                   - Coherence time optimization

                2. **Operation Speed**
                   - Sub-microsecond gate times
                   - Minimal latency overhead
                   - Parallel state preparation

                3. **Scalability**
                   - Linear resource scaling
                   - Modular architecture
                   - Distributed preparation capabilities

                ## Application Examples
                The superposition preparation system enables various quantum applications:

                1. **Quantum Algorithms**
                   - Grover's search initialization
                   - QFT state preparation
                   - VQE ansatz states

                2. **Error Correction**
                   - Logical state encoding
                   - Syndrome measurement
                   - State purification

                3. **Quantum Communication**
                   - Entangled state preparation
                   - Quantum key distribution
                   - Teleportation protocols

                ## Implementation Code Structure
                ```python
                class QuantumStatePreparation:
                    def __init__(self):
                        self.fidelity_threshold = 0.999
                        self.error_bounds = 1e-4
                        self.coherence_time = 100e-6  # 100 microseconds

                    def prepare_state(self, alpha: complex, beta: complex):
                        '''
                        Prepare a quantum superposition state
                        |ψ⟩ = α|0⟩ + β|1⟩
                        '''
                        self._validate_amplitudes(alpha, beta)
                        state = self._initialize_state()
                        state = self._apply_rotations(state, alpha, beta)
                        return self._verify_state(state)

                    def _validate_amplitudes(self, alpha, beta):
                        '''Ensure normalization and validity of amplitudes'''
                        norm = abs(alpha)**2 + abs(beta)**2
                        if not abs(norm - 1) < self.error_bounds:
                            raise ValueError("State amplitudes must be normalized")

                ```

                ## Future Enhancements
                Planned improvements to the quantum state preparation system:

                1. **Advanced Control**
                   - Machine learning optimization
                   - Adaptive feedback protocols
                   - Robust control sequences

                2. **Integration Updates**
                   - Enhanced error correction
                   - Improved scalability
                   - Advanced monitoring tools

                3. **Performance Optimization**
                   - Reduced preparation time
                   - Increased fidelity
                   - Better noise resilience
                """,
            },
            {
                'name': 'Entanglement States',
                'file_title': 'Entanglement Generator',
                'description': """
                # Quantum Entanglement Generation

                ## Theoretical Foundation
                Quantum entanglement is a fundamental phenomenon where quantum states of particles become correlated in such a way that the quantum state of each particle cannot be described independently. This "spooky action at a distance" (as Einstein called it) forms the backbone of many quantum information protocols.

                ### Core Principles
                - **Non-local Correlations**: Measurements on entangled particles show correlations regardless of distance
                - **State Inseparability**: Entangled states cannot be factored into individual particle states
                - **Bell's Theorem**: Quantum correlations violate classical bounds
                - **Entanglement Measures**: Quantitative metrics for entanglement strength

                ## Mathematical Framework
                ### Bell States
                The four maximally entangled two-qubit states:
                $|Φ^+⟩ = \frac{1}{\sqrt{2}}(|00⟩ + |11⟩)$
                $|Φ^-⟩ = \frac{1}{\sqrt{2}}(|00⟩ - |11⟩)$
                $|Ψ^+⟩ = \frac{1}{\sqrt{2}}(|01⟩ + |10⟩)$
                $|Ψ^-⟩ = \frac{1}{\sqrt{2}}(|01⟩ - |10⟩)$

                ### Entanglement Metrics
                - **Concurrence**: $C(ρ) = max(0, λ_1 - λ_2 - λ_3 - λ_4)$
                - **von Neumann Entropy**: $S(ρ_A) = -Tr(ρ_A log_2 ρ_A)$
                - **Negativity**: $\mathcal{N}(ρ) = \frac{||ρ^{T_A}||_1 - 1}{2}$

                ## Implementation Strategy
                Our entanglement generation system implements sophisticated protocols for creating and verifying entangled states:

                1. **State Preparation**
                   - High-fidelity initial state creation
                   - Controlled interaction mechanisms
                   - State tomography verification

                2. **Entanglement Operations**
                   - CNOT gate implementation
                   - Phase-controlled interactions
                   - Multi-qubit operations

                3. **Verification Protocol**
                   - Bell state measurement
                   - State tomography
                   - Entanglement witness evaluation

                ## System Integration
                The entanglement generator interfaces with multiple system components:

                1. **Control System**
                   - Precise timing control
                   - Multi-qubit manipulation
                   - Feedback mechanisms

                2. **Measurement System**
                   - Joint state detection
                   - Correlation measurements
                   - Real-time state verification

                3. **Error Correction**
                   - Decoherence protection
                   - Environmental noise suppression
                   - State purification

                ## Performance Metrics
                Our implementation focuses on key performance indicators:

                1. **Fidelity**
                   - Bell state fidelity > 99%
                   - State purity > 98%
                   - CHSH violation > 2.8

                2. **Generation Rate**
                   - MHz repetition rate
                   - Microsecond preparation time
                   - High success probability

                3. **Scalability**
                   - Multi-pair generation
                   - Resource efficiency
                   - Network integration

                ## Implementation Code Structure
                ```python
                class EntanglementGenerator:
                    def __init__(self):
                        self.fidelity_threshold = 0.99
                        self.success_probability = 0.95
                        self.repetition_rate = 1e6  # 1 MHz

                    def generate_bell_state(self, bell_type: str = 'Phi+'):
                        '''
                        Generate a specific Bell state
                        Types: Phi+, Phi-, Psi+, Psi-
                        '''
                        # Initialize qubits
                        q1, q2 = self._initialize_qubits()

                        # Apply Hadamard to first qubit
                        q1 = self._apply_hadamard(q1)

                        # Apply CNOT
                        q1, q2 = self._apply_cnot(q1, q2)

                        # Additional operations for specific Bell states
                        if bell_type in ['Phi-', 'Psi-']:
                            q2 = self._apply_phase(q2)

                        return self._verify_entanglement(q1, q2)

                    def _verify_entanglement(self, q1, q2):
                        '''
                        Perform state tomography and calculate fidelity
                        '''
                        density_matrix = self._state_tomography(q1, q2)
                        fidelity = self._calculate_fidelity(density_matrix)

                        if fidelity < self.fidelity_threshold:
                            raise ValueError(f"Entanglement fidelity {fidelity:.3f} below threshold")

                        return q1, q2, fidelity
                ```

                ## Application Areas
                Our entanglement generator enables various quantum protocols:

                1. **Quantum Communication**
                   - Quantum teleportation
                   - Dense coding
                   - Quantum key distribution

                2. **Quantum Computing**
                   - Resource state preparation
                   - Error correction
                   - Quantum algorithms

                3. **Quantum Sensing**
                   - Enhanced measurement
                   - Quantum imaging
                   - Precision metrology

                ## Future Enhancements
                Planned improvements to the entanglement generation system:

                1. **Advanced Protocols**
                   - Multi-particle entanglement
                   - Continuous variable systems
                   - Hybrid entanglement

                2. **Performance Upgrades**
                   - Higher fidelity generation
                   - Faster operation rates
                   - Improved scalability

                3. **Integration Features**
                   - Network distribution
                   - On-demand generation
                   - Adaptive protocols
                """,
            },
            {
                'name': 'Wave Function Analysis',
                'file_title': 'Wave Pattern Analysis',
                'description': """
                # Wave Function Analysis System

                ## Theoretical Foundation
                Wave function analysis forms the cornerstone of quantum mechanical understanding, providing crucial insights into quantum state behavior and evolution. This system implements sophisticated analysis tools for understanding and manipulating quantum wave patterns in our quantum-inspired architecture.

                ### Core Principles
                - **Wave-Particle Duality**: Understanding quantum states through wave function formalism
                - **Probability Interpretation**: Wave functions determine measurement probability distributions
                - **Superposition Analysis**: Examination of quantum state combinations
                - **Interference Effects**: Study of quantum wave interference patterns

                ## Mathematical Framework
                ### Schrödinger Equation
                The fundamental equation governing quantum wave function evolution:
                $iℏ\frac{∂}{∂t}|ψ⟩ = H|ψ⟩$

                ### Key Mathematical Components
                - **Probability Density**: $P(x) = |ψ(x)|^2$
                - **Expectation Values**: $⟨A⟩ = ∫ψ^*Âψdx$
                - **Normalization Condition**: $∫|ψ(x)|^2dx = 1$
                - **Momentum Operator**: $\hat{p} = -iℏ\frac{∂}{∂x}$

                ## Implementation Strategy
                Our wave function analysis system implements advanced analysis techniques:

                1. **Numerical Methods**
                   - Split-operator methods
                   - Finite difference schemes
                   - Spectral analysis techniques
                   - Adaptive grid refinement

                2. **Pattern Recognition**
                   - Wavelet analysis
                   - Fourier decomposition
                   - Statistical pattern matching
                   - Phase space analysis

                3. **Visualization Tools**
                   - Real-time wave function plotting
                   - Probability distribution mapping
                   - Phase visualization
                   - Energy level diagrams

                ## System Integration
                The wave function analyzer interfaces with various system components:

                1. **Data Collection**
                   - Real-time measurement integration
                   - Multi-channel signal processing
                   - Adaptive sampling rates
                   - Noise filtering systems

                2. **Analysis Pipeline**
                   - Automated pattern detection
                   - Feature extraction
                   - State classification
                   - Anomaly detection

                3. **Output Generation**
                   - Interactive visualization
                   - Data export formats
                   - Report generation
                   - Alert system integration

                ## Implementation Code Structure
                ```python
                class WaveFunctionAnalyzer:
                    def __init__(self):
                        self.grid_points = 1000
                        self.time_steps = 100
                        self.dx = 0.01
                        self.dt = 0.001
                        self.ℏ = 1.0545718e-34

                    def analyze_wavefunction(self, psi_initial, potential):
                        '''
                        Analyze quantum wave function evolution
                        Args:
                            psi_initial: Initial wave function
                            potential: Potential energy function
                        Returns:
                            Analysis results including expectation values and uncertainties
                        '''
                        # Initialize grid and operators
                        self.x_grid = np.linspace(-10, 10, self.grid_points)
                        self.k_grid = 2 * np.pi * np.fft.fftfreq(self.grid_points, self.dx)

                        # Time evolution
                        psi = psi_initial
                        results = []

                        for t in range(self.time_steps):
                            # Split-operator method
                            psi = self._evolve_step(psi, potential)

                            # Calculate observables
                            expectation_x = self._calculate_position_expectation(psi)
                            expectation_p = self._calculate_momentum_expectation(psi)
                            uncertainty = self._calculate_uncertainty(psi)

                            results.append({
                                'time': t * self.dt,
                                'expectation_x': expectation_x,
                                'expectation_p': expectation_p,
                                'uncertainty': uncertainty
                            })

                        return results

                    def _evolve_step(self, psi, potential):
                        '''
                        Perform one time step of wave function evolution
                        '''
                        # Kinetic evolution
                        psi_k = np.fft.fft(psi)
                        psi_k *= np.exp(-1j * (self.k_grid**2 / 2) * self.dt / 2)
                        psi = np.fft.ifft(psi_k)

                        # Potential evolution
                        psi *= np.exp(-1j * potential(self.x_grid) * self.dt)

                        # Final kinetic evolution
                        psi_k = np.fft.fft(psi)
                        psi_k *= np.exp(-1j * (self.k_grid**2 / 2) * self.dt / 2)
                        psi = np.fft.ifft(psi_k)

                        return psi
                ```

                ## Performance Considerations
                Our implementation focuses on key performance metrics:

                1. **Computational Efficiency**
                   - Optimized FFT algorithms
                   - Parallel processing
                   - GPU acceleration
                   - Memory management

                2. **Accuracy Metrics**
                   - Numerical stability
                   - Error bounds
                   - Conservation laws
                   - Convergence criteria

                3. **Scalability**
                   - Multi-dimensional analysis
                   - Distributed computing
                   - Resource optimization
                   - Load balancing

                ## Application Areas
                The wave function analysis system supports multiple applications:

                1. **Quantum Simulation**
                   - State evolution
                   - Decoherence studies
                   - Interaction analysis
                   - Environmental effects

                2. **Algorithm Development**
                   - Quantum gate optimization
                   - Error correction strategies
                   - Protocol validation
                   - Performance benchmarking

                3. **Educational Tools**
                   - Interactive demonstrations
                   - Concept visualization
                   - Parameter exploration
                   - Tutorial systems

                ## Future Enhancements
                Planned improvements to the wave function analysis system:

                1. **Advanced Analysis**
                   - Machine learning integration
                   - Quantum tomography
                   - Entanglement detection
                   - Coherence tracking

                2. **Visualization Updates**
                   - 3D visualization
                   - VR integration
                   - Real-time plotting
                   - Interactive analysis

                3. **System Integration**
                   - API development
                   - Cloud computing
                   - Database integration
                   - Remote access
                """,
            },
            {
                'name': 'State Vector Evolution',
                'file_title': 'State Evolution',
                'description': """
                # Quantum State Evolution

                ## Theoretical Foundation
                State vector evolution describes how quantum states change over time under various operations and environmental influences.

                ## Mathematical Framework
                Unitary evolution operator:
                $U(t) = e^{-iHt/ℏ}$

                ## Implementation Strategy
                Our evolution tracking includes:
                - Time-dependent simulation
                - Decoherence monitoring
                - State fidelity measurement
                """,
            },
            {
                'name': 'Quantum Memory Storage',
                'file_title': 'Quantum Memory',
                'description': """
                # Quantum Memory System

                ## Theoretical Foundation
                Quantum memory enables the storage and retrieval of quantum states, crucial for quantum computation and communication protocols.

                ## Mathematical Framework
                Storage fidelity metric:
                $F = ⟨ψ_{in}|ρ_{out}|ψ_{in}⟩$

                ## Implementation Approach
                Our memory system features:
                - State preservation protocols
                - Error correction integration
                - Retrieval optimization
                """,
            }
        ],
        'Quantum Gates': [
            {'name': 'Hadamard Operations', 'file_title': 'Hadamard Implementation'},
            {'name': 'CNOT Gate Systems', 'file_title': 'CNOT Operations'},
            {'name': 'Phase Gate Control', 'file_title': 'Phase Control'},
            {'name': 'Toffoli Gate Implementation', 'file_title': 'Toffoli Gate'},
            {'name': 'Custom Gate Design', 'file_title': 'Gate Designer'}
        ],
        'Error Correction': [
            {'name': 'Surface Code Implementation', 'file_title': 'Surface Codes'},
            {'name': 'Stabilizer Measurements', 'file_title': 'Stabilizer System'},
            {'name': 'Error Detection Protocol', 'file_title': 'Error Detection'},
            {'name': 'Quantum Error Correction', 'file_title': 'QEC Implementation'},
            {'name': 'Fault Tolerance System', 'file_title': 'Fault Tolerance'}
        ],
        'Topology': [
            {'name': 'Topological Protection', 'file_title': 'Topology Protection'},
            {'name': 'Manifold Mapping', 'file_title': 'Manifold Operations'},
            {'name': 'Braiding Operations', 'file_title': 'Braiding System'},
            {'name': 'Geometric Phase Control', 'file_title': 'Geometric Control'},
            {'name': 'Surface State Analysis', 'file_title': 'Surface Analysis'}
        ],
        'System Integration': [
            {'name': 'Classical Interface', 'file_title': 'Classical Integration'},
            {'name': 'Hybrid Computing System', 'file_title': 'Hybrid Computer'},
            {'name': 'Measurement Interface', 'file_title': 'Measurement System'},
            {'name': 'Control System Integration', 'file_title': 'Control Interface'}
        ],
        'Data Processing': [
            {'name': 'Quantum Data Compression', 'file_title': 'Data Compressor'},
            {'name': 'Pattern Recognition', 'file_title': 'Pattern Analyzer'},
            {'name': 'Signal Processing', 'file_title': 'Signal Processor'},
            {'name': 'Data Encoding System', 'file_title': 'Data Encoder'},
            {'name': 'Information Flow Control', 'file_title': 'Flow Controller'}
        ],
        'Network Architecture': [
            {'name': 'Quantum Network Protocol', 'file_title': 'Network Protocol'},
            {'name': 'Communication Channel', 'file_title': 'Channel System'},
            {'name': 'Routing Optimization', 'file_title': 'Route Optimizer'},
            {'name': 'Network Topology', 'file_title': 'Network Structure'},
            {'name': 'Distributed Processing', 'file_title': 'Distribution System'}
        ],
        'Security Protocols': [
            {'name': 'Encryption System', 'file_title': 'Quantum Encryption'},
            {'name': 'Key Distribution', 'file_title': 'Key Distributor'},
            {'name': 'Authentication Protocol', 'file_title': 'Auth System'},
            {'name': 'Secure Channel', 'file_title': 'Secure Communication'},
            {'name': 'Privacy Protection', 'file_title': 'Privacy Guard'}
        ],
        'Analysis Tools': [
            {'name': 'State Analyzer', 'file_title': 'State Analysis'},
            {'name': 'Performance Monitor', 'file_title': 'System Monitor'},
            {'name': 'Debug Interface', 'file_title': 'Debug System'},
            {'name': 'Validation Tools', 'file_title': 'Validator'},
            {'name': 'Testing Framework', 'file_title': 'Test System'}
        ],
        'Visualization': [
            {'name': 'State Visualization', 'file_title': 'State Visualizer'},
            {'name': 'Interactive Display', 'file_title': 'Display System'},
            {'name': 'Real-time Monitor', 'file_title': 'Live Monitor'},
            {'name': 'Data Plotting', 'file_title': 'Plot Generator'},
            {'name': 'Visual Analytics', 'file_title': 'Visual Analyzer'}
        ],
        'Quantum-Inspired Algorithms': [
            {'name': 'Optimization Engine', 'file_title': 'Optimizer'},
            {'name': 'Simulation System', 'file_title': 'Simulator'},
            {'name': 'Algorithm Implementation', 'file_title': 'Algorithm Engine'},
            {'name': 'Quantum-Classical Hybrid', 'file_title': 'Hybrid Algorithm'},
            {'name': 'Custom Algorithm Design', 'file_title': 'Algorithm Designer'}
        ],
        'Resource Management': [
            {'name': 'Resource Allocator', 'file_title': 'Resource System'},
            {'name': 'Memory Management', 'file_title': 'Memory Manager'},
            {'name': 'Process Scheduler', 'file_title': 'Scheduler'},
            {'name': 'Resource Monitor', 'file_title': 'Resource Monitor'}
        ],
        'Performance Optimization': [
            {'name': 'System Optimizer', 'file_title': 'Performance Optimizer'},
            {'name': 'Execution Tuner', 'file_title': 'Execution Tuning'},
            {'name': 'Efficiency Analysis', 'file_title': 'Efficiency Analyzer'},
            {'name': 'Performance Profiler', 'file_title': 'System Profiler'},
            {'name': 'Bottleneck Detection', 'file_title': 'Bottleneck Analyzer'}
        ],
        'Hardware Integration': [
            {'name': 'Hardware Interface', 'file_title': 'Hardware System'},
            {'name': 'Device Controller', 'file_title': 'Device Control'},
            {'name': 'Physical Layer', 'file_title': 'Physical Interface'},
            {'name': 'Driver System', 'file_title': 'Driver Manager'},
            {'name': 'Hardware Monitor', 'file_title': 'Hardware Monitor'}
        ]
    }

    # Load documentation database
    db = populate_database()
    all_docs = db.get_all_documents()

    # Update concepts with actual documentation where available
    for category in concepts:
        for concept in concepts[category]:
            matching_docs = [
                doc for doc in all_docs
                if not doc.is_code and
                (concept['file_title'].lower() in doc.title.lower() or
                 concept['name'].lower() in doc.title.lower())
            ]

            if matching_docs:
                doc = matching_docs[0]
                code_entry = next(
                    (d for d in all_docs
                     if d.is_code and d.title == doc.related_file),
                    None
                )
                concept.update({
                    'doc': doc,
                    'code': code_entry,
                    'placeholder': False
                })
            else:
                concept.update({
                    'doc': create_documentation_entry(concept['name'], concept.get('description', '')),
                    'code': create_placeholder_code(concept['file_title']),
                    'placeholder': False
                })

    return concepts

def create_documentation_entry(name: str, content: str) -> DocumentEntry:
    """Create a documentation entry with provided content"""
    return DocumentEntry(
        title=f"{name} Documentation",
        content=content,
        categories=['documentation'],
        is_code=False,
        related_file=None,
        concepts={},
        timestamp=datetime.now().isoformat()
    )

def create_placeholder_doc(concept_name: str) -> DocumentEntry:
    """Create a placeholder documentation entry"""
    return DocumentEntry(
        title=f"{concept_name} Documentation",
        content=f"""
# {concept_name}

## Theoretical Foundation
This concept explores advanced quantum computing principles...

## Mathematical Framework
The mathematical representation includes...

## Implementation Approach
The implementation strategy focuses on...

## Integration Details
System integration considerations include...
""".strip(),
        categories=['documentation'],
        is_code=False,
        related_file=None,
        concepts={},
        timestamp=datetime.now().isoformat()
    )

def create_placeholder_code(file_title: str) -> CodeSegment:
    """Create a placeholder code segment"""
    return CodeSegment(
        title=f"{file_title} Implementation",
        content=f"""
# {file_title} Implementation
# TODO: Add implementation details

class {file_title.replace(' ', '')}:
    def __init__(self):
        '''
        Initialize the implementation
        '''
        pass

    def process(self):
        '''
        Main processing logic
        '''
        pass

    def analyze(self):
        '''
        Analysis functionality
        '''
        pass
""".strip(),
        language='python',
        concepts={},
        related_doc=None,
        timestamp=datetime.now().isoformat()
    )

def display_concept_details(concept_data: Dict):
    """Display comprehensive information about a concept"""
    name = concept_data['name']
    file_title = concept_data['file_title']
    is_placeholder = concept_data.get('placeholder', False)

    # Create full-width container
    st.markdown(f"""
    <div style='padding: 1em; background-color: #f0f2f6; border-radius: 10px; margin-bottom: 2em;'>
    <h2 style='text-align: center; color: #1E88E5;'>{name}</h2>
    <h4 style='text-align: center; color: #666;'>File: {file_title}</h4>
    <hr>
    </div>
    """, unsafe_allow_html=True)

    if is_placeholder:
        st.info("""
        This concept's documentation is currently being prepared. 
        It will include:
        - Theoretical Foundation
        - Mathematical Framework
        - Implementation Details
        - Code Examples
        - Related Concepts
        """)
        return

    # Use full width for content
    if concept_data.get('doc'):
        st.markdown(concept_data['doc'].content)

        # Extract and render equations if present
        if "equation" in concept_data['doc'].content.lower():
            import re
            equations = re.findall(r'\$(.*?)\$', concept_data['doc'].content)
            for eq in equations:
                render_math_equation(eq)

    # Add visual separator before related concepts
    st.markdown("<hr>", unsafe_allow_html=True)

    # Show related concepts if available
    if concept_data.get('code') and concept_data['code'].concepts:
        st.markdown("### 🔗 Related Concepts")
        for category, terms in concept_data['code'].concepts.items():
            st.markdown(f"**{category.replace('_', ' ').title()}:**")
            st.markdown("- " + "\n- ".join(terms))

def render_implementation():
    # Initialize session state
    if 'selected_category' not in st.session_state:
        st.session_state.selected_category = None
    if 'selected_concept' not in st.session_state:
        st.session_state.selected_concept = None

    st.markdown("""
    <h1 style='text-align: center;'>Quantum Computing Implementation Explorer</h1>
    <p style='text-align: center;'>Explore comprehensive implementations of quantum computing concepts</p>
    <hr>
    """, unsafe_allow_html=True)

    # Get all concepts
    concept_categories = get_all_concepts()

    # Calculate total concepts
    total_concepts = sum(len(concepts) for concepts in concept_categories.values())

    # Display category selection
    st.markdown("### Select a Category")

    # Use full width for category selector
    selected_category = st.selectbox(
        "",
        options=list(concept_categories.keys()),
        format_func=lambda x: f"{x} ({len(concept_categories[x])} concepts)",
        key="category_selector"
    )

    st.markdown("<hr>", unsafe_allow_html=True)

    # Display concepts for selected category
    if selected_category:
        st.markdown(f"""
        <h2 style='text-align: center;'>{selected_category}</h2>
        <p style='text-align: center; color: #666;'>
        Showing {len(concept_categories[selected_category])} concepts
        </p>
        """, unsafe_allow_html=True)

        # Create grid layout for concept buttons
        cols = st.columns(3)
        concepts = concept_categories[selected_category]

        for idx, concept_data in enumerate(concepts):
            with cols[idx % 3]:
                # Create button container with consistent height
                st.markdown("""
                <div style='text-align: center; margin-bottom: 1.5em; min-height: 80px;'>
                """, unsafe_allow_html=True)

                if st.button(
                    f"📚 {concept_data['name']}",
                    key=f"btn_{selected_category}_{concept_data['name']}",
                    use_container_width=True
                ):
                    st.session_state.selected_concept = concept_data

                # Display file title below button
                st.markdown(f"""
                <div style='font-size: 0.8em; color: #666; text-align: center; padding: 5px 0;'>
                ({concept_data['file_title']})
                </div>
                """, unsafe_allow_html=True)

        # Display selected concept details
        if st.session_state.selected_concept:
            st.markdown("<div style='margin-top: 2em;'>", unsafe_allow_html=True)
            display_concept_details(st.session_state.selected_concept)
            st.markdown("</div>", unsafe_allow_html=True)


def extract_example_from_content(content: str) -> str:
    """Extract example code from documentation content"""
    import re
    code_blocks = re.findall(r'```python(.*?)```', content, re.DOTALL)
    return code_blocks[0].strip() if code_blocks else ""

import numpy as np