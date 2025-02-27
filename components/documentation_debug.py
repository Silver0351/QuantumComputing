import streamlit as st
from utils.documentation_database import populate_database, DocumentEntry
from utils.math_renderer import render_math_equation

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results with database integration
    """
    st.header("Documentation Analysis Debug View")

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation from repository..."):
            # Initialize and populate the database
            doc_db = populate_database()
            documents = doc_db.get_all_documents()

            st.write(f"Found {len(documents)} documents")

            # Filter options
            doc_type = st.selectbox(
                "Filter by type",
                ["All", "Code Files", "Documentation Files"]
            )

            # Concept filter
            concept_filter = st.multiselect(
                "Filter by concepts",
                ["quantum_states", "quantum_gates", "topology", 
                 "error_correction", "system_integration"]
            )

            filtered_docs = []
            for doc in documents:
                # Apply document type filter
                if doc_type == "All" or \
                   (doc_type == "Code Files" and doc.is_code) or \
                   (doc_type == "Documentation Files" and not doc.is_code):
                    # Apply concept filter
                    if not concept_filter or \
                       any(concept in doc.concepts for concept in concept_filter):
                        filtered_docs.append(doc)

            st.write(f"Showing {len(filtered_docs)} matching documents")

            for doc in filtered_docs:
                with st.expander(f"📄 {doc.title}"):
                    # Show related file if exists
                    if doc.related_file:
                        st.info(f"Related file: {doc.related_file}")

                    # Display concepts found
                    st.write("### Concepts Found:")
                    for concept, terms in doc.concepts.items():
                        st.write(f"**{concept}:** {', '.join(terms)}")

                    # Content sections
                    tabs = st.tabs([
                        "Content Preview",
                        "Implementation Details",
                        "Mathematical Notation"
                    ])

                    with tabs[0]:
                        st.text_area(
                            "Document Content",
                            doc.content[:500] + "..." if len(doc.content) > 500 else doc.content,
                            height=200
                        )

                    with tabs[1]:
                        # Extract implementation-related content
                        impl_content = "\n".join(
                            line for line in doc.content.split("\n")
                            if any(kw in line.lower() for kw in [
                                "implement", "system", "integration",
                                "interface", "architecture"
                            ])
                        )
                        if impl_content:
                            st.write(impl_content)
                        else:
                            st.info("No implementation details found")

                    with tabs[2]:
                        # Find and render LaTeX equations
                        import re
                        equations = re.findall(r'\$(.*?)\$', doc.content)
                        if equations:
                            for eq in equations:
                                render_math_equation(eq)
                        else:
                            st.info("No mathematical notation found")