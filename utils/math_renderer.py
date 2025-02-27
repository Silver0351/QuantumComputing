import streamlit as st

def render_math_equation(equation: str) -> None:
    """
    Renders mathematical equations using LaTeX notation in Streamlit.
    Streamlit uses KaTeX for rendering LaTeX equations.
    """
    st.latex(equation)

def format_quantum_equation(equation: str) -> str:
    """
    Formats quantum mechanical equations with proper notation.
    """
    # Remove extra whitespace and normalize spacing
    equation = ' '.join(equation.split())

    # Common quantum notation replacements
    replacements = {
        '|0>': r'|0\rangle',
        '|1>': r'|1\rangle',
        'psi': r'\psi',
        'phi': r'\phi',
        'alpha': r'\alpha',
        'beta': r'\beta',
        'tensor': r'\otimes',
        'sqrt': r'\sqrt',
        'bra': r'\bra',
        'ket': r'\ket',
        'dag': r'^\dagger',
        'uparrow': r'\uparrow',
        'downarrow': r'\downarrow',
        'rightarrow': r'\rightarrow',
        'leftarrow': r'\leftarrow',
    }

    for old, new in replacements.items():
        equation = equation.replace(old, new)

    return equation

def render_quantum_state(state_description: str, state_equation: str) -> None:
    """
    Renders a quantum state with both description and mathematical representation.
    """
    st.write(state_description)
    st.latex(format_quantum_equation(state_equation))

def render_matrix(matrix_description: str, matrix: str) -> None:
    """
    Renders quantum operator matrices with proper formatting.
    """
    st.write(matrix_description)
    st.latex(matrix)

def render_circuit_equation(circuit_description: str, circuit_equation: str) -> None:
    """
    Renders quantum circuit equations and transformations.
    """
    st.write(circuit_description)
    formatted_equation = format_quantum_equation(circuit_equation)
    st.latex(formatted_equation)