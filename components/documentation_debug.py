import streamlit as st
from utils.documentation_database import populate_database, DocumentEntry
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content
from utils.math_renderer import render_math_equation
from datetime import datetime

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results with database integration
    """
    st.header("Documentation Analysis Debug View")

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation and code..."):
            # Initialize and populate database
            doc_db = populate_database()

            # Get all documents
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

            # Filter documents based on selection
            filtered_docs = []
            for doc in documents:
                if doc_type == "All" or \
                   (doc_type == "Code Files" and doc.is_code) or \
                   (doc_type == "Documentation Files" and not doc.is_code):
                    if not concept_filter or \
                       any(concept in doc.concepts for concept in concept_filter):
                        filtered_docs.append(doc)

            st.write(f"Showing {len(filtered_docs)} matching documents")

            # Display documents with their related code
            for doc in filtered_docs:
                with st.expander(f"📄 {doc.title}"):
                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Documentation")
                        if doc.related_file:
                            st.info(f"Related file: {doc.related_file}")

                        st.write("### Concepts Found:")
                        for concept, terms in doc.concepts.items():
                            st.write(f"**{concept}:** {', '.join(terms)}")

                    with col2:
                        st.subheader("Associated Code")
                        if doc.related_file:
                            try:
                                # If this is a code file, get it directly
                                if doc.is_code:
                                    code_segment = doc_db.code_library.get_segment(doc.title)
                                else:
                                    # If this is a documentation file, get the associated code file
                                    code_segment = doc_db.code_library.get_segment(doc.related_file)

                                if code_segment:
                                    st.code(code_segment.content, language=code_segment.language)
                                    if code_segment.concepts:
                                        st.write("### Code Concepts:")
                                        for concept, terms in code_segment.concepts.items():
                                            st.write(f"**{concept}:** {', '.join(terms)}")
                                else:
                                    st.warning(f"No matching code segment found for: {doc.related_file}")
                            except Exception as e:
                                st.error(f"Error loading code segment: {str(e)}")

                    # Content tabs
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
                        import re
                        equations = re.findall(r'\$(.*?)\$', doc.content)
                        if equations:
                            for eq in equations:
                                render_math_equation(eq)
                        else:
                            st.info("No mathematical notation found")