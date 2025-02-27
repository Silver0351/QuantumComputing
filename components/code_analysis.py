import streamlit as st
from utils.code_highlighter import highlight_code
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary
from utils.math_renderer import render_math_equation
from typing import Dict, List

def get_categorized_concepts() -> Dict[str, List[str]]:
    """Fetch and categorize all concepts from the documentation database"""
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

    # Categorize concepts from documentation
    for doc in all_docs:
        if not doc.is_code:  # Only process README files
            for category, concepts in doc.concepts.items():
                mapped_category = {
                    'quantum_states': 'Quantum States',
                    'quantum_gates': 'Quantum Gates',
                    'error_correction': 'Error Correction',
                    'topology': 'Topology',
                    'system_integration': 'System Integration'
                }.get(category, 'Implementation')

                if mapped_category in categories:
                    categories[mapped_category].extend(concepts)

    # Remove duplicates and sort
    for category in categories:
        categories[category] = sorted(list(set(categories[category])))

    return categories

def display_concept_details(concept: str, doc_entry, code_entry):
    """Display detailed information about a concept"""
    st.write(f"## {concept}")

    # Display README content
    st.write("### Theoretical Foundation")
    st.write(doc_entry.content)

    # Display mathematical formulation if present
    if "equation" in doc_entry.content.lower():
        st.write("### Mathematical Framework")
        # Extract and render equations
        import re
        equations = re.findall(r'\$(.*?)\$', doc_entry.content)
        for eq in equations:
            render_math_equation(eq)

    # Display implementation details
    st.write("### Implementation Details")
    if code_entry:
        st.code(code_entry.content, language="python")

        # Display concepts found in code
        if code_entry.concepts:
            st.write("### Related Concepts")
            for category, terms in code_entry.concepts.items():
                st.write(f"**{category}:** {', '.join(terms)}")

    # Implementation notes and usage examples
    st.write("### Usage Examples")
    example_code = extract_example_from_content(doc_entry.content)
    if example_code:
        st.code(example_code, language="python")

def extract_example_from_content(content: str) -> str:
    """Extract example code from documentation content"""
    import re
    # Look for code blocks in markdown
    code_blocks = re.findall(r'```python(.*?)```', content, re.DOTALL)
    if code_blocks:
        return code_blocks[0].strip()
    return ""

def render_implementation():
    st.header("Code Implementation Explorer")

    st.write("""
    Explore detailed implementations of quantum computing concepts in our system. 
    Each concept includes theoretical background, mathematical foundations, and 
    practical implementation details.
    """)

    # Get all concepts
    concepts = get_categorized_concepts()

    # Create tabs for different categories
    category_tabs = st.tabs(list(concepts.keys()))

    # Initialize database connection
    db = populate_database()

    # Display concepts for each category
    for i, (category, concept_list) in enumerate(concepts.items()):
        with category_tabs[i]:
            st.subheader(f"{category} Concepts")

            # Create columns for better layout
            cols = st.columns(3)
            col_idx = 0

            for concept in concept_list:
                with cols[col_idx]:
                    # Create button for each concept
                    if st.button(f"📚 {concept}", key=f"btn_{category}_{concept}"):
                        # Find corresponding documentation and code
                        docs = [doc for doc in db.get_all_documents() 
                               if not doc.is_code and any(concept.lower() in c 
                               for concepts in doc.concepts.values() 
                               for c in concepts)]

                        if docs:
                            doc_entry = docs[0]
                            # Find related code file
                            code_entry = next((doc for doc in db.get_all_documents() 
                                             if doc.is_code and doc.title == doc_entry.related_file), 
                                            None)

                            display_concept_details(concept, doc_entry, code_entry)
                        else:
                            st.warning(f"No documentation found for {concept}")

                # Cycle through columns
                col_idx = (col_idx + 1) % 3

            # Add search functionality
            st.write("### Search Concepts")
            search_term = st.text_input("Search", key=f"search_{category}")
            if search_term:
                filtered_concepts = [c for c in concept_list 
                                  if search_term.lower() in c.lower()]
                if filtered_concepts:
                    st.write("Found concepts:")
                    for concept in filtered_concepts:
                        st.button(f"🔍 {concept}", 
                                key=f"search_btn_{category}_{concept}")
                else:
                    st.info("No matching concepts found")