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
        "quantum_gates": """
        ```python
        import numpy as np
        from typing import List, Union, Optional

        class QuantumGates:
            """Implementation of quantum gates and operations."""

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

            @staticmethod
            def cnot() -> np.ndarray:
                """Create CNOT (Controlled-NOT) gate matrix."""
                return np.array([[1,0,0,0], [0,1,0,0], 
                               [0,0,0,1], [0,0,1,0]])

            @staticmethod
            def toffoli() -> np.ndarray:
                """Create Toffoli (CCNOT) gate matrix."""
                matrix = np.eye(8)
                matrix[6:8, 6:8] = np.array([[0, 1], [1, 0]])
                return matrix

            def compose_gates(self, gates: List[np.ndarray]) -> np.ndarray:
                """Compose multiple quantum gates."""
                result = gates[0]
                for gate in gates[1:]:
                    result = np.dot(gate, result)
                return result

            def apply_gate(self, state: np.ndarray, 
                         gate: np.ndarray) -> np.ndarray:
                """Apply quantum gate to state vector."""
                return np.dot(gate, state)

            def measure_state(self, state: np.ndarray, 
                            shots: int = 1000) -> dict:
                """Perform measurement in computational basis."""
                probabilities = np.abs(state) ** 2
                measurements = np.random.choice(
                    range(len(state)), 
                    size=shots, 
                    p=probabilities
                )
                counts = {
                    format(i, f'0{int(np.log2(len(state)))}'+'b'): 0 
                    for i in range(len(state))
                }
                for m in measurements:
                    counts[format(m, f'0{int(np.log2(len(state)))}'+'b')] += 1
                return counts

        # Usage Example:
        gates = QuantumGates()

        # Create superposition with Hadamard
        initial_state = np.array([1, 0])  # |0⟩ state
        h_gate = gates.hadamard()
        superposition = gates.apply_gate(initial_state, h_gate)

        # Apply phase rotation
        phase_gate = gates.phase(np.pi/4)
        rotated_state = gates.apply_gate(superposition, phase_gate)

        # Measure results
        measurements = gates.measure_state(rotated_state, shots=1000)
        ```
        """,

        "topology": """
        ```python
        import numpy as np
        from typing import List, Tuple, Optional

        class TopologicalQubit:
            """Implementation of a topologically protected qubit."""

            def __init__(self, size: int = 4):
                self.size = size
                self.lattice = np.zeros((size, size), dtype=int)
                self.stabilizers = self._initialize_stabilizers()

            def _initialize_stabilizers(self) -> List[Tuple[int, int, str]]:
                """Initialize stabilizer operators."""
                stabilizers = []
                for i in range(self.size-1):
                    for j in range(self.size-1):
                        # Plaquette operators
                        stabilizers.append((i, j, 'plaquette'))
                        # Vertex operators
                        stabilizers.append((i, j, 'vertex'))
                return stabilizers

            def measure_stabilizer(self, pos: Tuple[int, int], 
                                 type: str) -> int:
                """Measure a stabilizer operator."""
                i, j = pos
                if type == 'plaquette':
                    # Measure Z-type stabilizer
                    return (self.lattice[i,j] + self.lattice[i+1,j] + 
                           self.lattice[i,j+1] + self.lattice[i+1,j+1]) % 2
                else:  # vertex
                    # Measure X-type stabilizer
                    return (self.lattice[i,j] ^ self.lattice[i+1,j] ^ 
                           self.lattice[i,j+1] ^ self.lattice[i+1,j+1])

            def apply_logical_x(self):
                """Apply logical X operation."""
                for i in range(self.size):
                    self.lattice[i,0] = (self.lattice[i,0] + 1) % 2

            def apply_logical_z(self):
                """Apply logical Z operation."""
                for i in range(self.size):
                    self.lattice[0,i] = (self.lattice[0,i] + 1) % 2

            def measure_syndrome(self) -> List[Tuple[int, int, int]]:
                """Measure all stabilizers to detect errors."""
                syndrome = []
                for i, j, type in self.stabilizers:
                    result = self.measure_stabilizer((i,j), type)
                    if result == 1:  # Non-trivial syndrome
                        syndrome.append((i, j, type))
                return syndrome

            def correct_errors(self, syndrome: List[Tuple[int, int, int]]):
                """Apply error correction based on syndrome."""
                for i, j, type in syndrome:
                    if type == 'plaquette':
                        # Apply X correction
                        self.lattice[i,j] = (self.lattice[i,j] + 1) % 2
                    else:  # vertex
                        # Apply Z correction
                        self.lattice[i,j] ^= 1

        # Usage Example:
        topo_qubit = TopologicalQubit(size=4)

        # Measure initial syndrome
        initial_syndrome = topo_qubit.measure_syndrome()

        # Apply logical operation
        topo_qubit.apply_logical_x()

        # Measure syndrome after operation
        final_syndrome = topo_qubit.measure_syndrome()

        # Correct any detected errors
        topo_qubit.correct_errors(final_syndrome)
        ```
        """,

        "system_integration": """
        ```python
        import numpy as np
        from typing import Dict, List, Optional
        import threading
        import queue
        import time

        class QuantumClassicalInterface:
            """Interface between quantum and classical systems."""

            def __init__(self):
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

            def stop_control_system(self):
                """Stop the control system thread."""
                self.running = False
                if self.control_thread:
                    self.control_thread.join()

            def _control_loop(self):
                """Main control loop."""
                while self.running:
                    try:
                        # Get next control operation
                        operation = self.control_queue.get(timeout=0.1)

                        # Process operation
                        result = self._process_operation(operation)

                        # Store result
                        self.result_queue.put(result)
                    except queue.Empty:
                        continue

            def _process_operation(self, 
                                operation: Dict) -> Dict:
                """Process a quantum operation."""
                op_type = operation['type']
                if op_type == 'measure':
                    return self._perform_measurement(
                        operation['qubits']
                    )
                elif op_type == 'gate':
                    return self._apply_gate(
                        operation['gate'],
                        operation['qubits']
                    )
                return {'error': 'Unknown operation'}

            def submit_operation(self, 
                               operation: Dict) -> None:
                """Submit operation to control system."""
                self.control_queue.put(operation)

            def get_result(self, 
                          timeout: float = 1.0) -> Optional[Dict]:
                """Get result of operation."""
                try:
                    return self.result_queue.get(timeout=timeout)
                except queue.Empty:
                    return None

            def _perform_measurement(self, 
                                  qubits: List[int]) -> Dict:
                """Perform measurement on specified qubits."""
                # Simulation of measurement
                results = {}
                for qubit in qubits:
                    results[qubit] = np.random.randint(2)
                return {
                    'type': 'measurement',
                    'results': results
                }

            def _apply_gate(self, 
                          gate: str, 
                          qubits: List[int]) -> Dict:
                """Apply quantum gate to specified qubits."""
                # Simulation of gate application
                return {
                    'type': 'gate',
                    'gate': gate,
                    'qubits': qubits,
                    'status': 'success'
                }

        # Usage Example:
        interface = QuantumClassicalInterface()
        interface.start_control_system()

        # Submit measurement operation
        interface.submit_operation({
            'type': 'measure',
            'qubits': [0, 1, 2]
        })

        # Get measurement result
        result = interface.get_result()

        # Submit gate operation
        interface.submit_operation({
            'type': 'gate',
            'gate': 'H',
            'qubits': [0]
        })

        # Get gate result
        gate_result = interface.get_result()

        # Cleanup
        interface.stop_control_system()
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