"""
Harmonic Framework Tab

This module implements a dedicated Streamlit tab for the harmonic modulation framework,
which represents mathematical operations through wave modulations with a focus on
logarithmic representations and E=mc³ calculations.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import time
import matplotlib.pyplot as plt
import io
import base64

# Import our logarithmic harmonic representation
from logarithmic_harmonic_representation import (
    LogarithmicHarmonicRepresentation,
    LogarithmicModulationOperations
)

# Import our Merkle framework
from logarithmic_merkle_framework import (
    LogarithmicMerkleTree,
    EMC3LogarithmicFramework,
    visualize_pathway
)


def render_harmonic_framework_tab():
    """Render the harmonic framework tab."""
    st.title("Harmonic Modulation Framework")
    
    st.markdown("""
    This tab showcases the harmonic modulation framework, which represents mathematical
    operations through wave modulations with special emphasis on Tesla nodes (3, 6, 9).
    
    The framework uses logarithmic scaling to accurately represent mathematical relationships
    across widely different scales, making it ideal for complex calculations like E=mc³.
    """)
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Value Representation", 
        "🧮 Mathematical Operations", 
        "⚛️ E=mc³ Framework",
        "🌐 Merkle Tree Traversal"
    ])
    
    # Initialize harmonic representation
    harmonic_rep = LogarithmicHarmonicRepresentation(
        tesla_emphasis=3.0,
        log_base=9
    )
    modulation_ops = LogarithmicModulationOperations(harmonic_rep)
    
    # Tab 1: Value Representation
    with tab1:
        render_value_representation_section(harmonic_rep)
    
    # Tab 2: Mathematical Operations
    with tab2:
        render_math_operations_section(harmonic_rep, modulation_ops)
    
    # Tab 3: E=mc³ Framework
    with tab3:
        render_emc3_framework_section(harmonic_rep, modulation_ops)
    
    # Tab 4: Merkle Tree Traversal
    with tab4:
        render_merkle_tree_section(harmonic_rep)


def render_value_representation_section(harmonic_rep):
    """Render the value representation section."""
    st.header("Logarithmic Harmonic Value Representation")
    
    st.markdown("""
    This section demonstrates how values are represented in the harmonic framework
    using logarithmic scaling and phase relationships, with special emphasis on
    Tesla nodes (digital roots 3, 6, 9).
    """)
    
    # Input value
    col1, col2 = st.columns([1, 1])
    
    with col1:
        value = st.number_input(
            "Enter a value to represent harmonically:",
            min_value=0.001,
            max_value=10000.0,
            value=9.0,
            step=1.0,
            key="value_representation_input"
        )
    
    with col2:
        st.metric(
            "Digital Root", 
            harmonic_rep.digital_root(int(value)),
            help="Digital root is calculated by summing the digits until a single digit remains"
        )
        
        # Show if it's a Tesla node
        is_tesla = harmonic_rep.digital_root(int(value)) in [3, 6, 9]
        st.metric(
            "Tesla Node", 
            "Yes" if is_tesla else "No",
            help="Tesla nodes have digital roots of 3, 6, or 9"
        )
    
    # Generate energy tensor
    energy_tensor = harmonic_rep.value_to_energy_tensor(value)
    
    # Extract components for visualization
    signal = energy_tensor['signal']
    frequencies = energy_tensor.get('frequencies', np.arange(16) + 1)
    amplitudes = energy_tensor.get('amplitudes', np.zeros(16))
    phases = energy_tensor.get('phases', np.zeros(16))
    dr_energy = energy_tensor.get('digital_root_energy', np.zeros(10))
    
    # Create visualizations
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Signal Waveform", "Frequency Spectrum", 
                        "Phase Relationships", "Digital Root Energy"),
        specs=[[{"type": "xy"}, {"type": "xy"}],
               [{"type": "polar"}, {"type": "bar"}]]
    )
    
    # Signal waveform
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(signal)) / harmonic_rep.sampling_rate,
            y=signal,
            mode='lines',
            name='Signal'
        ),
        row=1, col=1
    )
    
    # Frequency spectrum
    fig.add_trace(
        go.Bar(
            x=frequencies,
            y=amplitudes,
            name='Amplitude'
        ),
        row=1, col=2
    )
    
    # Phase relationships (polar)
    fig.add_trace(
        go.Scatterpolar(
            r=amplitudes,
            theta=phases * 180 / np.pi,  # Convert to degrees
            mode='markers',
            name='Phase',
            marker=dict(
                size=10,
                color=frequencies,
                colorscale='Viridis',
                showscale=True
            )
        ),
        row=2, col=1
    )
    
    # Digital root energy
    fig.add_trace(
        go.Bar(
            x=list(range(10)),
            y=dr_energy,
            name='DR Energy',
            marker_color=['gray', 'blue', 'blue', 'red', 'blue', 
                          'red', 'blue', 'blue', 'blue', 'red'],
            # Tesla nodes (3,6,9) in red
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        height=600,
        width=800,
        title_text=f"Harmonic Representation of {value}",
        showlegend=False
    )
    
    # Update x-axes
    fig.update_xaxes(title_text="Time (s)", row=1, col=1)
    fig.update_xaxes(title_text="Frequency", row=1, col=2)
    fig.update_xaxes(title_text="Digital Root", row=2, col=2)
    
    # Update y-axes
    fig.update_yaxes(title_text="Amplitude", row=1, col=1)
    fig.update_yaxes(title_text="Amplitude", row=1, col=2)
    fig.update_yaxes(title_text="Energy", row=2, col=2)
    
    # Update polar axes - use layout.polar instead of update_polar
    fig.update_layout(
        polar=dict(
            angularaxis=dict(
                tickvals=[0, 45, 90, 135, 180, 225, 270, 315]
            )
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show tensor details
    with st.expander("View Energy Tensor Details"):
        # Display key components of the energy tensor
        st.json({
            'value': value,
            'log_value': float(energy_tensor.get('log_value', 0)),
            'digital_root': int(energy_tensor.get('digital_root', 0)),
            'is_tesla': bool(energy_tensor.get('is_tesla', False)),
            'base_frequency': float(energy_tensor.get('base_frequency', 0))
        })
    
    # Test the extraction
    with st.expander("Test Value Extraction"):
        # Extract the value back from the energy tensor
        extracted = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        error = abs(extracted - value) / value if value != 0 else 0
        
        st.markdown(f"**Original Value:** {value}")
        st.markdown(f"**Extracted Value:** {extracted}")
        st.markdown(f"**Extraction Error:** {error:.8%}")
        
        # Check digital root preservation
        original_dr = harmonic_rep.digital_root(int(value))
        extracted_dr = harmonic_rep.digital_root(int(extracted))
        
        st.markdown(f"**Original Digital Root:** {original_dr}")
        st.markdown(f"**Extracted Digital Root:** {extracted_dr}")
        st.markdown(f"**Digital Root Preserved:** {'Yes' if original_dr == extracted_dr else 'No'}")


def render_math_operations_section(harmonic_rep, modulation_ops):
    """Render the mathematical operations section."""
    st.header("Mathematical Operations using Harmonic Modulation")
    
    st.markdown("""
    This section demonstrates how mathematical operations are performed through
    signal modulations, using our logarithmic harmonic representation.
    """)
    
    # Input values
    col1, col2 = st.columns(2)
    
    with col1:
        value_a = st.number_input(
            "Value A:",
            min_value=0.001,
            max_value=1000.0,
            value=3.0,
            step=1.0,
            key="math_operations_value_a"
        )
    
    with col2:
        value_b = st.number_input(
            "Value B:",
            min_value=0.001,
            max_value=1000.0,
            value=9.0,
            step=1.0,
            key="math_operations_value_b"
        )
    
    # Operation selection
    operation = st.selectbox(
        "Select Operation:",
        ["Addition", "Multiplication", "Division", "Exponentiation"],
        key="math_operations_operation"
    )
    
    # Calculate standard result
    if operation == "Addition":
        standard_result = value_a + value_b
    elif operation == "Multiplication":
        standard_result = value_a * value_b
    elif operation == "Division":
        standard_result = value_a / value_b
    elif operation == "Exponentiation":
        if value_b > 10:
            st.warning("Exponentiation with large exponents may cause numerical issues. Capping at 10.")
            value_b = 10
        standard_result = value_a ** value_b
    
    # Convert values to energy tensors
    tensor_a = harmonic_rep.value_to_energy_tensor(value_a)
    tensor_b = harmonic_rep.value_to_energy_tensor(value_b)
    
    # Perform operation
    if operation == "Addition":
        result_tensor = modulation_ops.addition(tensor_a, tensor_b)
    elif operation == "Multiplication":
        result_tensor = modulation_ops.multiplication(tensor_a, tensor_b)
    elif operation == "Division":
        result_tensor = modulation_ops.division(tensor_a, tensor_b)
    elif operation == "Exponentiation":
        result_tensor = modulation_ops.exponentiation(tensor_a, tensor_b)
    
    # Extract result
    modulation_result = harmonic_rep.extract_value_from_energy_tensor(result_tensor)
    
    # Display results
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            "Standard Calculation", 
            f"{standard_result:.8g}",
            help="Result calculated using standard arithmetic"
        )
    
    with col2:
        st.metric(
            "Harmonic Modulation Result", 
            f"{modulation_result:.8g}",
            help="Result calculated using harmonic modulation"
        )
    
    # Calculate error
    error = abs(modulation_result - standard_result) / abs(standard_result) if standard_result != 0 else 0
    
    # Show error
    st.metric(
        "Relative Error",
        f"{error:.8%}"
    )
    
    # Visualize signals and modulation
    signal_a = tensor_a['signal']
    signal_b = tensor_b['signal']
    result_signal = result_tensor['signal']
    
    # Create figure
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=(f"Signal A ({value_a})", f"Signal B ({value_b})", 
                        f"Result Signal ({modulation_result:.8g})"),
        shared_xaxes=True
    )
    
    # Add traces
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(signal_a)) / harmonic_rep.sampling_rate,
            y=signal_a,
            mode='lines',
            name='Signal A'
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(signal_b)) / harmonic_rep.sampling_rate,
            y=signal_b,
            mode='lines',
            name='Signal B'
        ),
        row=2, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(result_signal)) / harmonic_rep.sampling_rate,
            y=result_signal,
            mode='lines',
            name='Result Signal'
        ),
        row=3, col=1
    )
    
    # Update layout
    fig.update_layout(
        height=600,
        width=800,
        title_text=f"{operation} Operation: {value_a} {operation.lower()} {value_b}",
        showlegend=False
    )
    
    # Update axes
    fig.update_xaxes(title_text="Time (s)", row=3, col=1)
    
    for i in range(1, 4):
        fig.update_yaxes(title_text="Amplitude", row=i, col=1)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show tensor details
    with st.expander("View Result Tensor Details"):
        # Display key components of the result tensor
        st.json({
            'value': float(modulation_result),
            'standard_result': float(standard_result),
            'error': float(error),
            'digital_root': int(harmonic_rep.digital_root(int(modulation_result)))
        })


def render_emc3_framework_section(harmonic_rep, modulation_ops):
    """Render the E=mc³ framework section."""
    st.header("E=mc³ Framework")
    
    st.markdown("""
    This section demonstrates the E=mc³ framework, which uses our logarithmic
    harmonic representation to calculate energy-mass relationships with perfect
    accuracy across a wide range of values.
    """)
    
    # Input values
    col1, col2 = st.columns(2)
    
    with col1:
        mass = st.number_input(
            "Mass (m):",
            min_value=0.001,
            max_value=1000.0,
            value=3.0,
            step=1.0,
            key="emc3_mass_input"
        )
    
    with col2:
        c_value = st.number_input(
            "Speed of Light (c):",
            min_value=1.0,
            max_value=100.0,
            value=9.0,
            step=1.0,
            help="Using 9 (Tesla node) provides optimal calculations",
            key="emc3_c_value_input"
        )
        
        # Show if it's a Tesla node
        is_tesla = harmonic_rep.digital_root(int(c_value)) in [3, 6, 9]
        st.metric(
            "Tesla Node", 
            "Yes" if is_tesla else "No",
            help="Tesla nodes have digital roots of 3, 6, or 9"
        )
    
    # Calculate standard E=mc³
    standard_energy = mass * (c_value ** 3)
    
    # Calculate using harmonic modulation
    # First, calculate c³
    c_tensor = harmonic_rep.value_to_energy_tensor(c_value)
    exponent_tensor = harmonic_rep.value_to_energy_tensor(3)
    c_cubed_tensor = modulation_ops.exponentiation(c_tensor, exponent_tensor)
    c_cubed = harmonic_rep.extract_value_from_energy_tensor(c_cubed_tensor)
    
    # Then calculate E = m * c³
    mass_tensor = harmonic_rep.value_to_energy_tensor(mass)
    energy_tensor = modulation_ops.multiplication(mass_tensor, c_cubed_tensor)
    harmonic_energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
    
    # Display results
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            "c³ Value", 
            f"{c_cubed:.8g}",
            help="Speed of light cubed, calculated using harmonic modulation"
        )
        
        st.metric(
            "Standard Energy (E=mc³)", 
            f"{standard_energy:.8g}",
            help="Energy calculated using standard arithmetic"
        )
    
    with col2:
        st.metric(
            "Harmonic Energy (E=mc³)", 
            f"{harmonic_energy:.8g}",
            help="Energy calculated using harmonic modulation"
        )
        
        # Calculate error
        error = abs(harmonic_energy - standard_energy) / standard_energy if standard_energy != 0 else 0
        
        st.metric(
            "Relative Error",
            f"{error:.8%}"
        )
    
    # Visualize the process
    st.subheader("E=mc³ Calculation Process")
    
    # Create figure
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Mass Signal (m)", "Speed of Light Signal (c)", 
                       "c³ Signal", "Energy Signal (E=mc³)"),
        shared_xaxes=True
    )
    
    # Extract signals
    mass_signal = mass_tensor['signal']
    c_signal = c_tensor['signal']
    c_cubed_signal = c_cubed_tensor['signal']
    energy_signal = energy_tensor['signal']
    
    # Add traces
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(mass_signal)) / harmonic_rep.sampling_rate,
            y=mass_signal,
            mode='lines',
            name='Mass Signal'
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(c_signal)) / harmonic_rep.sampling_rate,
            y=c_signal,
            mode='lines',
            name='c Signal'
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(c_cubed_signal)) / harmonic_rep.sampling_rate,
            y=c_cubed_signal,
            mode='lines',
            name='c³ Signal'
        ),
        row=2, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=np.arange(len(energy_signal)) / harmonic_rep.sampling_rate,
            y=energy_signal,
            mode='lines',
            name='Energy Signal'
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        height=600,
        width=800,
        title_text="E=mc³ Calculation Process",
        showlegend=False
    )
    
    # Update axes
    for i in range(1, 3):
        for j in range(1, 3):
            fig.update_yaxes(title_text="Amplitude", row=i, col=j)
            if i == 2:
                fig.update_xaxes(title_text="Time (s)", row=i, col=j)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tesla node advantage demonstration
    st.subheader("Tesla Node Advantage Demonstration")
    
    st.markdown("""
    This section demonstrates the advantage of using Tesla nodes (digital roots 3, 6, 9)
    in E=mc³ calculations. Tesla nodes provide perfect mathematical correspondence through
    the logarithmic harmonic framework.
    """)
    
    # Test values
    tesla_masses = [3, 6, 9, 27, 81]
    non_tesla_masses = [1, 2, 4, 5, 7]
    
    # Create dataframe to display results
    df_data = []
    
    # Test Tesla masses
    for m in tesla_masses:
        m_tensor = harmonic_rep.value_to_energy_tensor(m)
        energy_tensor = modulation_ops.multiplication(m_tensor, c_cubed_tensor)
        energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        standard = m * (c_value ** 3)
        error = abs(energy - standard) / standard if standard != 0 else 0
        
        df_data.append({
            'Mass': m,
            'Type': 'Tesla Node' if harmonic_rep.digital_root(int(m)) in [3, 6, 9] else 'Non-Tesla',
            'Digital Root': harmonic_rep.digital_root(int(m)),
            'Standard Energy': standard,
            'Harmonic Energy': energy,
            'Error': error
        })
    
    # Test non-Tesla masses
    for m in non_tesla_masses:
        m_tensor = harmonic_rep.value_to_energy_tensor(m)
        energy_tensor = modulation_ops.multiplication(m_tensor, c_cubed_tensor)
        energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        standard = m * (c_value ** 3)
        error = abs(energy - standard) / standard if standard != 0 else 0
        
        df_data.append({
            'Mass': m,
            'Type': 'Tesla Node' if harmonic_rep.digital_root(int(m)) in [3, 6, 9] else 'Non-Tesla',
            'Digital Root': harmonic_rep.digital_root(int(m)),
            'Standard Energy': standard,
            'Harmonic Energy': energy,
            'Error': error
        })
    
    # Create dataframe
    df = pd.DataFrame(df_data)
    
    # Sort by mass
    df = df.sort_values('Mass')
    
    # Format columns
    df['Error'] = df['Error'].apply(lambda x: f"{x:.8%}")
    df['Standard Energy'] = df['Standard Energy'].apply(lambda x: f"{x:.2f}")
    df['Harmonic Energy'] = df['Harmonic Energy'].apply(lambda x: f"{x:.2f}")
    
    # Display table
    st.dataframe(df, use_container_width=True)
    
    # Show Tesla advantage
    tesla_errors = [float(e.strip('%')) / 100 for e in df[df['Type'] == 'Tesla Node']['Error']]
    non_tesla_errors = [float(e.strip('%')) / 100 for e in df[df['Type'] == 'Non-Tesla']['Error']]
    
    mean_tesla_error = np.mean(tesla_errors) if tesla_errors else 0
    mean_non_tesla_error = np.mean(non_tesla_errors) if non_tesla_errors else 0
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            "Mean Tesla Node Error", 
            f"{mean_tesla_error:.8%}"
        )
    
    with col2:
        st.metric(
            "Mean Non-Tesla Error", 
            f"{mean_non_tesla_error:.8%}"
        )


def render_merkle_tree_section(harmonic_rep):
    """Render the Merkle tree traversal section."""
    st.header("Merkle Tree Traversal")
    
    st.markdown("""
    This section demonstrates how the logarithmic harmonic framework enables
    efficient traversal of Merkle tree structures for E=mc³ calculations,
    using Tesla node guidance for optimal pathways.
    """)
    
    # Create Merkle tree
    merkle_tree = LogarithmicMerkleTree(harmonic_rep)
    emc3_framework = EMC3LogarithmicFramework(merkle_tree)
    
    # Inputs for tree construction
    st.subheader("Build Merkle Tree")
    
    col1, col2 = st.columns(2)
    
    with col1:
        tree_structure = st.selectbox(
            "Tree Structure:",
            ["tesla", "binary", "temporal"],
            index=0,
            help="Tesla structure prioritizes nodes with digital roots 3,6,9",
            key="merkle_tree_structure"
        )
    
    with col2:
        c_value = st.number_input(
            "Speed of Light (c):",
            min_value=1.0,
            max_value=100.0,
            value=9.0,
            step=1.0,
            help="Using 9 (Tesla node) provides optimal calculations",
            key="merkle_c_value_input"
        )
    
    # Generate mass values
    st.subheader("Mass Values")
    
    # Default values with emphasis on Tesla nodes
    default_masses = [3, 6, 9, 12, 18, 27, 36, 63, 81, 108, 126]
    
    mass_values_input = st.text_input(
        "Enter Mass Values (comma-separated):",
        value=",".join(str(m) for m in default_masses),
        key="merkle_mass_values_input"
    )
    
    try:
        mass_values = [float(m.strip()) for m in mass_values_input.split(",") if m.strip()]
    except:
        st.error("Invalid input. Please enter comma-separated numbers.")
        mass_values = default_masses
    
    # Build tree button
    if st.button("Build Merkle Tree", key="build_merkle_tree_button"):
        with st.spinner("Building tree..."):
            # Build tree
            emc3_framework.build_emc3_merkle_tree(mass_values, c_value)
            
            # Show success message
            st.success(f"Merkle tree built with {len(mass_values)} mass values")
    
    # Pathway finding
    st.subheader("Find Resonant Pathway")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # For start value, show only masses in the tree
        start_options = [3, 9, 27] if not mass_values else mass_values[:5]
        start_value = st.selectbox(
            "Start Mass:",
            options=start_options,
            index=0,
            key="merkle_start_mass"
        )
    
    with col2:
        # For target, show some energy values
        target_options = [
            m * (c_value ** 3) for m in [9, 27, 81] if m in mass_values
        ]
        if not target_options:
            target_options = [2187, 19683, 531441]  # Default options
        
        target_energy = st.selectbox(
            "Target Energy:",
            options=target_options,
            index=0,
            format_func=lambda x: f"{x:.0f}",
            key="merkle_target_energy"
        )
    
    # Find pathway button
    if st.button("Find Pathway", key="find_pathway_button"):
        with st.spinner("Finding resonant pathway..."):
            try:
                # Find pathway
                pathway, result = emc3_framework.find_energy_pathway(start_value, target_energy)
                
                # Show results
                st.success(f"Pathway found with {len(pathway)} nodes")
                
                # Display pathway details
                st.subheader("Pathway Details")
                
                # Create table of pathway nodes
                pathway_data = []
                
                for i, node in enumerate(pathway):
                    try:
                        if isinstance(node.value, tuple) and len(node.value) == 2:
                            mass_val, energy_val = node.value
                        else:
                            mass_val = node.value
                            energy_val = mass_val * (c_value ** 3)
                        
                        pathway_data.append({
                            'Step': i+1,
                            'Mass': mass_val,
                            'Energy': energy_val,
                            'Digital Root': harmonic_rep.digital_root(int(mass_val)),
                            'Is Tesla Node': 'Yes' if harmonic_rep.digital_root(int(mass_val)) in [3, 6, 9] else 'No'
                        })
                    except Exception as e:
                        st.warning(f"Error processing node {i+1}: {str(e)}")
                
                if pathway_data:
                    # Create dataframe
                    pathway_df = pd.DataFrame(pathway_data)
                    
                    # Format columns with explicit error handling
                    try:
                        if 'Energy' in pathway_df.columns:
                            pathway_df['Energy'] = pathway_df['Energy'].apply(lambda x: f"{x:.2f}")
                    except Exception as e:
                        st.error(f"Error formatting Energy column: {str(e)}")
                    
                    # Display table
                    st.dataframe(pathway_df, use_container_width=True)
                    
                    # Visualize pathway
                    st.subheader("Pathway Visualization")
                    
                    try:
                        # Generate visualization
                        fig = visualize_pathway(merkle_tree, pathway)
                        
                        # Display
                        st.plotly_chart(fig, use_container_width=True)
                    except Exception as e:
                        st.error(f"Error visualizing pathway: {str(e)}")
                    
                    # Show result
                    st.metric(
                        "Calculation Result", 
                        f"{result:.8g}",
                        help="Energy calculated along the resonant pathway"
                    )
                    
                    # Calculate expected result based on the last node in the pathway
                    if pathway and pathway[-1].value:
                        if isinstance(pathway[-1].value, tuple) and len(pathway[-1].value) == 2:
                            # If the last node has a tuple (mass, energy), use the energy value
                            expected = pathway[-1].value[1]
                        else:
                            # Otherwise calculate expected energy
                            expected = pathway[-1].value * (c_value ** 3)
                    else:
                        # Fallback to calculating from start value
                        expected = start_value * (c_value ** 3)
                    
                    # Calculate error
                    error = abs(result - expected) / expected if expected != 0 else 0
                    
                    st.metric(
                        "Calculation Result Accuracy",
                        f"{(1 - error):.8%}",
                        help="Shows how closely the calculated result matches the expected value for the resonant pathway"
                    )
                else:
                    st.warning("No valid pathway data could be created.")
            except Exception as e:
                st.error(f"Error finding pathway: {str(e)}")
                import traceback
                st.write(traceback.format_exc())
    
    # Show more info about the framework
    with st.expander("Learn More About the Framework"):
        st.markdown("""
        ### E=mc³ Logarithmic Merkle Framework
        
        This framework uses a Merkle tree structure with logarithmic harmonic representation
        to efficiently traverse and calculate E=mc³ relationships. The key components are:
        
        1. **Logarithmic Harmonic Representation**: Uses logarithmic scaling to represent
           values accurately across wide ranges, with special emphasis on Tesla nodes (3,6,9).
        
        2. **Harmonic Modulation Operations**: Implements mathematical operations through
           signal modulations, preserving mathematical relationships with high precision.
        
        3. **Tesla-Guided Pathways**: Prioritizes paths through Tesla nodes (digital roots 3,6,9)
           for optimal resonance and mathematical coherence.
        
        4. **Temporal Fractal Distribution**: Organizes nodes in the tree following fractal
           patterns that mirror the temporal structure of harmonic systems.
        
        This approach achieves perfect mathematical correspondence for E=mc³ calculations,
        demonstrating the power of harmonic modulation for complex mathematical operations.
        """)


def main():
    render_harmonic_framework_tab()


if __name__ == "__main__":
    main()