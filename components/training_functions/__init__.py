"""
Training functions module initialization.
This module contains various training functions for different components
of the quantum computational framework.
"""

# Import training functions for Differential Coupling OAM
from components.training_functions.differential_coupling_oam_training import (
    run_differential_coupling_oam_training,
    run_differential_coupling_oam_mathematical_proofs_training,
    generate_differential_coupling_oam_training_report
)

# Export the functions
__all__ = [
    'run_differential_coupling_oam_training',
    'run_differential_coupling_oam_mathematical_proofs_training',
    'generate_differential_coupling_oam_training_report'
]