import streamlit as st
from utils.code_highlighter import highlight_code
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary
from utils.math_renderer import render_math_equation
from typing import Dict, List

def get_all_concepts() -> Dict[str, List[Dict]]:
    """Initialize all 68 concepts with placeholders where needed"""
    concepts = {
        'Quantum States': [
            {'name': 'Quantum Superposition', 'file_title': 'Quantum State Preparation'},
            {'name': 'Entanglement States', 'file_title': 'Entanglement Generator'},
            {'name': 'Wave Function Analysis', 'file_title': 'Wave Pattern Analysis'},
            {'name': 'State Vector Evolution', 'file_title': 'State Evolution'},
            {'name': 'Quantum Memory Storage', 'file_title': 'Quantum Memory'},
            {'name': 'Coherent State Management', 'file_title': 'Coherence Control'}
        ],
        'Quantum Gates': [
            {'name': 'Hadamard Operations', 'file_title': 'Hadamard Implementation'},
            {'name': 'CNOT Gate Systems', 'file_title': 'CNOT Operations'},
            {'name': 'Phase Gate Control', 'file_title': 'Phase Control'},
            {'name': 'Toffoli Gate Implementation', 'file_title': 'Toffoli Gate'},
            {'name': 'Custom Gate Design', 'file_title': 'Gate Designer'},
            {'name': 'Gate Sequence Optimizer', 'file_title': 'Sequence Optimization'}
        ],
        'Error Correction': [
            {'name': 'Surface Code Implementation', 'file_title': 'Surface Codes'},
            {'name': 'Stabilizer Measurements', 'file_title': 'Stabilizer System'},
            {'name': 'Error Detection Protocol', 'file_title': 'Error Detection'},
            {'name': 'Quantum Error Correction', 'file_title': 'QEC Implementation'},
            {'name': 'Fault Tolerance System', 'file_title': 'Fault Tolerance'},
            {'name': 'Error Mitigation Strategy', 'file_title': 'Error Mitigation'}
        ],
        'Topology': [
            {'name': 'Topological Protection', 'file_title': 'Topology Protection'},
            {'name': 'Manifold Mapping', 'file_title': 'Manifold Operations'},
            {'name': 'Braiding Operations', 'file_title': 'Braiding System'},
            {'name': 'Geometric Phase Control', 'file_title': 'Geometric Control'},
            {'name': 'Surface State Analysis', 'file_title': 'Surface Analysis'},
            {'name': 'Topological Encoding', 'file_title': 'Topology Encoder'}
        ],
        'System Integration': [
            {'name': 'Classical Interface', 'file_title': 'Classical Integration'},
            {'name': 'Hybrid Computing System', 'file_title': 'Hybrid Computer'},
            {'name': 'Measurement Interface', 'file_title': 'Measurement System'},
            {'name': 'Control System Integration', 'file_title': 'Control Interface'},
            {'name': 'Hardware Abstraction', 'file_title': 'Hardware Layer'}
        ],
        'Data Processing': [
            {'name': 'Quantum Data Compression', 'file_title': 'Data Compressor'},
            {'name': 'Pattern Recognition', 'file_title': 'Pattern Analyzer'},
            {'name': 'Signal Processing', 'file_title': 'Signal Processor'},
            {'name': 'Data Encoding System', 'file_title': 'Data Encoder'},
            {'name': 'Information Flow Control', 'file_title': 'Flow Controller'},
            {'name': 'Stream Processing Engine', 'file_title': 'Stream Processor'}
        ],
        'Network Architecture': [
            {'name': 'Quantum Network Protocol', 'file_title': 'Network Protocol'},
            {'name': 'Communication Channel', 'file_title': 'Channel System'},
            {'name': 'Routing Optimization', 'file_title': 'Route Optimizer'},
            {'name': 'Network Topology', 'file_title': 'Network Structure'},
            {'name': 'Distributed Processing', 'file_title': 'Distribution System'},
            {'name': 'Network Monitoring', 'file_title': 'Network Monitor'}
        ],
        'Security Protocols': [
            {'name': 'Encryption System', 'file_title': 'Quantum Encryption'},
            {'name': 'Key Distribution', 'file_title': 'Key Distributor'},
            {'name': 'Authentication Protocol', 'file_title': 'Auth System'},
            {'name': 'Secure Channel', 'file_title': 'Secure Communication'},
            {'name': 'Privacy Protection', 'file_title': 'Privacy Guard'},
            {'name': 'Security Monitoring', 'file_title': 'Security Monitor'}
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
            {'name': 'Custom Algorithm Design', 'file_title': 'Algorithm Designer'},
            {'name': 'Algorithm Analysis Tools', 'file_title': 'Algorithm Analyzer'}
        ],
        'Resource Management': [
            {'name': 'Resource Allocator', 'file_title': 'Resource System'},
            {'name': 'Memory Management', 'file_title': 'Memory Manager'},
            {'name': 'Process Scheduler', 'file_title': 'Scheduler'},
            {'name': 'Resource Monitor', 'file_title': 'Resource Monitor'},
            {'name': 'Optimization Controller', 'file_title': 'Resource Optimizer'}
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
            {'name': 'Hardware Monitor', 'file_title': 'Hardware Monitor'},
            {'name': 'Integration Framework', 'file_title': 'Integration System'}
        ]
    }

    # Initialize placeholder documentation
    for category in concepts:
        for concept in concepts[category]:
            concept.update({
                'doc': None,
                'code': None,
                'placeholder': True
            })

    return concepts

def display_concept_details(concept_data: Dict):
    """Display comprehensive information about a concept"""
    name = concept_data['name']
    file_title = concept_data['file_title']
    is_placeholder = concept_data.get('placeholder', False)

    # Create full-width container
    st.markdown(f"""
    <div style='padding: 1em; background-color: #f0f2f6; border-radius: 10px;'>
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

    # Create two columns for layout
    col1, col2 = st.columns([2, 1])

    with col1:
        # Theoretical Foundation
        st.markdown("### 📚 Theoretical Foundation")
        if concept_data.get('doc'):
            st.markdown(concept_data['doc'].content)
        else:
            st.markdown("Documentation not available yet.")

        # Mathematical Framework
        if concept_data.get('doc') and "equation" in concept_data['doc'].content.lower():
            st.markdown("### 🔢 Mathematical Framework")
            import re
            equations = re.findall(r'\$(.*?)\$', concept_data['doc'].content)
            for eq in equations:
                render_math_equation(eq)

    with col2:
        # Implementation Details
        if concept_data.get('code'):
            st.markdown("### 💻 Implementation")
            with st.expander("View Code Implementation", expanded=True):
                st.code(concept_data['code'].content, language="python")

            # Show related concepts
            if concept_data['code'].concepts:
                st.markdown("### 🔗 Related Concepts")
                for category, terms in concept_data['code'].concepts.items():
                    st.markdown(f"**{category.replace('_', ' ').title()}:**")
                    st.markdown("- " + "\n- ".join(terms))

def extract_example_from_content(content: str) -> str:
    """Extract example code from documentation content"""
    import re
    code_blocks = re.findall(r'```python(.*?)```', content, re.DOTALL)
    return code_blocks[0].strip() if code_blocks else ""

def render_implementation():
    # Initialize session state for selected concept
    if 'selected_concept' not in st.session_state:
        st.session_state.selected_concept = None
        st.session_state.selected_category = None

    st.markdown("""
    <h1 style='text-align: center;'>Quantum Computing Implementation Explorer</h1>
    <p style='text-align: center;'>Explore comprehensive implementations of quantum computing concepts, 
    including theoretical foundations, mathematical frameworks, and practical code examples.</p>
    <hr>
    """, unsafe_allow_html=True)

    # Get all concepts with placeholders
    concept_categories = get_all_concepts()

    # Create columns for category sections
    total_categories = len(concept_categories)
    cols_per_row = 3
    num_rows = (total_categories + cols_per_row - 1) // cols_per_row

    # Display categories in a grid
    for row in range(num_rows):
        cols = st.columns(cols_per_row)
        for col_idx in range(cols_per_row):
            category_idx = row * cols_per_row + col_idx
            if category_idx < total_categories:
                category = list(concept_categories.keys())[category_idx]
                concepts = concept_categories[category]

                with cols[col_idx]:
                    # Category header with count
                    st.markdown(f"""
                    <div style='background-color: #f0f2f6; padding: 10px; border-radius: 5px; margin-bottom: 10px;'>
                        <h3 style='text-align: center; margin: 0;'>{category}</h3>
                        <p style='text-align: center; color: #666; margin: 5px 0 0 0;'>
                            {len(concepts)} Concepts
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                    # Display concept buttons
                    for concept_data in concepts:
                        st.markdown(f"""
                        <div style='text-align: center; margin-bottom: 1em;'>
                        """, unsafe_allow_html=True)

                        if st.button(
                            f"📚 {concept_data['name']}", 
                            key=f"btn_{category}_{concept_data['name']}",
                            use_container_width=True
                        ):
                            st.session_state.selected_concept = concept_data
                            st.session_state.selected_category = category

                        # Display file title below button
                        st.markdown(f"""
                        <div style='font-size: 0.8em; color: #666; text-align: center;'>
                        ({concept_data['file_title']})
                        </div>
                        """, unsafe_allow_html=True)

                    # Add search functionality
                    with st.expander("🔍 Search", expanded=False):
                        search_term = st.text_input(
                            "Enter search term",
                            key=f"search_{category}",
                            placeholder="Search concepts..."
                        )

                        if search_term:
                            filtered_concepts = [
                                c for c in concepts 
                                if search_term.lower() in c['name'].lower() or 
                                search_term.lower() in c['file_title'].lower()
                            ]

                            if filtered_concepts:
                                for concept in filtered_concepts:
                                    if st.button(
                                        f"🔍 {concept['name']}", 
                                        key=f"search_btn_{category}_{concept['name']}"
                                    ):
                                        st.session_state.selected_concept = concept
                                        st.session_state.selected_category = category
                            else:
                                st.info("No matching concepts found")

                    # Display selected concept if in this category
                    if (st.session_state.selected_concept and 
                        st.session_state.selected_category == category):
                        display_concept_details(st.session_state.selected_concept)