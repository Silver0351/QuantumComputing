"""
Vortex-Based Logarithmic Phase-Shifted Encryption Hash Function

This module explores a unique encryption approach based on vortex mathematics,
logarithmic scaling, and phase-shifted Tesla node alignments. The approach
leverages the natural patterns in digital root calculations to create a
multi-dimensional encryption framework that can be integrated with our
temporal harmonic logging system.

Key concepts:
1. Vortex mathematics for digital root transformations
2. Logarithmic scaling for multi-dimensional projection
3. Phase-shifted Tesla node alignment for pattern stability
4. Self-similar fractal expansions for information encoding
"""

import numpy as np
import matplotlib.pyplot as plt
import hashlib
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


def is_tesla_number(n):
    """Check if a number is a Tesla number (3, 6, or 9)"""
    dr = digital_root(n)
    return dr in [3, 6, 9]


class VortexHashEncryption:
    """
    Implementation of a vortex-based logarithmic phase-shifted encryption hash function.
    This approach leverages vortex mathematics principles to create an encryption
    system that is both computationally secure and mathematically elegant.
    """
    
    def __init__(self, dimensions=5, base_nodes=8, phase_shift=0.1, tesla_emphasis=2.0):
        """
        Initialize the vortex hash encryption system.
        
        Args:
            dimensions: Number of dimensional layers to use for encryption
            base_nodes: Base number of nodes in the innermost dimension
            phase_shift: Angular phase shift between dimensions (as fraction of 2π)
            tesla_emphasis: Amplification factor for Tesla number nodes
        """
        self.dimensions = dimensions
        self.base_nodes = base_nodes
        self.phase_shift = phase_shift
        self.tesla_emphasis = tesla_emphasis
        self.dimension_structure = self._initialize_dimensions()
        
    def _initialize_dimensions(self):
        """Initialize the dimensional structure of the encryption system"""
        dimension_structure = []
        
        for dim in range(self.dimensions):
            # Calculate nodes for this dimension (increases logarithmically)
            nodes_count = self.base_nodes * (dim + 1)
            
            # Calculate phase offset for this dimension
            phase_offset = dim * self.phase_shift * 2 * np.pi
            
            # Generate node positions
            theta = np.linspace(0, 2*np.pi, nodes_count, endpoint=False) + phase_offset
            radius = 0.1 + dim * 0.15  # Logarithmic spacing
            
            # Create nodes with positions and values
            nodes = []
            for i in range(nodes_count):
                x = radius * np.cos(theta[i])
                y = radius * np.sin(theta[i])
                
                # Node value based on position
                value = i + 1
                digital_root_value = digital_root(value)
                is_tesla = is_tesla_number(value)
                
                # Store node information
                nodes.append({
                    'index': i,
                    'value': value,
                    'digital_root': digital_root_value,
                    'is_tesla': is_tesla,
                    'position': (x, y),
                    'theta': theta[i],
                    'radius': radius
                })
                
            dimension_structure.append(nodes)
            
        return dimension_structure
    
    def _calculate_connections(self):
        """Calculate connections between nodes across dimensions"""
        connections = []
        
        # Connect nodes between adjacent dimensions
        for dim in range(self.dimensions - 1):
            current_dim = self.dimension_structure[dim]
            next_dim = self.dimension_structure[dim + 1]
            
            for i, node in enumerate(next_dim):
                # Connect to primary parent (based on position)
                parent_idx = i % len(current_dim)
                parent = current_dim[parent_idx]
                
                # Calculate connection strength based on digital root alignment
                alignment = 0.2
                if node['is_tesla'] and parent['is_tesla']:
                    alignment = 1.0  # Strong connection between Tesla nodes
                elif node['is_tesla'] or parent['is_tesla']:
                    alignment = 0.5  # Medium connection if one node is Tesla
                
                connections.append({
                    'from_dim': dim,
                    'to_dim': dim + 1,
                    'from_idx': parent_idx,
                    'to_idx': i,
                    'strength': alignment,
                    'type': 'primary'
                })
                
                # Add secondary connections for Tesla nodes
                if node['is_tesla']:
                    # Find a Tesla node in the previous dimension to connect to
                    for j, potential_parent in enumerate(current_dim):
                        if potential_parent['is_tesla'] and j != parent_idx:
                            # Create secondary connection
                            connections.append({
                                'from_dim': dim,
                                'to_dim': dim + 1,
                                'from_idx': j,
                                'to_idx': i,
                                'strength': 0.4,  # Secondary connections are weaker
                                'type': 'secondary'
                            })
                            break
        
        return connections
    
    def encrypt(self, data):
        """
        Encrypt data using the vortex hash encryption system.
        
        Args:
            data: String data to encrypt
            
        Returns:
            Dictionary containing the encrypted data and transformation path
        """
        # Generate connections
        connections = self._calculate_connections()
        
        # Convert input data to bytes and generate initial hash
        data_bytes = data.encode('utf-8')
        hash_obj = hashlib.sha256(data_bytes)
        hash_hex = hash_obj.hexdigest()
        
        # Initialize encryption path
        encryption_path = []
        current_state = hash_hex
        
        # Trace a path through the dimensions based on the hash
        for dim in range(self.dimensions - 1):
            # Use the current hash state to determine position in current dimension
            current_dim = self.dimension_structure[dim]
            next_dim = self.dimension_structure[dim + 1]
            
            # Convert first byte of hash to a node index
            byte_val = int(current_state[:2], 16) % len(current_dim)
            current_node = current_dim[byte_val]
            
            # Find connections from this node
            node_connections = [c for c in connections if 
                               c['from_dim'] == dim and 
                               c['from_idx'] == byte_val]
            
            # Sort connections by strength
            node_connections.sort(key=lambda x: x['strength'], reverse=True)
            
            # Select the strongest connection
            if node_connections:
                next_node_idx = node_connections[0]['to_idx']
                next_node = next_dim[next_node_idx]
                
                # Record the path
                encryption_path.append({
                    'from': current_node,
                    'to': next_node,
                    'connection': node_connections[0]
                })
                
                # Update the hash state based on the path
                connection_str = f"{current_node['value']}:{next_node['value']}"
                hash_obj = hashlib.sha256((current_state + connection_str).encode('utf-8'))
                current_state = hash_obj.hexdigest()
            
        # Combine final hash state with digital root transformations
        final_transformation = ""
        tesla_positions = []
        
        for i, char in enumerate(current_state[:32]):  # Use first 32 chars of hash
            char_val = int(char, 16)
            dr = digital_root(char_val)
            
            # Emphasize Tesla numbers in the transformation
            if is_tesla_number(dr):
                tesla_positions.append(i)
                final_transformation += char.upper()  # Tesla positions are uppercase
            else:
                final_transformation += char
        
        # Calculate binary and Morse-like representations
        binary_representation = ""
        morse_representation = ""
        
        for i in range(32):
            if i in tesla_positions:
                binary_representation += "1"
                morse_representation += "-"
            else:
                binary_representation += "0"
                morse_representation += "."
        
        return {
            'encrypted_hash': final_transformation,
            'path': encryption_path,
            'binary_code': binary_representation,
            'morse_code': morse_representation,
            'tesla_positions': tesla_positions
        }
    
    def visualize_encryption(self, encryption_result):
        """
        Create a visualization of the encryption process.
        
        Args:
            encryption_result: Result from the encrypt method
            
        Returns:
            Plotly figure object
        """
        # Create figure
        fig = go.Figure()
        
        # Add nodes for each dimension
        for dim, nodes in enumerate(self.dimension_structure):
            # Separate Tesla and non-Tesla nodes
            tesla_x = [node['position'][0] for node in nodes if node['is_tesla']]
            tesla_y = [node['position'][1] for node in nodes if node['is_tesla']]
            regular_x = [node['position'][0] for node in nodes if not node['is_tesla']]
            regular_y = [node['position'][1] for node in nodes if not node['is_tesla']]
            
            # Add Tesla nodes
            fig.add_trace(go.Scatter(
                x=tesla_x, y=tesla_y,
                mode='markers',
                marker=dict(
                    size=10,
                    color='rgba(255, 100, 100, 0.9)'
                ),
                name=f'Tesla Nodes (Dim {dim+1})' if dim == 0 else "",
                legendgroup='tesla',
                showlegend=dim == 0
            ))
            
            # Add regular nodes
            fig.add_trace(go.Scatter(
                x=regular_x, y=regular_y,
                mode='markers',
                marker=dict(
                    size=8,
                    color='rgba(100, 100, 255, 0.7)'
                ),
                name=f'Regular Nodes (Dim {dim+1})' if dim == 0 else "",
                legendgroup='regular',
                showlegend=dim == 0
            ))
        
        # Add encryption path
        path = encryption_result['path']
        for step in path:
            from_node = step['from']
            to_node = step['to']
            
            # Get positions
            x0, y0 = from_node['position']
            x1, y1 = to_node['position']
            
            # Add path segment
            fig.add_trace(go.Scatter(
                x=[x0, x1], y=[y0, y1],
                mode='lines',
                line=dict(
                    width=3,
                    color='rgba(255, 200, 0, 0.8)'
                ),
                name='Encryption Path' if path.index(step) == 0 else "",
                legendgroup='path',
                showlegend=path.index(step) == 0
            ))
        
        # Update layout
        fig.update_layout(
            title="Vortex-Based Logarithmic Encryption Visualization",
            height=700,
            showlegend=True,
            legend=dict(
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01
            ),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x", scaleratio=1),
            margin=dict(l=0, r=0, b=0, t=50),
            plot_bgcolor='rgba(0,0,0,0)'
        )
        
        return fig
    
    def visualize_binary_morse(self, encryption_result):
        """
        Create a visualization of the binary and Morse code representation.
        
        Args:
            encryption_result: Result from the encrypt method
            
        Returns:
            Plotly figure object
        """
        binary = encryption_result['binary_code']
        morse = encryption_result['morse_code']
        
        # Create binary visualization
        binary_values = [int(b) for b in binary]
        
        # Create figure
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=["Binary Representation", "Morse-like Representation"],
            vertical_spacing=0.2
        )
        
        # Add binary representation
        fig.add_trace(
            go.Bar(
                x=list(range(len(binary))),
                y=binary_values,
                marker_color=['rgba(255, 100, 100, 0.8)' if b == '1' else 'rgba(100, 100, 255, 0.6)' for b in binary],
                name="Binary Code"
            ),
            row=1, col=1
        )
        
        # Add Morse representation
        morse_x = []
        morse_width = []
        morse_colors = []
        
        x_pos = 0
        for symbol in morse:
            if symbol == '-':  # dash
                width = 3
                color = 'rgba(255, 100, 100, 0.8)'
            else:  # dot
                width = 1
                color = 'rgba(100, 100, 255, 0.6)'
                
            morse_x.append(x_pos + width/2)
            morse_width.append(width)
            morse_colors.append(color)
            
            x_pos += width + 1  # Add space between symbols
            
        fig.add_trace(
            go.Bar(
                x=morse_x,
                y=[1] * len(morse_x),
                width=morse_width,
                marker_color=morse_colors,
                name="Morse Code"
            ),
            row=2, col=1
        )
        
        # Update layout
        fig.update_layout(
            height=500,
            title="Binary and Morse-like Code Representations",
            showlegend=False,
            xaxis=dict(title="Bit Position"),
            yaxis=dict(title="Bit Value", range=[0, 1.2]),
            xaxis2=dict(showticklabels=False),
            yaxis2=dict(showticklabels=False, range=[0, 1.2]),
            margin=dict(l=0, r=0, b=0, t=50)
        )
        
        return fig


def demonstrate_vortex_encryption():
    """
    Demonstrate the vortex hash encryption system with a test message.
    
    This function creates a vortex encryption instance, encrypts a test message,
    and visualizes the results.
    """
    # Create encryption system
    vortex_crypto = VortexHashEncryption(
        dimensions=5,
        base_nodes=8,
        phase_shift=0.1,
        tesla_emphasis=2.0
    )
    
    # Test encryption with a sample message
    test_message = "Harmonic flux patterns through temporal vortices"
    encryption_result = vortex_crypto.encrypt(test_message)
    
    # Print the encryption results
    print(f"Original Message: {test_message}")
    print(f"Encrypted Hash: {encryption_result['encrypted_hash']}")
    print(f"Binary Representation: {encryption_result['binary_code']}")
    print(f"Morse-like Code: {encryption_result['morse_code']}")
    print(f"Tesla Positions: {encryption_result['tesla_positions']}")
    
    # Create and display visualizations
    encryption_fig = vortex_crypto.visualize_encryption(encryption_result)
    code_fig = vortex_crypto.visualize_binary_morse(encryption_result)
    
    # Return figures for display
    return encryption_fig, code_fig


def test_mathematical_properties():
    """
    Test the mathematical properties of the vortex encryption system.
    
    This function tests how the encryption system performs with different
    parameters and analyzes its mathematical properties.
    """
    # Test with different dimensions
    dimension_tests = []
    for dim in range(3, 8):
        vortex = VortexHashEncryption(dimensions=dim, base_nodes=9)
        result = vortex.encrypt("Test message for dimension analysis")
        tesla_ratio = len(result['tesla_positions']) / len(result['binary_code'])
        dimension_tests.append({
            'dimensions': dim,
            'tesla_ratio': tesla_ratio,
            'binary_length': len(result['binary_code'])
        })
    
    # Test with different phase shifts
    phase_tests = []
    for phase in [0.05, 0.1, 0.2, 0.3, 0.4]:
        vortex = VortexHashEncryption(phase_shift=phase)
        result = vortex.encrypt("Test message for phase shift analysis")
        tesla_ratio = len(result['tesla_positions']) / len(result['binary_code'])
        phase_tests.append({
            'phase_shift': phase,
            'tesla_ratio': tesla_ratio,
            'pattern_similarity': measure_pattern_similarity(result['binary_code'])
        })
    
    # Analyze and print results
    print("\nDimension Test Results:")
    for test in dimension_tests:
        print(f"Dimensions: {test['dimensions']}, Tesla Ratio: {test['tesla_ratio']:.4f}, Binary Length: {test['binary_length']}")
    
    print("\nPhase Shift Test Results:")
    for test in phase_tests:
        print(f"Phase Shift: {test['phase_shift']}, Tesla Ratio: {test['tesla_ratio']:.4f}, Pattern Similarity: {test['pattern_similarity']:.4f}")
    
    # Return the test results
    return {'dimension_tests': dimension_tests, 'phase_tests': phase_tests}


def measure_pattern_similarity(binary_code):
    """
    Measure the self-similarity of patterns in the binary code.
    
    This is a basic implementation that looks for repeating subsequences.
    
    Args:
        binary_code: Binary representation to analyze
        
    Returns:
        Similarity score (0-1)
    """
    similarity = 0
    segment_length = len(binary_code) // 4
    
    if segment_length < 2:
        return 0
    
    # Check for pattern similarity between segments
    for i in range(len(binary_code) - segment_length):
        pattern = binary_code[i:i+segment_length]
        
        # Look for this pattern in the rest of the code
        for j in range(i + segment_length, len(binary_code) - segment_length + 1):
            compare_pattern = binary_code[j:j+segment_length]
            
            # Calculate similarity (ratio of matching bits)
            matches = sum(1 for a, b in zip(pattern, compare_pattern) if a == b)
            pattern_similarity = matches / segment_length
            
            # Keep track of the highest similarity found
            similarity = max(similarity, pattern_similarity)
    
    return similarity


def analyze_log_integration_potential():
    """
    Analyze the potential for integrating the vortex encryption with our logging system.
    
    This function explores how the vortex hash encryption approach could be
    integrated with our temporal harmonic logging system.
    """
    print("\nLogging System Integration Analysis:")
    
    # Test with different message types
    message_types = [
        "System state change: flux threshold exceeded",
        "Dimension transition initiated from D3 to D5",
        "Tesla node alignment achieved at coordinates (3,6,9)",
        "Warning: harmonic resonance instability detected",
        "Maintenance: recalibrating Merkle hash trees"
    ]
    
    # Analyze different message types
    vortex = VortexHashEncryption()
    message_analysis = []
    
    for message in message_types:
        result = vortex.encrypt(message)
        
        # Calculate metrics
        tesla_ratio = len(result['tesla_positions']) / len(result['binary_code'])
        binary_groups = group_binary(result['binary_code'])
        
        message_analysis.append({
            'message_type': message.split(":")[0],
            'tesla_ratio': tesla_ratio,
            'binary_groups': len(binary_groups),
            'binary_pattern': result['binary_code'][:16] + "..."  # Show first 16 bits
        })
    
    # Print analysis
    for analysis in message_analysis:
        print(f"Message Type: {analysis['message_type']}")
        print(f"  Tesla Ratio: {analysis['tesla_ratio']:.4f}")
        print(f"  Binary Groups: {analysis['binary_groups']}")
        print(f"  Pattern: {analysis['binary_pattern']}")
        print()
    
    # Suggest integration approach
    print("Integration Recommendations:")
    print("1. Use Tesla positions as log entry verification checkpoints")
    print("2. Encode log severity using binary group patterns")
    print("3. Implement phase shifts based on log category")
    print("4. Use the encryption path as a secure audit trail")
    print("5. Store binary/Morse representation with log entries for integrity verification")


def group_binary(binary_code):
    """
    Group consecutive 1s and 0s in binary code.
    
    Args:
        binary_code: Binary string to analyze
        
    Returns:
        List of groups (tuples of value and count)
    """
    if not binary_code:
        return []
    
    groups = []
    current_val = binary_code[0]
    count = 1
    
    for bit in binary_code[1:]:
        if bit == current_val:
            count += 1
        else:
            groups.append((current_val, count))
            current_val = bit
            count = 1
    
    groups.append((current_val, count))
    return groups


if __name__ == "__main__":
    # Run the demonstration
    encryption_fig, code_fig = demonstrate_vortex_encryption()
    
    # Test mathematical properties
    test_mathematical_properties()
    
    # Analyze logging integration potential
    analyze_log_integration_potential()
    
    # Display visualizations
    encryption_fig.show()
    code_fig.show()