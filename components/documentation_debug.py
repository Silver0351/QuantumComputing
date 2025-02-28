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

    # Initialize debug log container
    if 'debug_logs' not in st.session_state:
        st.session_state.debug_logs = []

    # Create a container for debug logs
    debug_container = st.empty()

    def add_debug_log(message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.debug_logs.append(f"[{timestamp}] {message}")
        # Keep only last 100 logs
        if len(st.session_state.debug_logs) > 100:
            st.session_state.debug_logs = st.session_state.debug_logs[-100:]
        debug_text = "\n".join(st.session_state.debug_logs)
        debug_container.text_area("Debug Logs", debug_text, height=200)

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation and code..."):
            # Initialize and populate database
            doc_db = populate_database()

            # Get all documents but filter out code files
            all_docs = doc_db.get_all_documents()
            documents = [doc for doc in all_docs if not doc.is_code]

            # Debug information
            add_debug_log(f"Total documents found: {len(all_docs)}")
            add_debug_log(f"Documentation files: {len(documents)}")
            add_debug_log(f"Code files: {len([doc for doc in all_docs if doc.is_code])}")

            # Create alphabetical list of all current pairs
            add_debug_log("\nCurrent Document-Code Pairs:")
            all_pairs = []
            for doc in sorted(documents, key=lambda x: x.title):
                pair_info = f"{doc.title} ↔ {doc.related_file if doc.related_file else 'NO MATCH'}"
                all_pairs.append(pair_info)
                add_debug_log(pair_info)

            # Display total count
            add_debug_log(f"\nTotal pairs found: {len(all_pairs)}")

            # Display unmatched documents
            unmatched_docs = [doc for doc in documents if not doc.related_file]
            if unmatched_docs:
                st.warning("Unmatched Documentation Files:")
                for doc in unmatched_docs:
                    add_debug_log(f"Unmatched doc: {doc.title}")
                    st.text(f"- {doc.title}")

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

            st.text(f"Displaying {len(filtered_docs)} documentation-code pairs")

            # Display documents with their related code
            for doc in filtered_docs:
                with st.expander(f"📄 {doc.title}"):
                    # Add conversation link at the top
                    if hasattr(doc, 'conversation_url'):
                        st.markdown(f"""
                        <div style='background-color: #1E1E1E; padding: 10px; border-radius: 5px; margin-bottom: 20px;'>
                            <a href='{doc.conversation_url}' target='_blank' style='color: #00BFFF; text-decoration: none;'>
                                📝 View Full Conversation History
                            </a>
                        </div>
                        """, unsafe_allow_html=True)

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Documentation")
                        if doc.related_file:
                            st.info(f"Related code file: {doc.related_file}")
                            add_debug_log(f"Processing pair: {doc.title} ↔ {doc.related_file}")
                        else:
                            st.warning("No related code file found")
                            add_debug_log(f"No code file found for: {doc.title}")

                        st.write("### Concepts Found:")
                        for concept, terms in doc.concepts.items():
                            st.write(f"**{concept}:** {', '.join(terms)}")

                    with col2:
                        st.subheader("Associated Code")
                        if doc.related_file:
                            try:
                                # Get the associated code file
                                code_segment = doc_db.code_library.get_segment(doc.related_file)
                                if code_segment:
                                    # Display code in scrollable text area
                                    st.text_area(
                                        "Code Content",
                                        code_segment.content,
                                        height=200,
                                        key=f"code_{doc.title}"
                                    )
                                    if code_segment.concepts:
                                        st.write("### Code Concepts:")
                                        for concept, terms in code_segment.concepts.items():
                                            st.write(f"**{concept}:** {', '.join(terms)}")
                                else:
                                    st.warning(f"No matching code segment found for: {doc.related_file}")
                                    add_debug_log(f"Failed to retrieve code segment for: {doc.related_file}")
                            except Exception as e:
                                st.error(f"Error loading code segment: {str(e)}")
                                add_debug_log(f"Error processing code segment: {str(e)}")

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