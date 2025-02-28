import streamlit as st
from utils.search_history_indexer import search_history_indexer
from utils.documentation_database import populate_database
from datetime import datetime

def render_search_history():
    """Render the search history viewer component"""
    st.title("Search History Analysis")

    # Add description
    st.write("""
    This component analyzes and indexes internet search history, mapping URLs to quantum computing concepts.
    Use the filters below to explore the indexed content and its relationships to quantum concepts.
    """)

    # Sidebar filters
    st.sidebar.header("Search Filters")

    # Get all available concepts from documentation database
    db = populate_database()
    all_docs = db.get_all_documents()
    concept_categories = set()
    for doc in all_docs:
        concept_categories.update(doc.concepts.keys())

    # Create concept filter
    selected_concepts = st.sidebar.multiselect(
        "Filter by Concepts",
        sorted(list(concept_categories)),
        help="Select quantum computing concepts to filter search history"
    )

    # Add temporal range filter
    st.sidebar.write("### Temporal Range")
    temporal_range = st.sidebar.slider(
        "Select Temporal Index Range",
        0, 100, (0, 50),
        help="Filter entries by their temporal index"
    )

    try:
        # Display search history entries
        if selected_concepts:
            entries = []
            for concept in selected_concepts:
                entries.extend(search_history_indexer.get_entries_by_concept(concept))
        else:
            entries = search_history_indexer.get_entries_by_temporal_range(
                temporal_range[0], temporal_range[1]
            )

        # Display entries
        st.write(f"### Found {len(entries)} Related Entries")

        for entry in entries:
            with st.expander(f"🔗 {entry.title}", expanded=False):
                # URL and timestamp
                st.markdown(f"""
                <div style='background-color: #1E1E1E; padding: 10px; border-radius: 5px; margin-bottom: 10px;'>
                    <a href='{entry.url}' target='_blank' style='color: #00BFFF; text-decoration: none;'>
                        {entry.url}
                    </a>
                    <br>
                    <small style='color: #888;'>Indexed: {datetime.fromisoformat(entry.timestamp).strftime('%Y-%m-%d %H:%M:%S')}</small>
                </div>
                """, unsafe_allow_html=True)

                # Content summary
                st.write("#### Content Summary")
                st.text(entry.content_summary + "...")

                # Display concepts and tags
                col1, col2 = st.columns(2)

                with col1:
                    st.write("#### Related Concepts")
                    for category, terms in entry.concepts.items():
                        st.write(f"**{category}:**")
                        for term in terms:
                            st.markdown(f"- {term}")

                with col2:
                    st.write("#### Category Tags")
                    for tag in entry.category_tags:
                        st.markdown(f"- {tag}")

                # Add temporal index information
                st.info(f"Temporal Index: {entry.temporal_index}")

    except Exception as e:
        st.error(f"Error displaying search history: {str(e)}")
        st.info("Please try refreshing the page or adjusting the filters.")

if __name__ == "__main__":
    render_search_history()