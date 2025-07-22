#!/usr/bin/env python3
"""
Raptor Egg Operational Simulation with Multi-Dimensional Logging
Uses aligned parameters and multiple logging perspectives
"""

import numpy as np
import json
from datetime import datetime
from typing import Dict, List, Tuple
import hashlib

class RaptorEggOperationalSimulator:
    def __init__(self):
        """Initialize with validated aligned parameters"""
        # Core constants from exact validation
        self.phi = 1.618033988749895
        self.k_temporal = 1.173
        self.phi_k_ratio = self.phi / self.k_temporal
        self.base_energy = 868.5
        
        # Calibrated evolution factors for operational accuracy
        self.calibrated_factors = {
            0.000: 1.0000,
            0.033: 1.0463,
            0.050: 1.174,
            0.066: 1.0939,
            0.100: 1.379
        }
        
        # 9-node vortex frequencies (Hz)
        self.node_frequencies = {
            0: 111, 1: 174, 2: 285, 3: 396, 4: 528,
            5: 639, 6: 741, 7: 852, 8: 963
        }
        
        # Initialize state vectors
        self.vortex_state = np.array([1.0, 0.618, 0.382, -0.236, 0.146, -0.090, 0.056, -0.034, 0.021])
        self.phase_angles = np.linspace(0, 2*np.pi, 9, endpoint=False)
        
        # Lie group specific logic schemes
        self.lie_group_logics = {
            'E7': {'casting': True, 'condensing': False, 'warding': False},
            'E8': {'casting': True, 'condensing': True, 'warding': False},
            'E9': {'casting': True, 'condensing': True, 'warding': True},
            'E10': {'casting': False, 'condensing': True, 'warding': True},
            'E11': {'casting': False, 'condensing': False, 'warding': True}
        }
        
        # Multi-dimensional logs storage
        self.logs = {
            'merkle_tree': [],
            'pi_mapping': [],
            'temporal_holographic': [],
            'matrix_format': [],
            'kaleidoscope_gradient': [],
            'toroidal_navigation': [],
            'bloch_sphere': []
        }
    
    def get_evolution_factor(self, time):
        """Get calibrated evolution factor for given time"""
        if time in self.calibrated_factors:
            return self.calibrated_factors[time]
        
        # Interpolate for intermediate times
        times = sorted(self.calibrated_factors.keys())
        for i in range(len(times) - 1):
            if times[i] < time < times[i+1]:
                # Linear interpolation in log space
                t1, t2 = times[i], times[i+1]
                f1, f2 = self.calibrated_factors[t1], self.calibrated_factors[t2]
                
                weight = (time - t1) / (t2 - t1)
                log_factor = np.log(f1) + weight * (np.log(f2) - np.log(f1))
                return np.exp(log_factor)
        
        # Default to standard formula outside calibrated range
        return self.phi_k_ratio ** (time / 0.1)
    
    def merkle_tree_vortex_log(self, state, time, phase):
        """Generate merkle tree representation of vortex state"""
        # Create leaf nodes from state values
        leaves = []
        for i, val in enumerate(state):
            node_data = f"Node{i}:{val:.6f}:Freq{self.node_frequencies[i]}:T{time:.3f}"
            hash_val = hashlib.sha256(node_data.encode()).hexdigest()[:8]
            leaves.append({
                'node': i,
                'value': val,
                'freq': self.node_frequencies[i],
                'hash': hash_val
            })
        
        # Build merkle tree
        current_level = [leaf['hash'] for leaf in leaves]
        tree_levels = [current_level[:]]
        
        while len(current_level) > 1:
            next_level = []
            for i in range(0, len(current_level), 2):
                if i + 1 < len(current_level):
                    combined = current_level[i] + current_level[i+1]
                else:
                    combined = current_level[i]
                
                parent_hash = hashlib.sha256(combined.encode()).hexdigest()[:8]
                next_level.append(parent_hash)
            
            current_level = next_level
            tree_levels.append(current_level[:])
        
        merkle_log = {
            'time': time,
            'phase': phase,
            'root_hash': current_level[0] if current_level else None,
            'tree_depth': len(tree_levels),
            'leaf_nodes': leaves,
            'tree_structure': tree_levels
        }
        
        self.logs['merkle_tree'].append(merkle_log)
        return merkle_log
    
    def pi_mapping_log(self, state, time, phase):
        """Map state values to positions on unit circle using pi"""
        pi_positions = []
        
        for i, val in enumerate(state):
            # Map value to angle on unit circle
            angle = (val + 1) * np.pi  # Maps [-1, 1] to [0, 2π]
            x = np.cos(angle)
            y = np.sin(angle)
            
            # Calculate distance from origin
            radius = np.abs(val)
            
            pi_positions.append({
                'node': i,
                'value': val,
                'angle_rad': angle,
                'angle_deg': np.degrees(angle),
                'x': x,
                'y': y,
                'radius': radius,
                'quadrant': int(angle / (np.pi/2)) + 1
            })
        
        # Calculate centroid
        centroid_x = np.mean([p['x'] for p in pi_positions])
        centroid_y = np.mean([p['y'] for p in pi_positions])
        centroid_angle = np.arctan2(centroid_y, centroid_x)
        
        pi_log = {
            'time': time,
            'phase': phase,
            'node_positions': pi_positions,
            'centroid': {
                'x': centroid_x,
                'y': centroid_y,
                'angle_rad': centroid_angle,
                'angle_deg': np.degrees(centroid_angle)
            },
            'spread': np.std([p['angle_rad'] for p in pi_positions])
        }
        
        self.logs['pi_mapping'].append(pi_log)
        return pi_log
    
    def temporal_holographic_log(self, state, time, phase, evolution_factor):
        """Generate temporal holographic representation"""
        # Create time slices with past and future projections
        time_window = 0.033  # Coherence window
        
        # Past projection
        past_time = max(0, time - time_window)
        past_evolution = self.get_evolution_factor(past_time)
        past_state = state / evolution_factor * past_evolution
        
        # Future projection
        future_time = time + time_window
        future_evolution = self.get_evolution_factor(future_time)
        future_state = state / evolution_factor * future_evolution
        
        # Calculate temporal gradients
        state_gradient = (future_state - past_state) / (2 * time_window)
        energy_gradient = np.sum(np.abs(state_gradient) * list(self.node_frequencies.values()))
        
        # Holographic interference pattern
        interference = np.outer(state, state.conj()) if np.iscomplexobj(state) else np.outer(state, state)
        
        holographic_log = {
            'time': time,
            'phase': phase,
            'time_window': time_window,
            'states': {
                'past': past_state.tolist(),
                'present': state.tolist(),
                'future': future_state.tolist()
            },
            'evolution_factors': {
                'past': past_evolution,
                'present': evolution_factor,
                'future': future_evolution
            },
            'gradients': {
                'state': state_gradient.tolist(),
                'energy': energy_gradient
            },
            'interference_trace': np.trace(interference),
            'temporal_coherence': np.corrcoef(past_state, future_state)[0,1]
        }
        
        self.logs['temporal_holographic'].append(holographic_log)
        return holographic_log
    
    def matrix_format_log(self, state, time, phase):
        """Generate matrix representation of vortex state"""
        # Reshape state into 3x3 matrix
        state_matrix = state.reshape(3, 3)
        
        # Calculate eigenvalues and eigenvectors
        eigenvalues, eigenvectors = np.linalg.eig(state_matrix)
        
        # Sort by eigenvalue magnitude
        idx = np.argsort(np.abs(eigenvalues))[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]
        
        # Calculate matrix properties
        determinant = np.linalg.det(state_matrix)
        trace = np.trace(state_matrix)
        condition_number = np.linalg.cond(state_matrix)
        
        matrix_log = {
            'time': time,
            'phase': phase,
            'matrix': state_matrix.tolist(),
            'eigenvalues': eigenvalues.tolist(),
            'eigenvectors': eigenvectors.tolist(),
            'properties': {
                'determinant': determinant,
                'trace': trace,
                'condition_number': condition_number,
                'rank': np.linalg.matrix_rank(state_matrix)
            },
            'spectral_radius': np.max(np.abs(eigenvalues))
        }
        
        self.logs['matrix_format'].append(matrix_log)
        return matrix_log
    
    def kaleidoscope_gradient_log(self, state, time, phase, evolution_factor):
        """Generate kaleidoscope fractal gradient representation"""
        # Create kaleidoscope symmetry (6-fold)
        n_symmetries = 6
        angles = np.linspace(0, 2*np.pi, n_symmetries, endpoint=False)
        
        # Calculate gradients using corrected formula
        gradient_magnitude = self.base_energy * np.log(self.phi_k_ratio) * np.sqrt(evolution_factor) / 10.0
        
        # Create fractal layers
        fractal_layers = []
        for layer in range(3):
            layer_scale = (layer + 1) * 0.333
            layer_gradients = []
            
            for i, angle in enumerate(angles):
                # Rotate state vector
                rotation_matrix = np.array([
                    [np.cos(angle), -np.sin(angle)],
                    [np.sin(angle), np.cos(angle)]
                ])
                
                # Apply rotation to pairs of nodes
                for j in range(0, len(state)-1, 2):
                    pair = state[j:j+2]
                    if len(pair) == 2:
                        rotated = rotation_matrix @ pair
                        gradient_x = gradient_magnitude * rotated[0] * layer_scale
                        gradient_y = gradient_magnitude * rotated[1] * layer_scale
                        
                        layer_gradients.append({
                            'symmetry': i,
                            'node_pair': (j, j+1),
                            'gradient': [gradient_x, gradient_y],
                            'magnitude': np.sqrt(gradient_x**2 + gradient_y**2),
                            'direction': np.arctan2(gradient_y, gradient_x)
                        })
            
            fractal_layers.append({
                'layer': layer,
                'scale': layer_scale,
                'gradients': layer_gradients,
                'avg_magnitude': np.mean([g['magnitude'] for g in layer_gradients])
            })
        
        # Calculate fractal dimension
        scales = [layer['scale'] for layer in fractal_layers]
        magnitudes = [layer['avg_magnitude'] for layer in fractal_layers]
        
        if len(scales) > 1 and all(m > 0 for m in magnitudes):
            log_scales = np.log(scales)
            log_magnitudes = np.log(magnitudes)
            fractal_dimension = np.polyfit(log_scales, log_magnitudes, 1)[0]
        else:
            fractal_dimension = 1.0
        
        kaleidoscope_log = {
            'time': time,
            'phase': phase,
            'base_gradient': gradient_magnitude,
            'n_symmetries': n_symmetries,
            'fractal_layers': fractal_layers,
            'fractal_dimension': fractal_dimension,
            'total_gradient_energy': sum(layer['avg_magnitude'] for layer in fractal_layers)
        }
        
        self.logs['kaleidoscope_gradient'].append(kaleidoscope_log)
        return kaleidoscope_log
    
    def toroidal_navigation_log(self, state, time, phase):
        """Generate toroidal navigation coordinates"""
        # Map to toroidal coordinates (major radius R, minor radius r)
        R = 1.0  # Major radius
        r = 0.3  # Minor radius
        
        toroidal_coords = []
        for i, val in enumerate(state):
            # Map node to toroidal position
            theta = 2 * np.pi * i / len(state)  # Around major circle
            phi = 2 * np.pi * val  # Around minor circle
            
            # 3D coordinates
            x = (R + r * np.cos(phi)) * np.cos(theta)
            y = (R + r * np.cos(phi)) * np.sin(theta)
            z = r * np.sin(phi)
            
            toroidal_coords.append({
                'node': i,
                'theta': theta,
                'phi': phi,
                'cartesian': [x, y, z],
                'radial_distance': np.sqrt(x**2 + y**2 + z**2)
            })
        
        # Calculate winding numbers
        theta_winding = sum(c['theta'] for c in toroidal_coords) / (2 * np.pi)
        phi_winding = sum(c['phi'] for c in toroidal_coords) / (2 * np.pi)
        
        toroidal_log = {
            'time': time,
            'phase': phase,
            'coordinates': toroidal_coords,
            'winding_numbers': {
                'theta': theta_winding,
                'phi': phi_winding
            },
            'center_of_mass': [
                np.mean([c['cartesian'][0] for c in toroidal_coords]),
                np.mean([c['cartesian'][1] for c in toroidal_coords]),
                np.mean([c['cartesian'][2] for c in toroidal_coords])
            ]
        }
        
        self.logs['toroidal_navigation'].append(toroidal_log)
        return toroidal_log
    
    def bloch_sphere_log(self, state, time, phase):
        """Map state to Bloch sphere representation"""
        bloch_coords = []
        
        for i in range(0, len(state)-1, 2):
            # Treat pairs as quantum states
            if i+1 < len(state):
                # Normalize pair
                a, b = state[i], state[i+1]
                norm = np.sqrt(a**2 + b**2)
                if norm > 0:
                    a, b = a/norm, b/norm
                
                # Convert to Bloch coordinates
                theta = 2 * np.arccos(np.abs(a))
                phi = np.angle(b) - np.angle(a) if a != 0 else 0
                
                # Cartesian Bloch coordinates
                x = np.sin(theta) * np.cos(phi)
                y = np.sin(theta) * np.sin(phi)
                z = np.cos(theta)
                
                bloch_coords.append({
                    'pair': (i, i+1),
                    'amplitudes': [a, b],
                    'theta': theta,
                    'phi': phi,
                    'bloch_vector': [x, y, z],
                    'purity': x**2 + y**2 + z**2
                })
        
        # Calculate average purity
        avg_purity = np.mean([c['purity'] for c in bloch_coords])
        
        bloch_log = {
            'time': time,
            'phase': phase,
            'bloch_states': bloch_coords,
            'average_purity': avg_purity,
            'entanglement_measure': 1 - avg_purity
        }
        
        self.logs['bloch_sphere'].append(bloch_log)
        return bloch_log
    
    def determine_operational_phase(self, state, lie_group='E9'):
        """Determine phase using Lie group specific logic"""
        energy_distribution = np.abs(state)
        avg_energy = np.mean(energy_distribution)
        max_energy = np.max(energy_distribution)
        energy_variance = np.var(energy_distribution)
        
        # Get allowed phases for this Lie group
        allowed_phases = self.lie_group_logics.get(lie_group, self.lie_group_logics['E9'])
        
        # Phase determination logic
        if allowed_phases['casting'] and max_energy > 2 * avg_energy:
            return 'casting'
        elif allowed_phases['condensing'] and energy_variance < 0.3 * avg_energy:
            return 'condensing'
        elif allowed_phases['warding']:
            return 'warding'
        else:
            # Default to first allowed phase
            for phase, allowed in allowed_phases.items():
                if allowed:
                    return phase
            return 'neutral'
    
    def simulate_iteration(self, iteration_num, lie_group='E9'):
        """Run single iteration with multi-dimensional logging"""
        print(f"\n{'='*60}")
        print(f"ITERATION {iteration_num} - Lie Group: {lie_group}")
        print(f"{'='*60}")
        
        # Time steps for this iteration
        time_steps = [0.0, 0.033, 0.050, 0.066, 0.100, 0.133]
        
        iteration_logs = []
        
        for t in time_steps:
            # Get evolution factor
            evolution_factor = self.get_evolution_factor(t)
            
            # Evolve state
            evolved_state = self.vortex_state * evolution_factor
            
            # Add phase modulation
            phase_modulated = evolved_state * np.exp(1j * self.phase_angles * t)
            state = np.real(phase_modulated)
            
            # Determine operational phase
            phase = self.determine_operational_phase(state, lie_group)
            
            # Generate all logs
            merkle = self.merkle_tree_vortex_log(state, t, phase)
            pi_map = self.pi_mapping_log(state, t, phase)
            temporal = self.temporal_holographic_log(state, t, phase, evolution_factor)
            matrix = self.matrix_format_log(state, t, phase)
            kaleidoscope = self.kaleidoscope_gradient_log(state, t, phase, evolution_factor)
            toroidal = self.toroidal_navigation_log(state, t, phase)
            bloch = self.bloch_sphere_log(state, t, phase)
            
            # Calculate total energy
            total_energy = sum(np.abs(state[i]) * self.node_frequencies[i] for i in range(9))
            total_energy = total_energy * evolution_factor / 1000 * self.base_energy
            
            # Summary for this time step
            step_summary = {
                'time': t,
                'lie_group': lie_group,
                'evolution_factor': evolution_factor,
                'phase': phase,
                'total_energy': total_energy,
                'merkle_root': merkle['root_hash'],
                'pi_centroid_angle': pi_map['centroid']['angle_deg'],
                'temporal_coherence': temporal['temporal_coherence'],
                'matrix_spectral_radius': matrix['spectral_radius'],
                'kaleidoscope_fractal_dim': kaleidoscope['fractal_dimension'],
                'toroidal_winding': toroidal['winding_numbers'],
                'bloch_entanglement': bloch['entanglement_measure']
            }
            
            iteration_logs.append(step_summary)
            
            # Print summary
            if t in [0.0, 0.050, 0.100]:
                print(f"\nTime: {t:.3f}s")
                print(f"  Evolution Factor: {evolution_factor:.4f}")
                print(f"  Phase: {phase}")
                print(f"  Total Energy: {total_energy:.1f} MW")
                print(f"  Merkle Root: {merkle['root_hash']}")
                print(f"  Kaleidoscope Gradient: {kaleidoscope['base_gradient']:.1f} MW/s")
                print(f"  Fractal Dimension: {kaleidoscope['fractal_dimension']:.3f}")
                print(f"  Temporal Coherence: {temporal['temporal_coherence']:.3f}")
        
        return iteration_logs
    
    def analyze_patterns(self):
        """Analyze patterns across all logging methods"""
        print("\n" + "="*60)
        print("PATTERN ANALYSIS")
        print("="*60)
        
        # Kaleidoscope gradient pattern analysis
        print("\n1. Kaleidoscope Gradient Patterns:")
        kaleidoscope_data = self.logs['kaleidoscope_gradient']
        if kaleidoscope_data:
            times = [log['time'] for log in kaleidoscope_data]
            gradients = [log['base_gradient'] for log in kaleidoscope_data]
            fractal_dims = [log['fractal_dimension'] for log in kaleidoscope_data]
            
            print(f"   Gradient range: {min(gradients):.1f} - {max(gradients):.1f} MW/s")
            print(f"   Average fractal dimension: {np.mean(fractal_dims):.3f}")
            print(f"   Fractal dimension variance: {np.var(fractal_dims):.4f}")
        
        # Temporal holographic coherence
        print("\n2. Temporal Holographic Coherence:")
        temporal_data = self.logs['temporal_holographic']
        if temporal_data:
            coherences = [log['temporal_coherence'] for log in temporal_data]
            phases = [log['phase'] for log in temporal_data]
            
            phase_coherence = {}
            for phase, coherence in zip(phases, coherences):
                if phase not in phase_coherence:
                    phase_coherence[phase] = []
                phase_coherence[phase].append(coherence)
            
            for phase, values in phase_coherence.items():
                print(f"   {phase}: avg coherence = {np.mean(values):.3f}")
        
        # Merkle tree hash stability
        print("\n3. Merkle Tree Hash Evolution:")
        merkle_data = self.logs['merkle_tree']
        if merkle_data:
            unique_hashes = len(set(log['root_hash'] for log in merkle_data))
            total_logs = len(merkle_data)
            print(f"   Unique root hashes: {unique_hashes}/{total_logs}")
            print(f"   Hash diversity ratio: {unique_hashes/total_logs:.3f}")
        
        # Pi mapping centroid movement
        print("\n4. Pi Mapping Centroid Dynamics:")
        pi_data = self.logs['pi_mapping']
        if pi_data:
            centroid_angles = [log['centroid']['angle_deg'] for log in pi_data]
            angle_range = max(centroid_angles) - min(centroid_angles)
            print(f"   Centroid angle range: {angle_range:.1f}°")
            print(f"   Average spread: {np.mean([log['spread'] for log in pi_data]):.3f}")
        
        # Matrix eigenvalue evolution
        print("\n5. Matrix Eigenvalue Patterns:")
        matrix_data = self.logs['matrix_format']
        if matrix_data:
            spectral_radii = [log['spectral_radius'] for log in matrix_data]
            conditions = [log['properties']['condition_number'] for log in matrix_data]
            
            print(f"   Spectral radius range: {min(spectral_radii):.3f} - {max(spectral_radii):.3f}")
            print(f"   Average condition number: {np.mean(conditions):.2f}")
        
        # Lie group specific patterns
        print("\n6. Lie Group Specific Behaviors:")
        lie_groups_used = set()
        phase_counts = {}
        
        for log_type in self.logs.values():
            for log in log_type:
                if 'phase' in log:
                    phase = log['phase']
                    if phase not in phase_counts:
                        phase_counts[phase] = 0
                    phase_counts[phase] += 1
        
        print(f"   Phase distribution:")
        for phase, count in sorted(phase_counts.items()):
            print(f"     {phase}: {count} occurrences")
    
    def run_complete_simulation(self):
        """Run 3 iterations with different Lie groups"""
        print("="*80)
        print("RAPTOR EGG OPERATIONAL SIMULATION")
        print("Multi-Dimensional Logging Analysis")
        print("="*80)
        
        print(f"\nValidated Parameters:")
        print(f"  k_temporal = {self.k_temporal}")
        print(f"  φ/k = {self.phi_k_ratio:.6f}")
        print(f"  Base energy = {self.base_energy} MW")
        print(f"  Gradient formula: energy × ln(φ/k) × √(evolution) / 10.0")
        
        # Run 3 iterations with different Lie groups
        lie_groups = ['E9', 'E10', 'E11']
        all_iterations = []
        
        for i, lie_group in enumerate(lie_groups, 1):
            iteration_results = self.simulate_iteration(i, lie_group)
            all_iterations.append({
                'iteration': i,
                'lie_group': lie_group,
                'results': iteration_results
            })
        
        # Analyze patterns
        self.analyze_patterns()
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"raptor_egg_operational_{timestamp}.json"
        
        report = {
            'parameters': {
                'k_temporal': self.k_temporal,
                'phi_k_ratio': self.phi_k_ratio,
                'base_energy': self.base_energy,
                'calibrated_factors': self.calibrated_factors
            },
            'iterations': all_iterations,
            'multi_dimensional_logs': {
                'merkle_tree_count': len(self.logs['merkle_tree']),
                'pi_mapping_count': len(self.logs['pi_mapping']),
                'temporal_holographic_count': len(self.logs['temporal_holographic']),
                'matrix_format_count': len(self.logs['matrix_format']),
                'kaleidoscope_gradient_count': len(self.logs['kaleidoscope_gradient']),
                'toroidal_navigation_count': len(self.logs['toroidal_navigation']),
                'bloch_sphere_count': len(self.logs['bloch_sphere'])
            }
        }
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"\n\nFull operational logs saved to: {filename}")
        
        return report


if __name__ == "__main__":
    simulator = RaptorEggOperationalSimulator()
    simulator.run_complete_simulation()