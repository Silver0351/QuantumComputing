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
        # Fundamental Concepts Book
        fundamentals_book = Book(
            "Fundamental Concepts",
            "Core quantum computing principles and theories",
            "🎯"
        )
        fundamentals_book.add_page("quantum_states", Page(
            "Quantum States",
            self._render_quantum_states,
            "Understanding quantum states and their properties",
            "🔮"
        ))
        fundamentals_book.add_page("superposition", Page(
            "Superposition & Entanglement",
            self._render_superposition,
            "Explore quantum superposition and entanglement",
            "🌟"
        ))
        fundamentals_book.add_page("measurement", Page(
            "Measurement Theory",
            self._render_measurement,
            "Quantum measurement principles",
            "📏"
        ))
        self.books["fundamentals"] = fundamentals_book

        # Quantum Operations Book
        operations_book = Book(
            "Quantum Operations",
            "Quantum gates and circuit operations",
            "⚡"
        )
        operations_book.add_page("basic_gates", Page(
            "Basic Gates",
            self._render_basic_gates,
            "Fundamental quantum gates",
            "🔧"
        ))
        operations_book.add_page("advanced_operations", Page(
            "Advanced Operations",
            self._render_advanced_operations,
            "Complex quantum operations",
            "🔬"
        ))
        operations_book.add_page("circuit_design", Page(
            "Circuit Design",
            self._render_circuit_design,
            "Quantum circuit construction",
            "📝"
        ))
        self.books["operations"] = operations_book

        # Error Management Book
        error_book = Book(
            "Error Management",
            "Error detection and correction techniques",
            "🛡️"
        )
        error_book.add_page("detection", Page(
            "Error Detection",
            self._render_error_detection,
            "Detecting quantum errors",
            "🔍"
        ))
        error_book.add_page("correction", Page(
            "Error Correction",
            self._render_error_correction,
            "Correcting quantum errors",
            "🔧"
        ))
        error_book.add_page("topological", Page(
            "Topological Protection",
            self._render_topological_protection,
            "Topological error protection",
            "🌐"
        ))
        self.books["error_management"] = error_book

        # System Implementation Book
        system_book = Book(
            "System Implementation",
            "Platform architecture and implementation",
            "🏗️"
        )
        system_book.add_page("architecture", Page(
            "Architecture Overview",
            self._render_architecture,
            "System architecture details",
            "📊"
        ))
        system_book.add_page("state_management", Page(
            "State Management",
            self._render_state_management,
            "Quantum state management",
            "💾"
        ))
        system_book.add_page("optimization", Page(
            "Performance Optimization",
            self._render_optimization,
            "System optimization techniques",
            "⚙️"
        ))
        self.books["implementation"] = system_book

        # Interactive Examples Book
        examples_book = Book(
            "Interactive Examples",
            "Hands-on quantum computing demonstrations",
            "🎮"
        )
        examples_book.add_page("state_manipulation", Page(
            "State Manipulation",
            self._render_state_manipulation,
            "Interactive state manipulation",
            "🎯"
        ))
        examples_book.add_page("circuit_building", Page(
            "Circuit Building",
            self._render_circuit_building,
            "Build quantum circuits",
            "🔨"
        ))
        examples_book.add_page("error_demo", Page(
            "Error Correction Demo",
            self._render_error_demo,
            "Error correction demonstration",
            "🎪"
        ))
        self.books["examples"] = examples_book

    def _render_quantum_states(self):
        """Render quantum states page"""
        try:
            from components.quantum_concepts import render_quantum_states_section
            render_quantum_states_section()
        except Exception as e:
            st.error(f"Error loading quantum states: {str(e)}")
            logger.error(f"Failed to render quantum states: {str(e)}", exc_info=True)

    def _render_superposition(self):
        st.write("Superposition & Entanglement content coming soon...")

    def _render_measurement(self):
        st.write("Measurement Theory content coming soon...")

    def _render_basic_gates(self):
        st.write("Basic Gates content coming soon...")

    def _render_advanced_operations(self):
        st.write("Advanced Operations content coming soon...")

    def _render_circuit_design(self):
        st.write("Circuit Design content coming soon...")

    def _render_error_detection(self):
        st.write("Error Detection content coming soon...")

    def _render_error_correction(self):
        try:
            from components.quantum_concepts import render_error_correction_section
            render_error_correction_section()
        except Exception as e:
            st.error(f"Error loading error correction: {str(e)}")
            logger.error(f"Failed to render error correction: {str(e)}", exc_info=True)

    def _render_topological_protection(self):
        try:
            from components.quantum_concepts import render_topological_protection_section
            render_topological_protection_section()
        except Exception as e:
            st.error(f"Error loading topological protection: {str(e)}")
            logger.error(f"Failed to render topological protection: {str(e)}", exc_info=True)

    def _render_architecture(self):
        st.write("Architecture Overview content coming soon...")

    def _render_state_management(self):
        st.write("State Management content coming soon...")

    def _render_optimization(self):
        st.write("Performance Optimization content coming soon...")

    def _render_state_manipulation(self):
        st.write("State Manipulation content coming soon...")

    def _render_circuit_building(self):
        st.write("Circuit Building content coming soon...")

    def _render_error_demo(self):
        st.write("Error Correction Demo content coming soon...")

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

        # Add separator
        st.markdown("---")

        # Secret App Section (separated from main navigation)
        st.markdown("### 🤫 Advanced Access")
        if st.button("Access Secret App", key="secret_app_button"):
            st.session_state.current_book = "secret_app"
            st.session_state.current_page = "overview"

    # Content rendering with error boundary
    try:
        if st.session_state.current_book == "secret_app":
            # Render secret app
            try:
                from components.jail_break_app import render_jail_break_app
                render_jail_break_app()
            except Exception as e:
                st.error(f"Error accessing advanced features: {str(e)}")
        elif st.session_state.current_book and st.session_state.current_page:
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