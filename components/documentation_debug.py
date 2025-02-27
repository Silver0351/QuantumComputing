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

            st.write(f"Found {len(docs)} relevant documentation files")

            for filename, info in docs.items():
                with st.expander(f"📄 {filename}"):
                    st.write("### Concepts Found:")
                    for concept, terms in info['concepts'].items():
                        st.write(f"**{concept}:** {', '.join(terms)}")

                    st.write("### Implementation Details:")
                    if info.get('implementation_details'):
                        content_preview = info['implementation_details']
                        st.text_area("System Integration and Implementation", content_preview, height=200)

                    st.write("### Content Preview:")
                    content_preview = info['content'][:500] + "..." if len(info['content']) > 500 else info['content']
                    st.text_area("Raw Content", content_preview, height=200)

                    st.write("### LaTeX Equations Found:")
                    # Simple equation detection (can be improved)
                    import re
                    equations = re.findall(r'\$(.*?)\$', info['content'])
                    for eq in equations:
                        render_math_equation(eq)