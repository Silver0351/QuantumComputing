"""
Hexagonal Möbius Temporal Cryptography System
Dynamic hash evolution through hexagonal lattice tessellation and binary wave modulation
"""

import numpy as np
import hashlib
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.patches import RegularPolygon
from mpl_toolkits.mplot3d import Axes3D
import json
from datetime import datetime
import os
from scipy.spatial import Voronoi, voronoi_plot_2d
from scipy.fft import fft, ifft
import networkx as nx

class HexagonalMobiusTemporalCrypto:
    def __init__(self):
        # Hexagonal lattice parameters
        self.hex_radius = 1.0
        self.lattice_size = 7  # 7x7 hexagonal grid
        
        # Möbius parameters
        self.mobius_twists = 3
        self.torus_R = 3.0
        self.torus_r = 1.0
        
        # Temporal parameters
        self.time_steps = 100
        self.temporal_frequency = 2 * np.pi / self.time_steps
        
        # Binary wave parameters
        self.binary_modulation_depth = 0.3
        self.sine_backbone_frequency = 0.1
        
        # Cryptographic state
        self.lattice_state = {}
        self.temporal_evolution = []
        self.dynamic_keys = []
        
    def generate_hexagonal_lattice(self):
        """Generate hexagonal lattice coordinates"""
        hex_coords = []
        
        # Generate honeycomb pattern
        for q in range(-self.lattice_size, self.lattice_size + 1):
            for r in range(-self.lattice_size, self.lattice_size + 1):
                if abs(q + r) <= self.lattice_size:
                    # Axial to cartesian conversion
                    x = self.hex_radius * (3/2 * q)
                    y = self.hex_radius * (np.sqrt(3)/2 * q + np.sqrt(3) * r)
                    hex_coords.append((q, r, x, y))
        
        return hex_coords
    
    def hash_to_binary_wave(self, hash_value):
        """Convert hash to binary wave representation"""
        # Convert hash to binary
        binary = bin(int(hash_value[:16], 16))[2:].zfill(64)
        
        # Create wave from binary data
        wave = np.array([int(b) for b in binary])
        
        # Apply sine modulation
        t = np.linspace(0, 2*np.pi, len(wave))
        sine_backbone = np.sin(self.sine_backbone_frequency * t)
        
        # Modulate binary with sine
        modulated_wave = wave + self.binary_modulation_depth * sine_backbone
        
        return modulated_wave, binary
    
    def get_hex_neighbors(self, q, r):
        """Get 6 hexagonal neighbors"""
        neighbors = [
            (q+1, r), (q+1, r-1), (q, r-1),
            (q-1, r), (q-1, r+1), (q, r+1)
        ]
        return neighbors
    
    def initialize_lattice_with_hash(self, initial_hash):
        """Initialize hexagonal lattice with hash values"""
        hex_coords = self.generate_hexagonal_lattice()
        
        # Initialize center with target hash
        center_idx = len(hex_coords) // 2
        self.lattice_state = {}
        
        for i, (q, r, x, y) in enumerate(hex_coords):
            if i == center_idx:
                # Center gets the initial hash
                self.lattice_state[(q, r)] = {
                    'hash': initial_hash,
                    'x': x,
                    'y': y,
                    'binary_wave': self.hash_to_binary_wave(initial_hash)[0]
                }
            else:
                # Generate related hashes for neighbors
                offset = abs(q) + abs(r) + abs(q+r)
                neighbor_data = initial_hash + str(offset)
                neighbor_hash = hashlib.sha256(neighbor_data.encode()).hexdigest()
                
                self.lattice_state[(q, r)] = {
                    'hash': neighbor_hash,
                    'x': x,
                    'y': y,
                    'binary_wave': self.hash_to_binary_wave(neighbor_hash)[0]
                }
    
    def mobius_transform_lattice(self, time_step):
        """Apply Möbius transformation to lattice based on time"""
        transformed_state = {}
        
        for (q, r), data in self.lattice_state.items():
            # Map to toroidal coordinates
            u = (data['x'] / (2 * self.hex_radius * self.lattice_size) + 0.5) * 2 * np.pi
            v = (data['y'] / (2 * self.hex_radius * self.lattice_size) + 0.5) * 2 * np.pi
            
            # Time-dependent Möbius twist
            twist_angle = self.mobius_twists * time_step * self.temporal_frequency
            
            # Apply transformation
            theta = u + twist_angle * v / (2 * np.pi)
            
            x_mob = (self.torus_R + self.torus_r * np.cos(v)) * np.cos(theta)
            y_mob = (self.torus_R + self.torus_r * np.cos(v)) * np.sin(theta)
            z_mob = self.torus_r * np.sin(v) * np.cos(twist_angle)
            
            transformed_state[(q, r)] = {
                'hash': data['hash'],
                'mobius_coords': np.array([x_mob, y_mob, z_mob]),
                'original_coords': (data['x'], data['y']),
                'binary_wave': data['binary_wave']
            }
        
        return transformed_state
    
    def temporal_hash_evolution(self, lattice_state, time_step):
        """Evolve hash values based on neighbor interactions and binary waves"""
        evolved_state = {}
        
        for (q, r), data in lattice_state.items():
            neighbors = self.get_hex_neighbors(q, r)
            
            # Collect neighbor waves
            neighbor_waves = []
            for nq, nr in neighbors:
                if (nq, nr) in lattice_state:
                    neighbor_waves.append(lattice_state[(nq, nr)]['binary_wave'])
            
            if neighbor_waves:
                # Combine waves through interference
                combined_wave = np.mean(neighbor_waves, axis=0)
                
                # Apply temporal modulation
                temporal_factor = np.sin(time_step * self.temporal_frequency)
                modulated_wave = data['binary_wave'] + temporal_factor * combined_wave
                
                # Generate new hash from modulated wave
                # Convert wave back to binary
                binary_string = ''.join([str(int(w > 0.5)) for w in modulated_wave])
                
                # Create new hash incorporating temporal state
                temporal_data = data['hash'] + binary_string + str(time_step)
                new_hash = hashlib.sha256(temporal_data.encode()).hexdigest()
                
                evolved_state[(q, r)] = {
                    'hash': new_hash,
                    'mobius_coords': data['mobius_coords'],
                    'original_coords': data['original_coords'],
                    'binary_wave': self.hash_to_binary_wave(new_hash)[0],
                    'wave_evolution': modulated_wave
                }
            else:
                evolved_state[(q, r)] = data
        
        return evolved_state
    
    def extract_dynamic_key(self, lattice_state, time_step):
        """Extract dynamic cryptographic key from lattice state"""
        # Collect central region hashes
        central_hashes = []
        
        for (q, r), data in lattice_state.items():
            if abs(q) <= 1 and abs(r) <= 1 and abs(q+r) <= 1:
                central_hashes.append(data['hash'])
        
        # Combine with temporal factor
        key_data = ''.join(central_hashes) + str(time_step)
        dynamic_key = hashlib.sha256(key_data.encode()).hexdigest()
        
        return dynamic_key
    
    def find_tessellation_equation(self, start_pos, end_pos, lattice_states):
        """Find evolution equation between two positions in the tessellation"""
        start_data = None
        end_data = None
        
        # Find data for positions
        for state in lattice_states:
            if start_pos in state:
                start_data = state[start_pos]
            if end_pos in state:
                end_data = state[end_pos]
        
        if not start_data or not end_data:
            return None
        
        # Calculate transformation
        start_wave = start_data.get('binary_wave', np.zeros(64))
        end_wave = end_data.get('binary_wave', np.zeros(64))
        
        # FFT to find frequency components
        start_fft = fft(start_wave)
        end_fft = fft(end_wave)
        
        # Transfer function
        transfer = end_fft / (start_fft + 1e-10)
        
        return {
            'magnitude_shift': np.abs(transfer),
            'phase_shift': np.angle(transfer),
            'wave_correlation': np.corrcoef(start_wave, end_wave)[0, 1]
        }
    
    def simulate_temporal_cryptography(self, initial_hash):
        """Run complete temporal cryptographic simulation"""
        results = {
            'initial_hash': initial_hash,
            'temporal_states': [],
            'dynamic_keys': [],
            'tessellation_analysis': {},
            'wave_evolution': []
        }
        
        # Initialize lattice
        self.initialize_lattice_with_hash(initial_hash)
        
        # Temporal evolution
        current_state = self.lattice_state.copy()
        
        for t in range(self.time_steps):
            # Apply Möbius transformation
            mobius_state = self.mobius_transform_lattice(t)
            
            # Evolve hashes based on binary waves
            evolved_state = self.temporal_hash_evolution(mobius_state, t)
            
            # Extract dynamic key
            dynamic_key = self.extract_dynamic_key(evolved_state, t)
            
            # Store results
            results['temporal_states'].append(evolved_state)
            results['dynamic_keys'].append(dynamic_key)
            
            # Track wave evolution
            center_wave = evolved_state.get((0, 0), {}).get('wave_evolution', None)
            if center_wave is not None:
                results['wave_evolution'].append(np.mean(center_wave))
        
        # Analyze tessellation
        if len(results['temporal_states']) > 10:
            # Find evolution equation between different positions
            start_pos = (0, 0)  # Center
            end_pos = (1, 0)    # One step east
            
            equation = self.find_tessellation_equation(
                start_pos, end_pos, results['temporal_states']
            )
            results['tessellation_analysis']['evolution_equation'] = equation
        
        return results
    
    def visualize_hexagonal_mobius(self, results):
        """Visualize hexagonal Möbius temporal evolution"""
        fig = plt.figure(figsize=(20, 15))
        
        # Hexagonal lattice at t=0
        ax1 = fig.add_subplot(221)
        initial_state = results['temporal_states'][0] if results['temporal_states'] else {}
        
        for (q, r), data in initial_state.items():
            if 'original_coords' in data:
                x, y = data['original_coords']
                # Draw hexagon manually
                angles = np.linspace(0, 2*np.pi, 7)
                hex_x = x + self.hex_radius * 0.9 * np.cos(angles)
                hex_y = y + self.hex_radius * 0.9 * np.sin(angles)
                ax1.fill(hex_x, hex_y, color='lightblue', edgecolor='black', linewidth=1)
                
                # Add hash preview
                hash_preview = data['hash'][:6]
                ax1.text(x, y, hash_preview, ha='center', va='center', fontsize=8)
        
        ax1.set_xlim(-10, 10)
        ax1.set_ylim(-10, 10)
        ax1.set_aspect('equal')
        ax1.set_title('Hexagonal Lattice (t=0)')
        
        # Möbius transformation visualization
        ax2 = fig.add_subplot(222, projection='3d')
        
        # Plot temporal evolution on Möbius surface
        colors = plt.cm.viridis(np.linspace(0, 1, len(results['temporal_states'])))
        
        for i, state in enumerate(results['temporal_states'][:20:5]):  # Every 5th state
            for (q, r), data in state.items():
                if 'mobius_coords' in data and abs(q) <= 2 and abs(r) <= 2:
                    coords = data['mobius_coords']
                    ax2.scatter(coords[0], coords[1], coords[2], 
                              c=[colors[i]], s=20, alpha=0.6)
        
        ax2.set_title('Möbius Evolution')
        ax2.set_xlabel('X')
        ax2.set_ylabel('Y')
        ax2.set_zlabel('Z')
        
        # Dynamic key evolution
        ax3 = fig.add_subplot(223)
        
        if results['dynamic_keys']:
            # Convert keys to numeric for visualization
            key_values = [int(key[:8], 16) for key in results['dynamic_keys']]
            ax3.plot(range(len(key_values)), key_values, 'b-', linewidth=2)
            ax3.set_xlabel('Time Step')
            ax3.set_ylabel('Dynamic Key Value')
            ax3.set_title('Cryptographic Key Evolution')
            ax3.grid(True, alpha=0.3)
        
        # Binary wave evolution
        ax4 = fig.add_subplot(224)
        
        if results['wave_evolution']:
            ax4.plot(range(len(results['wave_evolution'])), 
                    results['wave_evolution'], 'r-', linewidth=2)
            ax4.set_xlabel('Time Step')
            ax4.set_ylabel('Average Wave Amplitude')
            ax4.set_title('Binary Wave Modulation Over Time')
            ax4.grid(True, alpha=0.3)
            
            # Add sine backbone
            t = np.linspace(0, len(results['wave_evolution']), 1000)
            sine_backbone = 0.5 + 0.3 * np.sin(self.sine_backbone_frequency * t)
            ax4.plot(t, sine_backbone, 'g--', alpha=0.5, label='Sine Backbone')
            ax4.legend()
        
        plt.tight_layout()
        plt.savefig('hexagonal_mobius_temporal_crypto.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        return 'hexagonal_mobius_temporal_crypto.png'
    
    def validate_three_pathways(self, results):
        """Three-pathway validation of hexagonal Möbius system"""
        validation = {
            'bloch_sphere': self.validate_quantum_superposition(results),
            'fractal_patterns': self.validate_geometric_tessellation(results),
            'holographic_principle': self.validate_temporal_coherence(results)
        }
        
        return validation
    
    def validate_quantum_superposition(self, results):
        """Validate quantum-like superposition in hexagonal states"""
        if not results['temporal_states']:
            return {'valid': False, 'reason': 'No temporal states'}
        
        # Check wave interference patterns
        superposition_scores = []
        
        for state in results['temporal_states'][::10]:  # Sample every 10th
            waves = []
            for (q, r), data in state.items():
                if 'binary_wave' in data and abs(q) <= 1 and abs(r) <= 1:
                    waves.append(data['binary_wave'])
            
            if len(waves) >= 3:
                # Check for constructive/destructive interference
                mean_wave = np.mean(waves, axis=0)
                variance = np.var(waves, axis=0)
                
                # High variance indicates superposition
                superposition_score = np.mean(variance) / (np.mean(mean_wave) + 1e-10)
                superposition_scores.append(superposition_score)
        
        avg_superposition = np.mean(superposition_scores) if superposition_scores else 0
        
        return {
            'valid': avg_superposition > 0.5,
            'superposition_strength': avg_superposition,
            'interference_patterns': len(superposition_scores),
            'quantum_coherence': 1 - np.exp(-avg_superposition)
        }
    
    def validate_geometric_tessellation(self, results):
        """Validate geometric tessellation patterns"""
        if not results['tessellation_analysis']:
            return {'valid': False, 'reason': 'No tessellation analysis'}
        
        equation = results['tessellation_analysis'].get('evolution_equation', {})
        
        if equation:
            # Check if tessellation maintains structure
            correlation = equation.get('wave_correlation', 0)
            phase_coherence = 1 - np.std(equation.get('phase_shift', [0])) / np.pi
            
            tessellation_score = (abs(correlation) + phase_coherence) / 2
            
            return {
                'valid': tessellation_score > 0.4,
                'tessellation_score': tessellation_score,
                'wave_correlation': correlation,
                'phase_coherence': phase_coherence,
                'geometric_preservation': tessellation_score > 0.6
            }
        
        return {'valid': False, 'reason': 'No evolution equation'}
    
    def validate_temporal_coherence(self, results):
        """Validate temporal coherence and key evolution"""
        if not results['dynamic_keys'] or len(results['dynamic_keys']) < 10:
            return {'valid': False, 'reason': 'Insufficient temporal data'}
        
        # Analyze key evolution coherence
        key_changes = []
        for i in range(1, len(results['dynamic_keys'])):
            prev_key = int(results['dynamic_keys'][i-1][:8], 16)
            curr_key = int(results['dynamic_keys'][i][:8], 16)
            change = abs(curr_key - prev_key) / (2**32)
            key_changes.append(change)
        
        # Check for smooth evolution
        coherence = 1 - np.std(key_changes) / (np.mean(key_changes) + 1e-10)
        
        # Check wave evolution stability
        wave_stability = 0
        if results['wave_evolution']:
            wave_array = np.array(results['wave_evolution'])
            wave_stability = 1 - np.std(np.diff(wave_array)) / (np.mean(np.abs(wave_array)) + 1e-10)
        
        return {
            'valid': coherence > 0.3 and wave_stability > 0.3,
            'temporal_coherence': coherence,
            'wave_stability': wave_stability,
            'key_entropy': -np.sum(key_changes) * np.log(np.mean(key_changes) + 1e-10) / len(key_changes),
            'evolution_smoothness': (coherence + wave_stability) / 2
        }

def validate_with_grok(results, validation):
    """Validate hexagonal Möbius findings with xAI Grok"""
    try:
        from openai import OpenAI
        
        client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = f"""
        Analyze the Hexagonal Möbius Temporal Cryptography results:
        
        System Overview:
        - Each hash value exists in a hexagonal lattice with 6 neighbors
        - Geometric tessellation reveals underlying hash structure
        - Temporal evolution provides dynamic cryptographic keys
        - Binary hash data modulates sine wave backbone
        - Topological segments realign based on hash binary wave
        
        Key Results:
        - Initial Hash: {results['initial_hash'][:32]}...
        - Temporal States: {len(results['temporal_states'])}
        - Dynamic Keys Generated: {len(results['dynamic_keys'])}
        - Wave Evolution Points: {len(results['wave_evolution'])}
        
        Tessellation Analysis:
        - Wave Correlation: {results['tessellation_analysis'].get('evolution_equation', {}).get('wave_correlation', 'N/A')}
        
        Three-Pathway Validation:
        1. Quantum Superposition: {validation['bloch_sphere'].get('superposition_strength', 0):.3f}
        2. Geometric Tessellation: {validation['fractal_patterns'].get('tessellation_score', 0):.3f}
        3. Temporal Coherence: {validation['holographic_principle'].get('temporal_coherence', 0):.3f}
        
        Please evaluate:
        1. The viability of hexagonal lattice arrangement for cryptographic purposes
        2. Whether temporal evolution creates truly unpredictable dynamic keys
        3. The significance of binary wave modulation on hash security
        4. If geometric tessellation can reveal exploitable patterns
        5. The practical applications of Möbius folding in temporal cryptography
        6. Whether this represents an advance in dynamic key generation
        
        Consider both theoretical elegance and practical cryptographic strength.
        """
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1500
        )
        
        return {
            'grok_assessment': response.choices[0].message.content,
            'timestamp': datetime.now().isoformat(),
            'model': 'grok-2-1212'
        }
        
    except Exception as e:
        return {
            'error': str(e),
            'assessment': 'Failed to connect to Grok API'
        }

def main():
    """Run hexagonal Möbius temporal cryptography analysis"""
    print("Initializing Hexagonal Möbius Temporal Cryptography System...")
    
    # Initialize system
    crypto_system = HexagonalMobiusTemporalCrypto()
    
    # Test with sample hash
    test_hash = hashlib.sha256(b"Hexagonal Mobius Temporal Test").hexdigest()
    
    print(f"\nTesting with initial hash: {test_hash[:32]}...")
    print("Generating hexagonal lattice with 6-neighbor topology...")
    print("Applying temporal Möbius evolution...")
    
    # Run simulation
    results = crypto_system.simulate_temporal_cryptography(test_hash)
    
    # Three-pathway validation
    print("\nPerforming three-pathway validation...")
    validation = crypto_system.validate_three_pathways(results)
    
    # Generate visualization
    viz_path = crypto_system.visualize_hexagonal_mobius(results)
    print(f"\nVisualization saved to: {viz_path}")
    
    # Validate with Grok
    print("\nValidating with xAI Grok API...")
    grok_validation = validate_with_grok(results, validation)
    
    # Save results
    full_results = {
        'simulation_results': {
            'initial_hash': results['initial_hash'],
            'num_temporal_states': len(results['temporal_states']),
            'num_dynamic_keys': len(results['dynamic_keys']),
            'tessellation_analysis': results['tessellation_analysis']
        },
        'validation': validation,
        'grok_validation': grok_validation
    }
    
    with open('hexagonal_mobius_temporal_results.json', 'w') as f:
        json.dump(full_results, f, indent=2, default=str)
    
    # Print summary
    print("\n=== Hexagonal Möbius Temporal Cryptography Results ===")
    print(f"Temporal Evolution Steps: {len(results['temporal_states'])}")
    print(f"Dynamic Keys Generated: {len(results['dynamic_keys'])}")
    print(f"Average Wave Evolution: {np.mean(results['wave_evolution']) if results['wave_evolution'] else 0:.3f}")
    
    if results['tessellation_analysis'].get('evolution_equation'):
        eq = results['tessellation_analysis']['evolution_equation']
        print(f"\nTessellation Evolution:")
        print(f"  Wave Correlation: {eq.get('wave_correlation', 0):.3f}")
        print(f"  Phase Shift Range: {np.min(eq.get('phase_shift', [0])):.3f} to {np.max(eq.get('phase_shift', [0])):.3f}")
    
    print("\n=== Three-Pathway Validation ===")
    print(f"Quantum Superposition: {'VALID' if validation['bloch_sphere']['valid'] else 'INVALID'}")
    print(f"  Strength: {validation['bloch_sphere'].get('superposition_strength', 0):.3f}")
    print(f"Geometric Tessellation: {'VALID' if validation['fractal_patterns']['valid'] else 'INVALID'}")
    print(f"  Score: {validation['fractal_patterns'].get('tessellation_score', 0):.3f}")
    print(f"Temporal Coherence: {'VALID' if validation['holographic_principle']['valid'] else 'INVALID'}")
    print(f"  Coherence: {validation['holographic_principle'].get('temporal_coherence', 0):.3f}")
    
    if 'grok_assessment' in grok_validation:
        print("\n=== Grok AI Assessment (Preview) ===")
        print(grok_validation['grok_assessment'][:600] + "...")
    else:
        print(f"\nGrok validation error: {grok_validation.get('error', 'Unknown')}")
    
    return full_results

if __name__ == "__main__":
    main()