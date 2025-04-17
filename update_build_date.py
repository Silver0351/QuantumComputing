import re

new_build_date = '''April 17, 2025 (with Logarithmic Quantum Gravity Module, Fractal Convergence Framework, Time Dilation Factor Optimization, Tesla-Quantum Correlation Analysis, Special Radius Detection, Euler-Tesla Number Alignment, Preemptive Fractal Computing, Autonomous Systems Integration, Human-Machine Interface, Multi-Tiered AI Serial Agents, Byzantine Fault Tolerance (5/9 node), Fractal DR9 Integration System, System-Wide Integration, Temporal Hierarchical Log, Holistic Vortex Oscillation System, Digital Root 9 Alignment, WOW Signal Triple Nested Mod 9 Mathematics, Camelot Harmonic Integration, Harmonic Origin Chart, Tesla\'s 369 Hexagram Integration, Apollonian Gasket Byzantine Fault Tolerance Enhancement, Apollonian Gasket Inductive Tunneling, Enhanced Holographic Visualization, Tennis Racket Theorem Spectral Transitions, and Energy Oscillation Model)'''

with open('components/downloads_manager.py', 'r') as file:
    content = file.read()

# Replace all build dates for version 7.1.0
pattern = r'build_version = "7.1.0"\s+build_date = ".*?"'
replacement = f'build_version = "7.1.0"\n    build_date = "{new_build_date}"'
new_content = re.sub(pattern, replacement, content)

with open('components/downloads_manager.py', 'w') as file:
    file.write(new_content)

print("Build dates updated successfully.")
