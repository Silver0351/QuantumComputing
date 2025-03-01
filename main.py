import streamlit as st
import logging
import sys
import graphviz as graphviz
from typing import Dict, Optional, Callable
from dataclasses import dataclass

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)
logger = logging.getLogger(__name__)

@dataclass
class Page:
    """Represents a single page in our quantum computing 'book'"""
    title: str
    render_func: Callable
    description: str
    icon: str

class Book:
    """Represents a collection of related pages"""
    def __init__(self, title: str, description: str, icon: str):
        self.title = title
        self.description = description
        self.icon = icon
        self.pages: Dict[str, Page] = {}

    def add_page(self, key: str, page: Page):
        """Add a page to this book"""
        self.pages[key] = page

class QuantumLibrary:
    """Main class representing our quantum computing library"""
    def __init__(self):
        self.books: Dict[str, Book] = {}
        self._initialize_library()

    def _initialize_library(self):
        """Initialize all books and their pages"""
        # Core Quantum Concepts Book
        quantum_book = Book(
            "Quantum Concepts",
            "Core quantum computing concepts and implementations",
            "🔮"
        )
        quantum_book.add_page("states", Page(
            "Quantum States",
            self._render_quantum_states,
            "Understanding quantum states and their properties",
            "⚛️"
        ))
        quantum_book.add_page("gates", Page(
            "Quantum Gates",
            self._render_quantum_gates,
            "Quantum gate operations and circuits",
            "🔧"
        ))
        self.books["quantum"] = quantum_book

        # System Architecture Book
        architecture_book = Book(
            "System Architecture",
            "Platform architecture and implementation",
            "🏗️"
        )
        architecture_book.add_page("overview", Page(
            "Overview",
            self._render_architecture_overview,
            "System architecture overview",
            "📊"
        ))
        architecture_book.add_page("holographic", Page(
            "Holographic System",
            self._render_holographic_system,
            "Holographic indexing and state management",
            "🌌"
        ))
        self.books["architecture"] = architecture_book

        # Error Management Book
        error_book = Book(
            "Error Management",
            "Error correction and protection",
            "🛡️"
        )
        error_book.add_page("correction", Page(
            "Error Correction",
            self._render_error_correction,
            "Quantum error correction techniques",
            "🔧"
        ))
        error_book.add_page("topological", Page(
            "Topological Protection",
            self._render_topological_protection,
            "Topological quantum protection",
            "🌐"
        ))
        self.books["error"] = error_book

    def _render_quantum_states(self):
        """Render quantum states page"""
        try:
            from components.quantum_concepts import render_quantum_states_section
            render_quantum_states_section()
        except Exception as e:
            st.error(f"Error loading quantum states: {str(e)}")
            logger.error(f"Failed to render quantum states: {str(e)}", exc_info=True)

    def _render_quantum_gates(self):
        """Render quantum gates page"""
        try:
            from components.quantum_concepts import render_gates_section
            render_gates_section()
        except Exception as e:
            st.error(f"Error loading quantum gates: {str(e)}")
            logger.error(f"Failed to render quantum gates: {str(e)}", exc_info=True)

    def _render_architecture_overview(self):
        """Render architecture overview page"""
        try:
            from components.architecture_viz import render_architecture
            render_architecture()
        except Exception as e:
            st.error(f"Error loading architecture: {str(e)}")
            logger.error(f"Failed to render architecture: {str(e)}", exc_info=True)

    def _render_holographic_system(self):
        """Render holographic system page"""
        try:
            from components.state_indexer import render_holographic_system
            render_holographic_system()
        except Exception as e:
            st.error(f"Error loading holographic system: {str(e)}")
            logger.error(f"Failed to render holographic system: {str(e)}", exc_info=True)

    def _render_error_correction(self):
        """Render error correction page"""
        try:
            from components.quantum_concepts import render_error_correction_section
            render_error_correction_section()
        except Exception as e:
            st.error(f"Error loading error correction: {str(e)}")
            logger.error(f"Failed to render error correction: {str(e)}", exc_info=True)

    def _render_topological_protection(self):
        """Render topological protection page"""
        try:
            from components.quantum_concepts import render_topological_protection_section
            render_topological_protection_section()
        except Exception as e:
            st.error(f"Error loading topological protection: {str(e)}")
            logger.error(f"Failed to render topological protection: {str(e)}", exc_info=True)

def render_bookshelf():
    """Render the main navigation 'bookshelf'"""
    st.markdown("""
    <div style='text-align: center; padding: 20px 0;'>
        <h1>📚 Quantum Computing Library</h1>
        <p style='font-size: 1.2em; color: #666;'>
            Explore our comprehensive quantum computing platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Initialize library if not in session state
    if 'library' not in st.session_state:
        st.session_state.library = QuantumLibrary()

    # Initialize navigation state
    if 'current_book' not in st.session_state:
        st.session_state.current_book = None
    if 'current_page' not in st.session_state:
        st.session_state.current_page = None

    # Sidebar navigation
    with st.sidebar:
        st.title("Navigation")

        # Book selection
        selected_book = st.selectbox(
            "Select a Book",
            options=list(st.session_state.library.books.keys()),
            format_func=lambda x: f"{st.session_state.library.books[x].icon} {st.session_state.library.books[x].title}",
            key='book_selector'
        )

        if selected_book != st.session_state.current_book:
            st.session_state.current_book = selected_book
            st.session_state.current_page = None

        # Page selection for current book
        if selected_book:
            current_book = st.session_state.library.books[selected_book]
            selected_page = st.selectbox(
                "Select a Page",
                options=list(current_book.pages.keys()),
                format_func=lambda x: f"{current_book.pages[x].icon} {current_book.pages[x].title}",
                key='page_selector'
            )
            st.session_state.current_page = selected_page

        # Add separator
        st.markdown("---")

        # Secret App Access (separated from main navigation)
        st.markdown("### 🤫 Advanced Access")
        if st.button("Access Secret App"):
            try:
                from components.jail_break_app import render_jail_break_app
                render_jail_break_app()
            except Exception as e:
                st.error(f"Error accessing advanced features: {str(e)}")

    # Content rendering
    try:
        if st.session_state.current_book and st.session_state.current_page:
            book = st.session_state.library.books[st.session_state.current_book]
            page = book.pages[st.session_state.current_page]
            page.render_func()
        else:
            # Show library overview
            col1, col2 = st.columns([2, 1])
            with col1:
                st.write("### Available Books")
                for book_id, book in st.session_state.library.books.items():
                    st.markdown(f"""
                    <div style='padding: 10px; margin: 5px; border-radius: 5px; background-color: #f8f9fa;'>
                        <h4>{book.icon} {book.title}</h4>
                        <p>{book.description}</p>
                    </div>
                    """, unsafe_allow_html=True)

            with col2:
                st.write("### Quick Stats")
                st.metric("Total Books", len(st.session_state.library.books))
                total_pages = sum(len(book.pages) for book in st.session_state.library.books.values())
                st.metric("Total Pages", total_pages)

    except Exception as e:
        st.error(f"Error rendering content: {str(e)}")
        logger.error(f"Failed to render content: {str(e)}", exc_info=True)

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="Quantum Computing Library",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    render_bookshelf()

if __name__ == "__main__":
    main()