import streamlit as st
import logging
import sys
import graphviz as graphviz
from typing import Dict, Optional, Callable
from dataclasses import dataclass

# Configure logging
logging.basicConfig(
    level=logging.ERROR,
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
        # Quantum States Book
        states_book = Book(
            "Quantum States",
            "Explore quantum states and their manipulations",
            "🔮"
        )
        states_book.add_page("overview", Page(
            "Overview",
            self._render_states_overview,
            "Introduction to quantum states",
            "📚"
        ))
        states_book.add_page("visualization", Page(
            "Interactive Visualization",
            self._render_states_visualization,
            "Visualize quantum states",
            "📊"
        ))
        self.books["states"] = states_book

        # Error Correction Book
        error_book = Book(
            "Error Correction",
            "Learn about quantum error correction",
            "🛡️"
        )
        error_book.add_page("overview", Page(
            "Overview",
            self._render_error_overview,
            "Introduction to error correction",
            "📚"
        ))
        self.books["error_correction"] = error_book

        # Architecture Book
        architecture_book = Book(
            "Architecture",
            "Explore the system architecture",
            "🏗️"
        )
        architecture_book.add_page("overview", Page(
            "Overview",
            self._render_architecture_overview,
            "System architecture overview",
            "📚"
        ))
        self.books["architecture"] = architecture_book

        # Interactive Examples Book
        interactive_examples_book = Book(
            "Interactive Examples",
            "Try out interactive examples",
            "💡"
        )
        interactive_examples_book.add_page("overview", Page(
            "Overview",
            self._render_interactive_examples_overview,
            "Interactive examples",
            "📚"
        ))
        self.books["interactive_examples"] = interactive_examples_book


        # Library Architecture Book
        library_architecture_book = Book(
            "Library Architecture",
            "Understand the library's architecture",
            "📚"
        )
        library_architecture_book.add_page("overview", Page(
            "Overview",
            self._render_library_architecture,
            "Library architecture details",
            "🏗️"
        ))
        self.books["library_architecture"] = library_architecture_book

        # Debug Documentation Book
        debug_documentation_book = Book(
            "Debug Documentation",
            "Debug documentation",
            "🐞"
        )
        debug_documentation_book.add_page("overview", Page(
            "Overview",
            self._render_debug_documentation,
            "Debug documentation",
            "📚"
        ))
        self.books["debug_documentation"] = debug_documentation_book

        # Secret App Book
        secret_app_book = Book(
            "Secret App",
            "Secret App",
            "🤫"
        )
        secret_app_book.add_page("overview", Page(
            "Overview",
            self._render_secret_app,
            "Secret App",
            "🤫"
        ))
        self.books["secret_app"] = secret_app_book


    def _render_states_overview(self):
        """Render quantum states overview page"""
        try:
            from components.quantum_concepts import render_quantum_states_section
            render_quantum_states_section()
        except Exception as e:
            st.error(f"Error loading quantum states section: {str(e)}")
            logger.error(f"Failed to render quantum states: {str(e)}", exc_info=True)

    def _render_states_visualization(self):
        """Render quantum states visualization page"""
        try:
            from components.quantum_concepts import render_bloch_sphere_section
            render_bloch_sphere_section()
        except Exception as e:
            st.error(f"Error loading visualization: {str(e)}")
            logger.error(f"Failed to render visualization: {str(e)}", exc_info=True)

    def _render_error_overview(self):
        """Render error correction overview page"""
        try:
            from components.quantum_concepts import render_error_correction_section
            render_error_correction_section()
        except Exception as e:
            st.error(f"Error loading error correction section: {str(e)}")
            logger.error(f"Failed to render error correction: {str(e)}", exc_info=True)

    def _render_architecture_overview(self):
        try:
            architecture_viz.render_architecture()
        except Exception as e:
            st.error(f"Error rendering architecture: {str(e)}")
            logger.error(f"Failed to render architecture: {str(e)}", exc_info=True)

    def _render_interactive_examples_overview(self):
        try:
            from components.interactive_examples import render_interactive_examples
            render_interactive_examples()
        except Exception as e:
            st.error(f"Error rendering interactive examples: {str(e)}")
            logger.error(f"Failed to render interactive examples: {str(e)}", exc_info=True)

    def _render_library_architecture(self):
        try:
            from components.library_architecture import render_library_architecture
            render_library_architecture()
        except Exception as e:
            st.error(f"Error rendering library architecture: {str(e)}")
            logger.error(f"Failed to render library architecture: {str(e)}", exc_info=True)

    def _render_debug_documentation(self):
        try:
            from components.documentation_debug import debug_documentation_viewer
            debug_documentation_viewer()
        except Exception as e:
            st.error(f"Error rendering debug documentation: {str(e)}")
            logger.error(f"Failed to render debug documentation: {str(e)}", exc_info=True)

    def _render_secret_app(self):
        try:
            from components.jail_break_app import render_jail_break_app
            render_jail_break_app()
        except Exception as e:
            st.error(f"Error rendering secret app: {str(e)}")
            logger.error(f"Failed to render secret app: {str(e)}", exc_info=True)


def render_bookshelf():
    """Render the main navigation 'bookshelf'"""
    st.markdown("""
    <div style='text-align: center; padding: 20px 0;'>
        <h1>📚 Quantum Computing Library</h1>
        <p style='font-size: 1.2em; color: #666;'>
            Explore our comprehensive collection of quantum computing knowledge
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

    # Content rendering with error boundary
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