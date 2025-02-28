import streamlit as st
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content
from utils.math_renderer import render_math_equation
from datetime import datetime
from typing import List, Tuple, Dict
import numpy as np
import scipy.linalg

CONCEPT_CHECKLIST = {
    "quantum_states": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "implementation": True,
            "mathematical": True,
            "formatting": True
        }
    },
    "quantum_gates": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "implementation": True, 
            "mathematical": False,    
            "formatting": True
        }
    },
    "topology": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "implementation": True, 
            "mathematical": False,    
            "formatting": True
        }
    },
    "error_correction": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "implementation": True,
            "mathematical": True,
            "formatting": True
        }
    },
    "system_integration": {
        "status": "completed",
        "sections": {
            "theoretical": True,
            "implementation": True, 
            "mathematical": True,
            "formatting": True
        }
    }
}

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results with enhanced concept explanations
    """
    st.header("Documentation Analysis Debug View")

    # Initialize session state for tracking open concept
    if 'current_concept' not in st.session_state:
        st.session_state.current_concept = None

    # Add debug log container
    if 'debug_logs' not in st.session_state:
        st.session_state.debug_logs = []

    def add_debug_log(message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.debug_logs.append(f"[{timestamp}] {message}")
        if len(st.session_state.debug_logs) > 100:
            st.session_state.debug_logs = st.session_state.debug_logs[-100:]

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation and code..."):
            # Initialize and populate database
            doc_db = populate_database()
            all_docs = doc_db.get_all_documents()
            documents = [doc for doc in all_docs if not doc.is_code]

            # Filter options
            concept_filter = st.multiselect(
                "Filter by concepts",
                ["quantum_states", "quantum_gates", "topology", 
                 "error_correction", "system_integration"]
            )

            # Filter documents based on selection
            filtered_docs = sorted([
                doc for doc in documents 
                if not concept_filter or 
                any(concept in doc.concepts for concept in concept_filter)
            ], key=lambda x: x.title)

            st.write(f"### Found {len(filtered_docs)} Documents")

            # Display documents with enhanced explanations
            for doc in filtered_docs:
                with st.expander(f"📄 {doc.title}", expanded=False):
                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Documentation")
                        # Concept list with detailed explanations
                        st.write("### Concepts Found")
                        for concept, terms in doc.concepts.items():
                            # Create unique key for each concept button
                            button_key = f"{doc.title}_{concept}"

                            # Button to toggle concept visibility
                            if st.button(f"🔍 {concept.title()}", key=button_key):
                                # Toggle concept visibility
                                if st.session_state.current_concept == button_key:
                                    st.session_state.current_concept = None
                                else:
                                    st.session_state.current_concept = button_key

                            # Show content if this concept is selected
                            if st.session_state.current_concept == button_key:
                                st.markdown("---")
                                st.write(f"**Key Terms:** {', '.join(terms)}")

                                # Display detailed concept explanation in a clean layout
                                explanation = get_detailed_concept_explanation(concept)
                                st.markdown(explanation)

                                # Display implementation details
                                st.markdown("### Implementation Details")
                                implementation = get_implementation_details(concept)
                                st.code(implementation, language="python")

                                # Display mathematical framework
                                st.markdown("### Mathematical Framework")
                                equations = get_mathematical_framework(concept)
                                for eq, description in equations:
                                    st.write(f"**{description}:**")
                                    render_math_equation(eq)

                                st.markdown("---")

                    with col2:
                        st.subheader("Code Implementation")
                        if doc.related_file:
                            try:
                                code_segment = doc_db.code_library.get_segment(doc.related_file)
                                if code_segment:
                                    st.code(code_segment.content, language="python")
                                else:
                                    st.warning(f"No matching code segment found for: {doc.related_file}")
                            except Exception as e:
                                st.error(f"Error loading code segment: {str(e)}")
                        else:
                            st.warning("No related code file found")

    # Display concept status checklist
    if st.checkbox("Show Concept Status"):
        print_concept_status()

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
        "quantum_states": """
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
        """,

        "quantum_gates": """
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
        """,

        "topology": """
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
        """,

        "error_correction": """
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
        """,

        "system_integration": """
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
        """
    }
    return implementations.get(concept, "Implementation details not available.")

def get_mathematical_framework(concept: str) -> List[Tuple[str, str]]:
    """Generate relevant mathematical equations and descriptions"""
    frameworks = {
        "quantum_states": [
            (r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle", 
             "Quantum State"),
            (r"\rho = \sum_i p_i|\psi_i\rangle\langle\psi_i|", 
             "Density Matrix")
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
             "Universal Single-Qubit Gate")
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
             "Gate Fidelity")
        ],
        "system_integration":[
            (r"C = \sum_{i=1}^N c_i \hat{H}_i", "System Hamiltonian"),
            (r"\dot{\rho} = -i[\hat{H}, \rho]", "von Neumann Equation")
        ]
    }
    return frameworks.get(concept, [("No equations available", "No mathematical framework found")])

def get_theoretical_background(title: str) -> str:
    """Generate theoretical background based on document title"""
    # Implementation would return theoretical background for the given title
    return f"Theoretical background for {title}"

def get_implementation_overview(title: str) -> str:
    """Generate implementation overview based on document title"""
    # Implementation would return implementation details for the given title
    return f"Implementation overview for {title}"

def print_concept_status():
    """Generate a status report of concept completion"""
    total = len(CONCEPT_CHECKLIST)
    completed = sum(1 for c in CONCEPT_CHECKLIST.values() 
                   if all(c["sections"].values()))

    st.write("### Concept Completion Status")
    st.progress(completed / total)
    st.write(f"**Overall Progress:** {completed}/{total} concepts fully completed")

    for concept, details in CONCEPT_CHECKLIST.items():
        sections = details["sections"]
        complete = all(sections.values())
        icon = "✅" if complete else "🔄"

        st.write(f"\n{icon} **{concept.replace('_', ' ').title()}**")
        for section, done in sections.items():
            status = "✓" if done else "×"
            st.write(f"  - {section.title()}: {status}")


if __name__ == "__main__":
    debug_documentation_viewer()