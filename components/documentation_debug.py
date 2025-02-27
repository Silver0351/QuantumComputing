import streamlit as st
from utils.repo_searcher import analyze_documentation
from utils.math_renderer import render_math_equation

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results
    """
    st.header("Documentation Analysis Debug View")

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation from repositories..."):
            docs = analyze_documentation()

            st.write(f"Found {len(docs)} code-documentation pairs")

            for code_file, info in docs.items():
                with st.expander(f"📄 {code_file} ↔️ {info['doc_file']}"):
                    # Implementation Details
                    st.subheader("Implementation Details")

                    tabs = st.tabs([
                        "Overview",
                        "Implementation",
                        "System Integration",
                        "Quantum-Classical Interface"
                    ])

                    for tab, section in zip(tabs, info['implementation'].keys()):
                        with tab:
                            if info['implementation'][section]:
                                st.write(info['implementation'][section])
                            else:
                                st.info("No details found for this section")

                    # Code Preview
                    st.subheader("Code Preview")
                    st.code(info['code_content'][:500] + "..." if len(info['code_content']) > 500 else info['code_content'])

                    # Documentation Content
                    st.subheader("Documentation Preview")
                    st.text_area(
                        "Raw Documentation",
                        info['doc_content'][:500] + "..." if len(info['doc_content']) > 500 else info['doc_content'],
                        height=200
                    )

                    # LaTeX Equations Found
                    st.subheader("LaTeX Equations")
                    import re
                    equations = re.findall(r'\$(.*?)\$', info['doc_content'])
                    for eq in equations:
                        render_math_equation(eq)