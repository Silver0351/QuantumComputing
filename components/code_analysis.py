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
            {'name': 'Quantum Superposition', 'file_title': 'Quantum State Preparation'},
            {'name': 'Entanglement States', 'file_title': 'Entanglement Generator'},
            {'name': 'Wave Function Analysis', 'file_title': 'Wave Pattern Analysis'},
            {'name': 'State Vector Evolution', 'file_title': 'State Evolution'},
            {'name': 'Quantum Memory Storage', 'file_title': 'Quantum Memory'}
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

    # Match documentation with concepts
    for category in concepts:
        for concept in concepts[category]:
            # Find matching documentation based on both concept name and file title
            matching_docs = [
                doc for doc in all_docs 
                if not doc.is_code and 
                (concept['file_title'].lower() in doc.title.lower() or
                 any(concept['name'].lower() in term.lower() 
                     for terms in doc.concepts.values() 
                     for term in terms))
            ]

            if matching_docs:
                doc = matching_docs[0]
                # Find corresponding code file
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
                # Keep as placeholder with empty template
                concept.update({
                    'doc': create_placeholder_doc(concept['name']),
                    'code': create_placeholder_code(concept['file_title']),
                    'placeholder': True
                })

    return concepts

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
        st.markdown("### 📚 Theoretical Foundation")
        if concept_data.get('doc'):
            st.markdown(concept_data['doc'].content)
        else:
            st.markdown("Documentation not available yet.")

        if concept_data.get('doc') and "equation" in concept_data['doc'].content.lower():
            st.markdown("### 🔢 Mathematical Framework")
            import re
            equations = re.findall(r'\$(.*?)\$', concept_data['doc'].content)
            for eq in equations:
                render_math_equation(eq)

    with col2:
        if concept_data.get('code'):
            st.markdown("### 💻 Implementation")
            with st.expander("View Code Implementation", expanded=True):
                st.code(concept_data['code'].content, language="python")

            if concept_data['code'].concepts:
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