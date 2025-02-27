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
        'Visualization': []
    }

    # Process all documents to extract concepts with full details
    for doc in all_docs:
        if not doc.is_code:  # Process README files
            # Find corresponding code file
            code_entry = next(
                (d for d in all_docs if d.is_code and d.title == doc.related_file),
                None
            )

            # Map concepts to categories
            for category, concepts in doc.concepts.items():
                mapped_category = {
                    'quantum_states': 'Quantum States',
                    'quantum_gates': 'Quantum Gates',
                    'error_correction': 'Error Correction',
                    'topology': 'Topology',
                    'system_integration': 'System Integration'
                }.get(category, 'Implementation')

                # Add concept with full documentation
                if mapped_category in categories:
                    for concept in concepts:
                        categories[mapped_category].append({
                            'name': concept,
                            'doc': doc,
                            'code': code_entry
                        })

    # Remove duplicates and sort within each category
    for category in categories:
        # Remove duplicates while preserving order
        seen = set()
        categories[category] = [
            item for item in categories[category]
            if item['name'] not in seen and not seen.add(item['name'])
        ]
        # Sort by concept name
        categories[category].sort(key=lambda x: x['name'])

    return categories

def display_concept_details(concept_data: Dict):
    """Display comprehensive information about a concept"""
    doc = concept_data['doc']
    code = concept_data['code']
    name = concept_data['name']

    # Create full-width container
    with st.container():
        # Title and description
        st.markdown(f"""
        <h2 style='text-align: center; color: #1E88E5;'>{name}</h2>
        <hr>
        """, unsafe_allow_html=True)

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
            if code.concepts:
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
            cols = st.columns(4)  # Use 4 columns for better space utilization

            # Display concept buttons
            for idx, concept_data in enumerate(concepts):
                with cols[idx % 4]:
                    if st.button(
                        f"📚 {concept_data['name']}", 
                        key=f"btn_{category}_{concept_data['name']}",
                        use_container_width=True  # Make buttons full width
                    ):
                        display_concept_details(concept_data)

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
                    if search_term.lower() in c['name'].lower()
                ]

                if filtered_concepts:
                    st.markdown("#### Search Results:")
                    for concept in filtered_concepts:
                        if st.button(
                            f"🔍 {concept['name']}", 
                            key=f"search_btn_{category}_{concept['name']}"
                        ):
                            display_concept_details(concept)
                else:
                    st.info("No matching concepts found")