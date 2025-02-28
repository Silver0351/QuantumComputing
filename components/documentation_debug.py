import streamlit as st
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content
from utils.math_renderer import render_math_equation
from datetime import datetime
from typing import List, Tuple, Dict, Optional
import numpy as np
import scipy.linalg
import queue
import threading
import os

# Repository paths configuration
REPO_PATHS = {
    "quantum_states": {
        "code": "src/quantum/states.py",
        "docs": "docs/quantum_states/README.md"
    },
    "quantum_gates": {
        "code": "src/quantum/gates.py",
        "docs": "docs/quantum_gates/README.md"
    },
    "topology": {
        "code": "src/quantum/topology.py",
        "docs": "docs/topology/README.md"
    },
    "error_correction": {
        "code": "src/quantum/error_correction.py",
        "docs": "docs/error_correction/README.md"
    },
    "system_integration": {
        "code": "src/quantum/system_integration.py",
        "docs": "docs/system_integration/README.md"
    }
}

def load_readme_content(concept: str) -> str:
    """Load README content for a given concept"""
    try:
        if concept in REPO_PATHS:
            readme_path = REPO_PATHS[concept]["docs"]
            if os.path.exists(readme_path):
                with open(readme_path, 'r') as f:
                    return f.read()
    except Exception as e:
        st.error(f"Error loading README for {concept}: {str(e)}")
    return get_detailed_concept_explanation(concept)  # Fallback to built-in explanation

def load_implementation_code(concept: str) -> str:
    """Load implementation code for a given concept"""
    try:
        if concept in REPO_PATHS:
            code_path = REPO_PATHS[concept]["code"]
            if os.path.exists(code_path):
                with open(code_path, 'r') as f:
                    return f.read()
    except Exception as e:
        st.error(f"Error loading code for {concept}: {str(e)}")
    return get_implementation_details(concept)  # Fallback to built-in implementation

def display_readme(concept: str):
    """Display README content in a formatted way"""
    try:
        if concept in REPO_PATHS:
            readme_path = REPO_PATHS[concept]["docs"]
            if os.path.exists(readme_path):
                with open(readme_path, 'r') as f:
                    content = f.read()
                    st.markdown(content)
            else:
                st.warning(f"README file not found for {concept}")
                st.markdown(get_concept_deep_dive(concept))  # Fallback to built-in content
    except Exception as e:
        st.error(f"Error displaying README: {str(e)}")
        st.markdown(get_concept_deep_dive(concept))  # Fallback to built-in content

def debug_documentation_viewer():
    """Debug viewer for documentation with enhanced concept explanations"""
    st.header("Quantum Computing Concepts Explorer")
    st.write("Explore the fundamental concepts powering our quantum architecture.")

    # Initialize session state for tracking open concept
    if 'current_concept' not in st.session_state:
        st.session_state.current_concept = None

    # Create concept filter
    concept_list = list(REPO_PATHS.keys())

    for concept in concept_list:
        # Create unique button key
        button_key = f"concept_{concept}"

        # Button to toggle concept visibility
        if st.button(f"🔍 {concept.title().replace('_', ' ')}", key=button_key):
            if st.session_state.current_concept == button_key:
                st.session_state.current_concept = None
            else:
                st.session_state.current_concept = button_key

        # Show content if this concept is selected
        if st.session_state.current_concept == button_key:
            st.markdown("---")

            # Repository Links
            st.markdown("### 📚 Repository References")
            if concept in REPO_PATHS:
                code_path = REPO_PATHS[concept]["code"]
                docs_path = REPO_PATHS[concept]["docs"]

                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📖 View Documentation", key=f"docs_{concept}"):
                        display_readme(concept)
                with col2:
                    if st.button("💻 View Implementation", key=f"code_{concept}"):
                        code_content = load_implementation_code(concept)
                        st.code(code_content, language="python")

            # Implementation code in expander
            with st.expander("🔍 View Implementation Details", expanded=False):
                code_content = load_implementation_code(concept)
                st.code(code_content, language="python")

            # Concept documentation from README
            readme_content = load_readme_content(concept)
            st.markdown(readme_content)

            # Architectural integration
            st.markdown("### 🏗️ Integration in Our Architecture")
            st.markdown(get_architectural_integration(concept))

            # Mathematical framework in expandable section
            with st.expander("📐 Mathematical Framework", expanded=False):
                equations = get_mathematical_framework(concept)
                for eq, description in equations:
                    st.write(f"**{description}:**")
                    render_math_equation(eq)

            st.markdown("---")

    # Display concept status checklist
    if st.checkbox("Show Development Status"):
        print_concept_status()

CONCEPT_CHECKLIST = {
    "quantum_states": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "architecture_integration": True,
            "mathematical": True,
            "formatting": True
        }
    },
    "quantum_gates": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "architecture_integration": True,
            "mathematical": True,
            "formatting": True
        }
    },
    "topology": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "architecture_integration": True,
            "mathematical": True,
            "formatting": True
        }
    },
    "error_correction": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "architecture_integration": False,
            "mathematical": True,
            "formatting": True
        }
    },
    "system_integration": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "architecture_integration": False,
            "mathematical": True,
            "formatting": True
        }
    }
}

def get_concept_deep_dive(concept: str) -> str:
    """Provide comprehensive deep dive into each concept"""
    deep_dives = {
        "quantum_states": """
        ### Quantum States in Our System 🌊

        Quantum states form the fundamental building blocks of our quantum computing platform, 
        enabling powerful computational capabilities through quantum superposition and entanglement.

        #### Core Implementation Aspects
        1. **State Representation**
           - Custom implementation of pure and mixed quantum states
           - Efficient state vector manipulation
           - Advanced density matrix operations
           - Real-time Bloch sphere visualization

        2. **State Evolution**
           - Coherent quantum operations
           - Time-dependent Hamiltonian evolution
           - Customizable gate sequences
           - Error-resistant state preparation

        3. **Measurement Framework**
           - Quantum non-demolition measurements
           - State tomography protocols
           - Real-time state verification
           - Error detection mechanisms

        #### System Integration Features
        - Direct interface with quantum memory units
        - Real-time state monitoring and visualization
        - Automated error correction triggers
        - Quantum-classical state conversion protocols
        """,

        "quantum_gates": """
        ### Quantum Gates in Our Architecture 🎛️

        Our quantum gate implementation provides a comprehensive set of operations
        for quantum state manipulation and algorithm execution.

        #### Key Components
        1. **Universal Gate Set**
           - Complete single-qubit operation library
           - Optimized two-qubit interactions
           - Custom multi-qubit gates
           - Automated gate decomposition

        2. **Control Systems**
           - Precise timing control
           - Dynamic phase correction
           - Real-time gate calibration 
           - Error-compensated operations

        3. **Gate Optimization**
           - Quantum compiler integration
           - Gate sequence optimization
           - Parallel operation scheduling
           - Hardware-specific adaptations
        """,

        "topology": """
        ### Topological Protection Mechanisms 🛡️

        Our topological quantum architecture provides robust protection against
        decoherence and errors through geometric phase properties.

        #### Protection Features
        1. **Topological Encoding**
           - Surface code implementation
           - Majorana zero mode utilization
           - Edge state protection
           - Non-local information storage

        2. **Error Resilience**
           - Geometric phase stability
           - Protected gate operations
           - Robust state maintenance
           - Environmental noise isolation

        3. **System Verification**
           - Topological invariant monitoring
           - Braiding operation validation
           - State fidelity tracking
           - Real-time error detection
        """,

        "error_correction": """
        ### Quantum Error Correction Framework 🔧

        Our error correction system provides comprehensive protection against
        quantum errors while maintaining system performance.

        #### Implementation Features
        1. **Error Detection**
           - Continuous syndrome measurement
           - Real-time error tracking
           - Multi-qubit correlation analysis
           - Environmental noise monitoring

        2. **Correction Protocols**
           - Surface code implementation
           - Automated error recovery
           - Stabilizer measurement optimization
           - Fault-tolerant operations

        3. **Performance Optimization**
           - Resource overhead reduction
           - Parallel syndrome processing
           - Dynamic correction adaptation
           - Error threshold optimization
        """,

        "system_integration": """
        ### System Integration Architecture 🔄

        Our system integration layer provides seamless connection between
        quantum and classical components of the architecture.

        #### Integration Features
        1. **Interface Layer**
           - Quantum-classical communication
           - State preparation protocols
           - Measurement processing
           - Resource management

        2. **Control Systems**
           - Real-time feedback loops
           - Dynamic calibration
           - Error tracking
           - Performance monitoring

        3. **Development Tools**
           - Interactive debugging
           - State visualization
           - Performance profiling
           - System diagnostics
        """
    }
    return deep_dives.get(concept, "Concept details not available.")

def get_architectural_integration(concept: str) -> str:
    """Explain how each concept integrates into our architecture"""
    integrations = {
        "quantum_states": """
        In our architecture, quantum states serve as the fundamental data units:

        1. **Storage Layer**
           - Quantum memory modules
           - State preservation systems
           - Coherence protection mechanisms

        2. **Processing Layer**
           - State manipulation protocols
           - Quantum algorithm execution
           - Error detection interfaces

        3. **Interface Layer**
           - Classical-quantum conversion
           - Measurement feedback systems
           - State visualization tools
        """,

        "quantum_gates": """
        Our gate implementation forms the core processing unit:

        1. **Execution Layer**
           - Gate scheduling system
           - Operation optimization
           - Parallel execution handling

        2. **Control Layer**
           - Pulse generation
           - Timing synchronization
           - Error compensation

        3. **Verification Layer**
           - Gate fidelity monitoring
           - Process tomography
           - Performance metrics
        """,

        "topology": """
        Topological protection is integrated throughout our system:

        1. **Hardware Layer**
           - Physical qubit layout
           - Protection circuits
           - Noise isolation systems

        2. **Control Layer**
           - Braiding operations
           - State verification
           - Error detection

        3. **Logic Layer**
           - Protected memory
           - Fault-tolerant gates
           - Error correction
        """,

        "error_correction": """
        Error correction is implemented across multiple system layers:

        1. **Detection Layer**
           - Syndrome measurement
           - Error tracking
           - State verification

        2. **Correction Layer**
           - Recovery operations
           - State restoration
           - Performance optimization

        3. **Monitoring Layer**
           - Error rate tracking
           - System performance
           - Resource utilization
        """,

        "system_integration": """
        System integration connects all architectural components:

        1. **Hardware Interface**
           - Device control
           - Signal processing
           - Resource management

        2. **Software Stack**
           - Control systems
           - User interface
           - Development tools

        3. **Monitoring System**
           - Performance tracking
           - Error detection
           - Resource optimization
        """
    }
    return integrations.get(concept, "Integration details not available.")


def get_detailed_concept_explanation(concept: str) -> str:
    """Provide comprehensive explanations from readme files"""
    explanations = {
        "quantum_states": """
        ### Quantum States and Superposition 🌊

        A foundational concept in quantum computing that enables the revolutionary power of quantum algorithms:

        1. **State Representation & Mathematics** 📊
           - **Pure States**
             * Superposition state: |ψ⟩ = α|0⟩ + β|1⟩
             * Complex amplitudes with |α|² + |β|² = 1
             * Phase relationships and interference effects
           - **Mixed States**
             * Density matrix: ρ = Σᵢ pᵢ|ψᵢ⟩⟨ψᵢ|
             * Statistical mixtures of pure states
             * Decoherence and environmental effects
           - **Geometric Visualization**
             * Bloch sphere representation
             * Quantum gates as rotations
             * State tomography techniques

        2. **Key Quantum Properties** 🔄
           - **Superposition**
             * Simultaneous existence in multiple states
             * Quantum parallelism foundation
             * Exponential state space scaling
           - **Phase Relationships**
             * Complex amplitude interference
             * Quantum phase kickback effects
             * Geometric phase accumulation
           - **Entanglement**
             * Non-local quantum correlations
             * Resource for quantum teleportation
             * Essential for error correction
           - **Measurement**
             * Probabilistic collapse mechanics
             * Born rule probability distribution
             * Weak measurement techniques

        3. **Physical Implementation** 🔬
           - **State Preparation**
             * Initialization protocols
             * Cooling and reset procedures
             * Fidelity verification methods
           - **Manipulation Techniques**
             * Coherent control methods
             * Pulse sequence optimization
             * Dynamic decoupling schemes
           - **Measurement Systems**
             * Quantum non-demolition (QND)
             * Continuous weak measurements
             * State tomography protocols

        4. **Applications & Algorithms** 💻
           - **Quantum Computing**
             * Algorithm initialization
             * Quantum Fourier transform
             * Amplitude amplification
           - **Quantum Communication**
             * State teleportation
             * Dense coding protocols
             * Key distribution schemes
           - **Quantum Sensing**
             * Enhanced measurement precision
             * Quantum metrology
             * Noise spectroscopy
        """,

        "quantum_gates": """
        ### Quantum Gates and Operations 🎛️

        The fundamental building blocks for quantum computation:

        1. **Universal Gate Set** 🔧
           - **Single-Qubit Gates**
             * Hadamard (H): Superposition creation
             * Phase (S, T): Phase manipulation
             * Pauli (X,Y,Z): State flips and rotations
           - **Two-Qubit Gates**
             * CNOT: Entanglement generation
             * SWAP: State exchange
             * Controlled-Phase: Phase entanglement
           - **Multi-Qubit Gates**
             * Toffoli: Universal classical computation
             * Fredkin: Reversible computation
             * Custom composite gates

        2. **Gate Properties** ⚙️
           - **Mathematical Structure**
             * Unitary evolution
             * Reversible operations
             * Quantum circuits composition
           - **Error Characteristics**
             * Gate fidelity metrics
             * Error rates and types
             * Coherence time limitations
           - **Implementation Constraints**
             * Physical connectivity
             * Gate time requirements
             * Control precision needs

        3. **Advanced Operations** 🎯
           - **Quantum Control**
             * Pulse shaping techniques
             * Optimal control theory
             * Dynamical decoupling
           - **Error Mitigation**
             * Composite pulse sequences
             * Dynamical decoupling
             * Gate calibration methods
           - **Gate Verification**
             * Process tomography
             * Randomized benchmarking
             * Cross-entropy benchmarking

        4. **Applications & Protocols** 📱
           - **Algorithm Implementation**
             * Circuit decomposition
             * Gate sequence optimization
             * Resource estimation
           - **Error Correction**
             * Stabilizer operations
             * Syndrome measurements
             * Recovery procedures
           - **Quantum Simulation**
             * Hamiltonian evolution
             * Adiabatic processes
             * Digital quantum simulation
        """,

        "topology": """
        ### Topological Quantum Computing 🌀

        Protected quantum computation through geometric and topological properties:

        1. **Topological Protection** 🛡️
           - **Fundamental Concepts**
             * Non-local information encoding
             * Geometric phase invariants
             * Topological order
           - **Physical Systems**
             * Anyonic excitations
             * Majorana zero modes
             * Edge states
           - **Protection Mechanisms**
             * Gap protection
             * Symmetry protection
             * Topological invariants

        2. **Implementation Architecture** 🏗️
           - **Hardware Platforms**
             * Superconducting systems
             * Fractional quantum Hall states
             * Topological insulators
           - **Control Systems**
             * Braiding operations
             * Measurement protocols
             * Error detection
           - **Integration Methods**
             * Hybrid quantum systems
             * Classical control interface
             * Readout mechanisms

        3. **Error Resilience** 🔐
           - **Protection Features**
             * Non-local encoding
             * Decoherence resistance
             * Error suppression
           - **Verification Methods**
             * State validation
             * Process certification
             * System calibration
           - **Recovery Procedures**
             * Error correction
             * State restoration
             * System reinitialization

        4. **Advanced Applications** 🚀
           - **Quantum Computing**
             * Universal computation
             * Fault-tolerant operations
             * Scalable architectures
           - **Quantum Memory**
             * Protected storage
             * Long coherence times
             * Information retrieval
           - **Quantum Simulation**
             * Many-body systems
             * Topological phases
             * Dynamic evolution
        """,

        "error_correction": """
        ### Quantum Error Correction 🔧

        Essential techniques for maintaining quantum information integrity:

        1. **Error Types & Sources** 🔍
           - **Quantum Errors**
             * Bit flips (X errors)
             * Phase flips (Z errors)
             * Combined errors (Y errors)
           - **Environmental Effects**
             * Decoherence
             * Thermal noise
             * Control imperfections
           - **System-Specific Issues**
             * Cross-talk
             * Leakage
             * Measurement errors

        2. **Correction Codes** 📚
           - **Stabilizer Codes**
             * Surface codes
             * Color codes
             * Bacon-Shor codes
           - **Concatenated Codes**
             * Recursive protection
             * Code concatenation
             * Threshold theorems
           - **Topological Codes**
             * Lattice structures
             * Boundary conditions
             * Logical operations

        3. **Implementation Methods** ⚡
           - **Syndrome Measurement**
             * Ancilla qubits
             * Parity checks
             * Error tracking
           - **Recovery Operations**
             * Correction protocols
             * Feedback control
             * State restoration
           - **Verification**
             * Syndrome validation
             * Success metrics
             * Performance analysis

        4. **Advanced Techniques** 🎯
           - **Fault Tolerance**
             * Error thresholds
             * Logical gates
             * Resource overhead
           - **Dynamic Correction**
             * Real-time feedback
             * Adaptive protocols
             * Continuous monitoring
           - **Optimization**
             * Resource efficiency
             * Code selection
             * Implementation tradeoffs
        """,

        "system_integration": """
        ### Quantum-Classical System Integration 🔄

        Bridging quantum and classical computing domains:

        1. **Architecture Design** 🏗️
           - **Interface Layers**
             * Control systems
             * Data flow management
             * Signal processing
           - **Communication Protocols**
             * Quantum-classical conversion
             * Data synchronization
             * Error handling
           - **System Components**
             * Hardware abstraction
             * Software stack
             * Resource management

        2. **Control Systems** 🎮
           - **Real-time Control**
             * Feedback loops
             * State monitoring
             * Error correction
           - **Calibration**
             * System characterization
             * Parameter optimization
             * Performance tuning
           - **Automation**
             * Workflow management
             * Task scheduling
             * Resource allocation

        3. **Performance Optimization** 📈
           - **Resource Management**
             * Memory allocation
             * Processing distribution
             * I/O handling
           - **Execution Efficiency**
             * Pipeline optimization
             * Latency reduction
             * Throughput maximization
           - **Error Mitigation**
             * Noise reduction
             * Error correction
             * Stability enhancement

        4. **Development Tools** 🛠️
           - **Debugging Interface**
             * Error tracking
             * State visualization
             * Performance profiling
           - **Analysis Tools**
             * System diagnostics
             * Performance metrics
             * Quality assessment
           - **Documentation**
             * System specifications
             * API documentation
             * Usage guidelines
        """
    }
    return explanations.get(concept, "Detailed explanation not available for this concept.")

def get_implementation_details(concept: str) -> str:
    """Generate detailed implementation information with code examples"""
    implementations = {
        "quantum_states": '''
        ```python
        class QuantumState:
            def __init__(self, alpha: complex, beta: complex):
                self.alpha = alpha  # Amplitude for |0⟩
                self.beta = beta   # Amplitude for |1⟩
                self.normalize()

            def normalize(self):
                """Ensure state normalization."""
                norm = np.sqrt(abs(self.alpha)**2 + abs(self.beta)**2)
                self.alpha /= norm
                self.beta /= norm

            def evolve(self, hamiltonian: np.ndarray, time: float):
                """Time evolution under given Hamiltonian."""
                U = scipy.linalg.expm(-1j * hamiltonian * time)
                state_vector = np.array([self.alpha, self.beta])
                evolved = U @ state_vector
                self.alpha, self.beta = evolved
                self.normalize()

            def measure(self) -> int:
                """Perform measurement in computational basis."""
                prob_0 = abs(self.alpha)**2
                return 0 if np.random.random() < prob_0 else 1

            def get_bloch_vector(self) -> np.ndarray:
                """Convert to Bloch sphere representation."""
                x = 2 * np.real(self.alpha * np.conj(self.beta))
                y = 2 * np.imag(self.alpha * np.conj(self.beta))
                z = abs(self.alpha)**2 - abs(self.beta)**2
                return np.array([x, y, z])
        ```
        ''',
        "quantum_gates": '''
        ```python
        class QuantumGates:
            def __init__(self):
                """Initialize quantum gates implementation."""
                pass

            @staticmethod
            def hadamard() -> np.ndarray:
                """Create Hadamard gate matrix."""
                return np.array([[1, 1], [1, -1]]) / np.sqrt(2)

            @staticmethod
            def pauli_x() -> np.ndarray:
                """Create Pauli-X (NOT) gate matrix."""
                return np.array([[0, 1], [1, 0]])

            @staticmethod
            def pauli_y() -> np.ndarray:
                """Create Pauli-Y gate matrix."""
                return np.array([[0, -1j], [1j, 0]])

            @staticmethod
            def pauli_z() -> np.ndarray:
                """Create Pauli-Z gate matrix."""
                return np.array([[1, 0], [0, -1]])

            @staticmethod
            def phase(phi: float) -> np.ndarray:
                """Create phase rotation gate matrix."""
                return np.array([[1, 0], [0, np.exp(1j * phi)]])
        ```
        ''',
        "topology": '''
        ```python
        class TopologicalQubit:
            def __init__(self, size: int = 4):
                """Initialize topological qubit with given lattice size."""
                self.size = size
                self.lattice = np.zeros((size, size), dtype=int)
                self.stabilizers = self._initialize_stabilizers()

            def _initialize_stabilizers(self) -> List[Tuple[int, int, str]]:
                """Initialize stabilizer operators."""
                stabilizers = []
                for i in range(self.size-1):
                    for j in range(self.size-1):
                        stabilizers.append((i, j, 'plaquette'))
                        stabilizers.append((i, j, 'vertex'))
                return stabilizers

            def measure_stabilizer(self, pos: Tuple[int, int], type: str) -> int:
                """Measure a stabilizer operator."""
                i, j = pos
                if type == 'plaquette':
                    return (self.lattice[i,j] + self.lattice[i+1,j] + 
                           self.lattice[i,j+1] + self.lattice[i+1,j+1]) % 2
                else:  # vertex
                    return (self.lattice[i,j] ^ self.lattice[i+1,j] ^ 
                           self.lattice[i,j+1] ^ self.lattice[i+1,j+1])
        ```
        ''',
        "error_correction": '''
        ```python
        class ErrorCorrection:
            def __init__(self, code_type: str = "surface"):
                """Initialize error correction with specified code type."""
                self.code_type = code_type
                self.stabilizers = self._initialize_stabilizers()

            def measure_syndrome(self, state: np.ndarray) -> Dict[str, float]:
                """Perform syndrome measurements."""
                results = {}
                for stabilizer in self.stabilizers:
                    results[str(stabilizer)] = self._measure_stabilizer(
                        state, stabilizer
                    )
                return results

            def correct_errors(self, state: np.ndarray, 
                                 syndrome: Dict[str, float]) -> np.ndarray:
                """Apply error correction based on syndrome."""
                correction = self._determine_correction(syndrome)
                return self._apply_correction(state, correction)
        ```
        ''',
        "system_integration": '''
        ```python
        class QuantumClassicalInterface:
            def __init__(self):
                """Initialize quantum-classical interface."""
                self.control_queue = queue.Queue()
                self.result_queue = queue.Queue()
                self.running = False
                self.control_thread = None

            def start_control_system(self):
                """Start the control system thread."""
                self.running = True
                self.control_thread = threading.Thread(
                    target=self._control_loop
                )
                self.control_thread.start()

            def submit_operation(self, operation: Dict) -> None:
                """Submit operation to control system."""
                self.control_queue.put(operation)

            def get_result(self, timeout: float = 1.0) -> Optional[Dict]:
                """Get result of operation."""
                try:
                    return self.result_queue.get(timeout=timeout)
                except queue.Empty:
                    return None
        ```
        '''
    }
    return implementations.get(concept, "Implementation details not available.")

def get_mathematical_framework(concept: str) -> List[Tuple[str, str]]:
    """Generate relevant mathematical equations and descriptions"""
    frameworks = {
        "quantum_states": [
            (r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle", 
             "Quantum State"),
            (r"\rho = \sum_i p_i|\psi_i\rangle\langle\psi_i|", 
             "Density Matrix"),
            (r"U|\psi\rangle = e^{-iHt/\hbar}|\psi\rangle", 
             "Time Evolution"),
            (r"P(0) = |\langle 0|\psi\rangle|^2 = |\alpha|^2",
             "Measurement Probability"),
            (r"\vec{r} = (2\Re(\alpha\beta^*), 2\Im(\alpha\beta^*), |\alpha|^2-|\beta|^2)",
             "Bloch Vector"),
            (r"\rho = \frac{1}{2}(I + \vec{r}\cdot\vec{\sigma})",
             "Density Matrix in Bloch Form")
        ],
        "quantum_gates": [
            (r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}", 
             "Hadamard Gate"),
            (r"X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}", 
             "Pauli-X Gate"),
            (r"Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}", 
             "Pauli-Y Gate"),
            (r"Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}", 
             "Pauli-Z Gate"),
            (r"R_\phi = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\phi} \end{pmatrix}", 
             "Phase Gate"),
            (r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}", 
             "CNOT Gate"),
            (r"U(\theta,\phi,\lambda) = \begin{pmatrix} \cos(\theta/2) & -e^{i\lambda}\sin(\theta/2) \\ e^{i\phi}\sin(\theta/2) & e^{i(\phi+\lambda)}\cos(\theta/2) \end{pmatrix}",
             "Universal Single-Qubit Gate"),
            (r"U_1(\lambda) = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\lambda} \end{pmatrix}",
             "U1 Gate"),
            (r"U_2(\phi,\lambda) = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & -e^{i\lambda} \\ e^{i\phi} & e^{i(\phi+\lambda)} \end{pmatrix}",
             "U2 Gate"),
            (r"U_3(\theta,\phi,\lambda) = \begin{pmatrix} \cos(\theta/2) & -e^{i\lambda}\sin(\theta/2) \\ e^{i\phi}\sin(\theta/2) & e^{i(\phi+\lambda)}\cos(\theta/2) \end{pmatrix}",
             "U3 Gate")
        ],
        "topology": [
            (r"H = -\sum_{i,j} Z_i Z_j - \sum_i X_i", 
             "Toric Code Hamiltonian"),
            (r"A_v = \prod_{i \in v} X_i", 
             "Vertex Operator"),
            (r"B_p = \prod_{i \in p} Z_i", 
             "Plaquette Operator"),
            (r"\gamma = e^{i\pi/4}", 
             "Braiding Phase"),
            (r"W_L = \prod_{i \in L} X_i", 
             "Logical Wilson Loop"),
            (r"M_L = \prod_{i \in L'} Z_i", 
             "Logical 't Hooft Loop")
        ],
        "error_correction": [
            (r"S_i = \prod_{j \in \partial i} \sigma^x_j \prod_{k \in i} \sigma^z_k", 
             "Surface Code Stabilizer"),
            (r"|\psi_L\rangle = \alpha|000\rangle + \beta|111\rangle", 
             "Three-Qubit Code"),
            (r"F = \sqrt{\langle\psi|U^\dagger U|\psi\rangle}", 
             "Gate Fidelity"),
            (r"E = \sum_k E_k\rho E_k^\dagger",
             "Error Channel"),
            (r"P_c = 1 - \sum_k |\langle\psi|E_k|\psi\rangle|^2",
             "Error Detection Probability")
        ],
        "system_integration":[
            (r"C = \sum_{i=1}^N c_i \hat{H}_i", 
             "System Hamiltonian"),
            (r"\dot{\rho} = -i[\hat{H}, \rho]", 
             "von Neumann Equation"),
            (r"H_{\text{int}} = g(a^\dagger\sigma^- + a\sigma^+)",
             "Interaction Hamiltonian"),
            (r"\mathcal{L}[\rho] = -\frac{i}{\hbar}[H,\rho] + \sum_k \gamma_k\mathcal{D}[L_k]\rho",
             "Master Equation")
        ]
    }
    return frameworks.get(concept, [("No equations available", "No mathematical framework found")])

def print_concept_status():
    """Generate a status report of concept completion"""
    total = len(CONCEPT_CHECKLIST)
    completed = sum(1 for c in CONCEPT_CHECKLIST.values() 
                   if all(c["sections"].values()))

    st.write("### Development Status")
    st.progress(completed / total)
    st.write(f"**Overall Progress:** {completed}/{total} concepts fully completed")

    for concept, details in CONCEPT_CHECKLIST.items():
        sections = details["sections"]
        complete = all(sections.values())
        icon = "✅" if complete else "🔄"

        st.markdown(f"\n{icon} **{concept.replace('_', ' ').title()}**")
        for section, done in sections.items():
            status = "✓" if done else "×"
            st.markdown(f"  - {section.title()}: {status}")

        if not complete:
            remaining = [s.title() for s, d in sections.items() if not d]
            st.markdown(f"  *Remaining work: {', '.join(remaining)}*")

if __name__ == "__main__":
    debug_documentation_viewer()