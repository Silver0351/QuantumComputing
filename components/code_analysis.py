import streamlit as st
from utils.code_highlighter import highlight_code
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary
from utils.math_renderer import render_math_equation
from typing import Dict, List

def get_all_concepts() -> Dict[str, List[Dict]]:
    """Fetch all concepts with their full documentation"""
    db = populate_database()
    all_docs = db.get_all_documents()

    categories = {
        'Quantum States': [],
        'Quantum Gates': [],
        'Error Correction': [],
        'Topology': [],
        'System Integration': [],
        'Implementation': [],
        'Analysis Tools': [],
        'Visualization': [],
        'Data Processing': [],
        'Network Architecture': [],
        'Security Protocols': [],
        'Quantum-Inspired Algorithms': [],
        'Resource Management': [],
        'Performance Optimization': [],
        'Hardware Integration': []
    }

    # Process all documents to extract concepts
    for doc in all_docs:
        if not doc.is_code:  # Process README files
            # Find corresponding code file
            code_entry = next(
                (d for d in all_docs if d.is_code and d.title == doc.related_file),
                None
            )

            # Extract file title without extension
            file_title = doc.title.replace('.txt', '')

            # Always add the file title itself as a concept
            main_concept = {
                'name': file_title.replace('_', ' ').title(),
                'category': determine_category(file_title, doc.content),
                'doc': doc,
                'code': code_entry,
                'file_title': file_title
            }

            # Add to appropriate category
            if main_concept['category'] in categories:
                categories[main_concept['category']].append(main_concept)

            # Process concepts from the content
            for category, concepts in doc.concepts.items():
                mapped_category = {
                    'quantum_states': 'Quantum States',
                    'quantum_gates': 'Quantum Gates',
                    'error_correction': 'Error Correction',
                    'topology': 'Topology',
                    'system_integration': 'System Integration',
                    'quantum_inspired': 'Quantum-Inspired Algorithms',
                    'resource_management': 'Resource Management',
                    'performance': 'Performance Optimization',
                    'hardware': 'Hardware Integration',
                    'data_processing': 'Data Processing',
                    'network': 'Network Architecture',
                    'security': 'Security Protocols',
                    'analysis': 'Analysis Tools',
                    'visualization': 'Visualization'
                }.get(category, determine_category(file_title, doc.content))

                # Add each concept
                for concept in concepts:
                    concept_entry = {
                        'name': concept,
                        'doc': doc,
                        'code': code_entry,
                        'file_title': file_title
                    }
                    if mapped_category in categories:
                        categories[mapped_category].append(concept_entry)

            # Extract additional concepts from content
            content_concepts = extract_content_concepts(doc.content)
            for concept in content_concepts:
                concept_category = determine_category(concept, doc.content)
                if concept_category in categories:
                    categories[concept_category].append({
                        'name': concept,
                        'doc': doc,
                        'code': code_entry,
                        'file_title': file_title
                    })

    # Remove duplicates and sort within each category
    for category in categories:
        seen = set()
        categories[category] = [
            item for item in categories[category]
            if item['name'] not in seen and not seen.add(item['name'])
        ]
        categories[category].sort(key=lambda x: x['name'])

    return categories

def extract_content_concepts(content: str) -> List[str]:
    """Extract additional concepts from content based on common patterns"""
    concepts = set()

    # Look for section headers
    import re
    headers = re.findall(r'#+\s*(.+)', content)
    for header in headers:
        if len(header.split()) <= 4:  # Reasonable concept length
            concepts.add(header.strip())

    # Look for emphasized terms
    emphasized = re.findall(r'\*\*(.*?)\*\*', content)
    for term in emphasized:
        if len(term.split()) <= 4:
            concepts.add(term.strip())

    return list(concepts)

def determine_category(title: str, content: str) -> str:
    """Determine the most appropriate category for a concept based on its title and content"""
    title_lower = title.lower()
    content_lower = content.lower()

    category_keywords = {
        'Quantum States': ['state', 'qubit', 'superposition', 'quantum', 'entanglement'],
        'Quantum Gates': ['gate', 'circuit', 'operation', 'transform'],
        'Error Correction': ['error', 'correction', 'fault', 'stabilizer', 'resilient'],
        'Topology': ['topology', 'geometric', 'manifold', 'surface', 'braiding'],
        'System Integration': ['interface', 'integration', 'system', 'classical', 'hybrid'],
        'Data Processing': ['data', 'processing', 'analysis', 'compression', 'encoding'],
        'Network Architecture': ['network', 'communication', 'protocol', 'routing'],
        'Security Protocols': ['security', 'encryption', 'protection', 'cryptographic'],
        'Analysis Tools': ['tool', 'analysis', 'debugging', 'monitoring', 'profiling'],
        'Visualization': ['visual', 'display', 'plot', 'graph', 'render'],
        'Quantum-Inspired Algorithms': ['algorithm', 'optimization', 'quantum-inspired', 'simulation'],
        'Resource Management': ['resource', 'allocation', 'scheduling', 'management'],
        'Performance Optimization': ['performance', 'optimization', 'efficiency', 'tuning'],
        'Hardware Integration': ['hardware', 'device', 'physical', 'interface', 'driver']
    }

    # Score each category based on keyword matches with context awareness
    scores = {category: 0 for category in category_keywords}

    for category, keywords in category_keywords.items():
        for keyword in keywords:
            # Check title with higher weight
            if keyword in title_lower:
                scores[category] += 3
            # Check for exact matches in content
            if keyword in content_lower:
                scores[category] += 1
            # Check for compound terms
            if all(k in content_lower for k in keyword.split()):
                scores[category] += 2

    # Return the category with highest score, default to 'Implementation'
    best_category = max(scores.items(), key=lambda x: x[1])
    return best_category[0] if best_category[1] > 0 else 'Implementation'

def display_concept_details(concept_data: Dict):
    """Display comprehensive information about a concept"""
    doc = concept_data['doc']
    code = concept_data['code']
    name = concept_data['name']
    file_title = concept_data['file_title']

    # Create full-width container with concept and file title
    st.markdown(f"""
    <div style='padding: 1em; background-color: #f0f2f6; border-radius: 10px;'>
    <h2 style='text-align: center; color: #1E88E5;'>{name}</h2>
    <h4 style='text-align: center; color: #666;'>File: {file_title}</h4>
    <hr>
    </div>
    """, unsafe_allow_html=True)

    # Create two columns for layout
    col1, col2 = st.columns([2, 1])

    with col1:
        # Theoretical Foundation
        st.markdown("### 📚 Theoretical Foundation")
        st.markdown(doc.content)

        # Mathematical Framework
        if "equation" in doc.content.lower():
            st.markdown("### 🔢 Mathematical Framework")
            import re
            equations = re.findall(r'\$(.*?)\$', doc.content)
            for eq in equations:
                render_math_equation(eq)

    with col2:
        # Implementation Details
        if code:
            st.markdown("### 💻 Implementation")
            with st.expander("View Code Implementation", expanded=True):
                st.code(code.content, language="python")

            # Extract and show example usage
            example_code = extract_example_from_content(doc.content)
            if example_code:
                st.markdown("### 🔍 Example Usage")
                st.code(example_code, language="python")

        # Show related concepts
        if code and code.concepts:
            st.markdown("### 🔗 Related Concepts")
            for category, terms in code.concepts.items():
                st.markdown(f"**{category.replace('_', ' ').title()}:**")
                st.markdown("- " + "\n- ".join(terms))

    # Add visual separator
    st.markdown("<hr>", unsafe_allow_html=True)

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

    # Get all concepts with full documentation
    concept_categories = get_all_concepts()

    # Create tabs for categories
    category_tabs = st.tabs(list(concept_categories.keys()))

    # Display concepts for each category
    for i, (category, concepts) in enumerate(concept_categories.items()):
        with category_tabs[i]:
            st.markdown(f"## {category}")

            # Create a grid layout for concept buttons
            cols = st.columns(3)  # Use 3 columns for wider buttons

            # Display concept buttons
            for idx, concept_data in enumerate(concepts):
                with cols[idx % 3]:
                    # Create button container with concept name and file title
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
            st.markdown("### 🔍 Search Concepts")
            search_term = st.text_input(
                "Enter search term",
                key=f"search_{category}",
                placeholder="Search concepts in this category..."
            )

            if search_term:
                filtered_concepts = [
                    c for c in concepts 
                    if search_term.lower() in c['name'].lower() or 
                    search_term.lower() in c['file_title'].lower()
                ]

                if filtered_concepts:
                    st.markdown("#### Search Results:")
                    for concept in filtered_concepts:
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            if st.button(
                                f"🔍 {concept['name']}",
                                key=f"search_btn_{category}_{concept['name']}"
                            ):
                                st.session_state.selected_concept = concept
                                st.session_state.selected_category = category
                        with col2:
                            st.markdown(f"({concept['file_title']})")
                else:
                    st.info("No matching concepts found")

            # Display selected concept details if in this category
            if (st.session_state.selected_concept and 
                st.session_state.selected_category == category):
                # Create a container for concept details
                with st.container():
                    st.markdown("<div style='margin-top: 2em;'>", unsafe_allow_html=True)
                    display_concept_details(st.session_state.selected_concept)
                    st.markdown("</div>", unsafe_allow_html=True)