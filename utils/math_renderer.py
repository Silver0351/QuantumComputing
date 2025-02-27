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
        'sqrt': r'\sqrt'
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
