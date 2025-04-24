"""
AI Training JSON Modules Package.

This package contains the JSON modules used for specific training tasks.
Each module provides specialized training questions and answers for different aspects of the system.
"""

# Import the question functions
from .fractal_calculus_questions import (
    get_fractal_calculus_questions,
    get_fractal_calculus_total_iterations
)

from .fractal_string_convergence_questions import (
    get_fractal_string_convergence_questions,
    get_fractal_string_convergence_total_iterations
)

from .sequential_development_questions import (
    get_sequential_development_questions,
    get_sequential_development_total_iterations
)

from .fractal_cymatic_blending_questions import (
    get_fractal_cymatic_blending_questions,
    get_fractal_cymatic_blending_total_iterations
)

# Export all question functions
__all__ = [
    'get_fractal_calculus_questions',
    'get_fractal_calculus_total_iterations',
    'get_fractal_string_convergence_questions',
    'get_fractal_string_convergence_total_iterations',
    'get_sequential_development_questions',
    'get_sequential_development_total_iterations',
    'get_fractal_cymatic_blending_questions',
    'get_fractal_cymatic_blending_total_iterations'
]