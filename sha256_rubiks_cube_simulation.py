"""
SHA-256 16x16 Rubik's Cube Grid Simulation
Maps 256-bit SHA-256 state to a 16x16 grid and analyzes transformations
"""

import hashlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import LinearSegmentedColormap
import json
from datetime import datetime
import struct

class SHA256GridSimulator:
    def __init__(self):
        self.grid_size = 16
        self.total_bits = 256
        self.round_states = []
        self.transformation_log = []
        self.pattern_library = {}
        
    def sha256_internal_states(self, message):
        """Extract internal states during SHA-256 computation"""
        # Initialize hash values (first 32 bits of fractional parts of square roots of first 8 primes)
        h = [
            0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
        ]
        
        # Initialize round constants
        k = [
            0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
            0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
            0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
            0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
            0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
            0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
            0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
            0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
        ]
        
        states = []
        
        # Pre-processing
        msg = bytearray(message.encode('utf-8'))
        ml = len(msg) * 8
        msg.append(0x80)
        while len(msg) % 64 != 56:
            msg.append(0x00)
        msg.extend(struct.pack('>Q', ml))
        
        # Process message in 512-bit chunks
        for chunk_start in range(0, len(msg), 64):
            chunk = msg[chunk_start:chunk_start + 64]
            
            # Break chunk into sixteen 32-bit words
            w = list(struct.unpack('>16I', chunk))
            
            # Extend to 64 words
            for i in range(16, 64):
                s0 = self.rightrotate(w[i-15], 7) ^ self.rightrotate(w[i-15], 18) ^ (w[i-15] >> 3)
                s1 = self.rightrotate(w[i-2], 17) ^ self.rightrotate(w[i-2], 19) ^ (w[i-2] >> 10)
                w.append((w[i-16] + s0 + w[i-7] + s1) & 0xffffffff)
            
            # Initialize working variables
            a, b, c, d, e, f, g, h_temp = h
            
            # Main loop - capture state at each round
            for i in range(64):
                # Capture current state as 256-bit value
                current_state = (a << 224) | (b << 192) | (c << 160) | (d << 128) | \
                               (e << 96) | (f << 64) | (g << 32) | h_temp
                states.append({
                    'round': i,
                    'state': current_state,
                    'a': a, 'b': b, 'c': c, 'd': d,
                    'e': e, 'f': f, 'g': g, 'h': h_temp
                })
                
                # SHA-256 operations
                S1 = self.rightrotate(e, 6) ^ self.rightrotate(e, 11) ^ self.rightrotate(e, 25)
                ch = (e & f) ^ ((~e) & g)
                temp1 = (h_temp + S1 + ch + k[i] + w[i]) & 0xffffffff
                S0 = self.rightrotate(a, 2) ^ self.rightrotate(a, 13) ^ self.rightrotate(a, 22)
                maj = (a & b) ^ (a & c) ^ (b & c)
                temp2 = (S0 + maj) & 0xffffffff
                
                h_temp = g
                g = f
                f = e
                e = (d + temp1) & 0xffffffff
                d = c
                c = b
                b = a
                a = (temp1 + temp2) & 0xffffffff
            
            # Update hash values
            h[0] = (h[0] + a) & 0xffffffff
            h[1] = (h[1] + b) & 0xffffffff
            h[2] = (h[2] + c) & 0xffffffff
            h[3] = (h[3] + d) & 0xffffffff
            h[4] = (h[4] + e) & 0xffffffff
            h[5] = (h[5] + f) & 0xffffffff
            h[6] = (h[6] + g) & 0xffffffff
            h[7] = (h[7] + h_temp) & 0xffffffff
        
        return states
    
    def rightrotate(self, n, b):
        """Right rotate a 32-bit integer n by b bits"""
        return ((n >> b) | (n << (32 - b))) & 0xffffffff
    
    def state_to_grid(self, state):
        """Convert 256-bit state to 16x16 grid"""
        grid = np.zeros((16, 16), dtype=int)
        state_int = state['state']
        
        for i in range(256):
            bit = (state_int >> (255 - i)) & 1
            row = i // 16
            col = i % 16
            grid[row, col] = bit
            
        return grid
    
    def analyze_transformations(self, states):
        """Analyze how the grid transforms between rounds"""
        transformations = []
        
        for i in range(1, len(states)):
            prev_grid = self.state_to_grid(states[i-1])
            curr_grid = self.state_to_grid(states[i])
            
            # Calculate various metrics
            bit_flips = np.sum(prev_grid != curr_grid)
            
            # Row and column operations (like Rubik's cube faces)
            row_changes = np.sum(np.any(prev_grid != curr_grid, axis=1))
            col_changes = np.sum(np.any(prev_grid != curr_grid, axis=0))
            
            # Diagonal changes
            diag_main = np.diagonal(prev_grid) != np.diagonal(curr_grid)
            diag_anti = np.diagonal(np.fliplr(prev_grid)) != np.diagonal(np.fliplr(curr_grid))
            
            # Block analysis (4x4 blocks like Rubik's cube subcubes)
            block_changes = 0
            for r in range(0, 16, 4):
                for c in range(0, 16, 4):
                    prev_block = prev_grid[r:r+4, c:c+4]
                    curr_block = curr_grid[r:r+4, c:c+4]
                    if np.any(prev_block != curr_block):
                        block_changes += 1
            
            # Rotation detection
            rotation_score = self.detect_rotation_patterns(prev_grid, curr_grid)
            
            transformation = {
                'round': i,
                'bit_flips': bit_flips,
                'row_changes': row_changes,
                'col_changes': col_changes,
                'diag_main_changes': np.sum(diag_main),
                'diag_anti_changes': np.sum(diag_anti),
                'block_changes': block_changes,
                'rotation_score': rotation_score,
                'diffusion_rate': bit_flips / 256.0
            }
            
            transformations.append(transformation)
            
        return transformations
    
    def detect_rotation_patterns(self, prev_grid, curr_grid):
        """Detect if transformation resembles rotation operations"""
        score = 0
        
        # Check for various rotation patterns
        # 90-degree rotation
        if np.array_equal(curr_grid, np.rot90(prev_grid)):
            score += 1.0
        
        # Partial rotations (quadrants)
        for r in range(0, 16, 8):
            for c in range(0, 16, 8):
                prev_quad = prev_grid[r:r+8, c:c+8]
                curr_quad = curr_grid[r:r+8, c:c+8]
                if np.array_equal(curr_quad, np.rot90(prev_quad)):
                    score += 0.25
        
        # Row/column shifts (like Rubik's cube moves)
        for i in range(16):
            # Row shifts
            for shift in range(1, 16):
                if np.array_equal(curr_grid[i], np.roll(prev_grid[i], shift)):
                    score += 0.1
                    break
            
            # Column shifts
            for shift in range(1, 16):
                if np.array_equal(curr_grid[:, i], np.roll(prev_grid[:, i], shift)):
                    score += 0.1
                    break
        
        return score
    
    def find_patterns(self, transformations):
        """Look for recurring patterns in transformations"""
        patterns = {
            'periodic': [],
            'geometric': [],
            'algebraic': []
        }
        
        # Check for periodic behavior
        for period in range(2, 16):
            periodic_score = 0
            for i in range(period, len(transformations)):
                if abs(transformations[i]['diffusion_rate'] - 
                       transformations[i-period]['diffusion_rate']) < 0.1:
                    periodic_score += 1
            
            if periodic_score > len(transformations) / period / 2:
                patterns['periodic'].append({
                    'period': period,
                    'strength': periodic_score / (len(transformations) / period)
                })
        
        # Check for geometric progressions
        for i in range(2, len(transformations)):
            if transformations[i-1]['bit_flips'] > 0:
                ratio1 = transformations[i]['bit_flips'] / transformations[i-1]['bit_flips']
                if i > 2 and transformations[i-2]['bit_flips'] > 0:
                    ratio2 = transformations[i-1]['bit_flips'] / transformations[i-2]['bit_flips']
                    if abs(ratio1 - ratio2) < 0.1:
                        patterns['geometric'].append({
                            'round': i,
                            'ratio': ratio1
                        })
        
        return patterns
    
    def visualize_evolution(self, states, save_path='sha256_grid_evolution.png'):
        """Create visualization of grid evolution"""
        fig, axes = plt.subplots(8, 8, figsize=(20, 20))
        fig.suptitle('SHA-256 State Evolution on 16x16 Grid', fontsize=16)
        
        # Select 64 evenly spaced states
        indices = np.linspace(0, len(states)-1, 64, dtype=int)
        
        for idx, ax_idx in enumerate(range(64)):
            ax = axes[ax_idx // 8, ax_idx % 8]
            grid = self.state_to_grid(states[indices[idx]])
            
            im = ax.imshow(grid, cmap='binary', interpolation='nearest')
            ax.set_title(f'Round {indices[idx]}', fontsize=8)
            ax.set_xticks([])
            ax.set_yticks([])
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
        plt.close()
        
        return save_path
    
    def create_morphism_animation(self, states, save_path='sha256_morphism.gif'):
        """Create animation showing grid morphisms"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Create custom colormap
        colors = ['white', 'black']
        n_bins = 2
        cmap = LinearSegmentedColormap.from_list('sha256', colors, N=n_bins)
        
        # Initialize with first state
        grid = self.state_to_grid(states[0])
        im = ax.imshow(grid, cmap=cmap, interpolation='nearest', vmin=0, vmax=1)
        ax.set_title('SHA-256 Grid Morphism', fontsize=14)
        ax.set_xlabel('Column')
        ax.set_ylabel('Row')
        
        def animate(frame):
            if frame < len(states):
                grid = self.state_to_grid(states[frame])
                im.set_array(grid)
                ax.set_title(f'SHA-256 Grid Morphism - Round {frame}', fontsize=14)
            return [im]
        
        anim = animation.FuncAnimation(fig, animate, frames=len(states), 
                                     interval=100, blit=True)
        
        # Save as gif
        anim.save(save_path, writer='pillow', fps=10)
        plt.close()
        
        return save_path
    
    def run_comprehensive_analysis(self, test_inputs):
        """Run comprehensive analysis on multiple inputs"""
        all_results = []
        
        for input_msg in test_inputs:
            print(f"\nAnalyzing: '{input_msg}'")
            
            # Get internal states
            states = self.sha256_internal_states(input_msg)
            
            # Convert to grids and analyze transformations
            transformations = self.analyze_transformations(states)
            
            # Find patterns
            patterns = self.find_patterns(transformations)
            
            # Calculate statistics
            avg_diffusion = np.mean([t['diffusion_rate'] for t in transformations])
            max_rotation = max([t['rotation_score'] for t in transformations])
            
            result = {
                'input': input_msg,
                'final_hash': hashlib.sha256(input_msg.encode()).hexdigest(),
                'total_rounds': len(states),
                'average_diffusion_rate': avg_diffusion,
                'max_rotation_score': max_rotation,
                'patterns_found': patterns,
                'transformation_summary': {
                    'total_bit_flips': int(sum([t['bit_flips'] for t in transformations])),
                    'avg_row_changes': float(np.mean([t['row_changes'] for t in transformations])),
                    'avg_col_changes': float(np.mean([t['col_changes'] for t in transformations])),
                    'avg_block_changes': float(np.mean([t['block_changes'] for t in transformations]))
                }
            }
            
            all_results.append(result)
            
            # Create visualizations for first input
            if input_msg == test_inputs[0]:
                self.visualize_evolution(states)
                self.create_morphism_animation(states[:32])  # First 32 rounds
                
                # Detailed transformation log
                self.transformation_log = transformations
        
        return all_results
    
    def detect_rubiks_operations(self, transformations):
        """Detect if transformations resemble Rubik's cube operations"""
        rubiks_patterns = {
            'face_rotations': 0,
            'slice_moves': 0,
            'corner_cycles': 0,
            'edge_flips': 0
        }
        
        for t in transformations:
            # Face rotation detection (high block changes, low overall diffusion)
            if t['block_changes'] >= 4 and t['diffusion_rate'] < 0.25:
                rubiks_patterns['face_rotations'] += 1
            
            # Slice move detection (specific row/col changes)
            if t['row_changes'] <= 4 or t['col_changes'] <= 4:
                rubiks_patterns['slice_moves'] += 1
            
            # High rotation score indicates structured movement
            if t['rotation_score'] > 0.5:
                rubiks_patterns['corner_cycles'] += 1
        
        return rubiks_patterns

# Run the simulation
if __name__ == "__main__":
    simulator = SHA256GridSimulator()
    
    # Test inputs
    test_inputs = [
        "hello",
        "hello1",  # One bit difference
        "Hello",   # Case change
        "world",
        "The quick brown fox jumps over the lazy dog",
        "The quick brown fox jumps over the lazy dog."  # One character added
    ]
    
    # Run analysis
    results = simulator.run_comprehensive_analysis(test_inputs)
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"sha256_rubiks_analysis_{timestamp}.json"
    
    with open(output_file, 'w') as f:
        json.dump({
            'analysis_timestamp': timestamp,
            'methodology': 'SHA-256 16x16 Rubik\'s Cube Grid Mapping',
            'results': results,
            'transformation_log': simulator.transformation_log[:10],  # First 10 for brevity
            'rubiks_patterns': simulator.detect_rubiks_operations(simulator.transformation_log)
        }, f, indent=2)
    
    print(f"\nAnalysis complete. Results saved to: {output_file}")
    
    # Print summary
    print("\n" + "="*60)
    print("SHA-256 RUBIK'S CUBE ANALYSIS SUMMARY")
    print("="*60)
    
    for result in results:
        print(f"\nInput: '{result['input']}'")
        print(f"Average Diffusion Rate: {result['average_diffusion_rate']:.3f}")
        print(f"Max Rotation Score: {result['max_rotation_score']:.3f}")
        print(f"Periodic Patterns Found: {len(result['patterns_found']['periodic'])}")
        print(f"Geometric Patterns Found: {len(result['patterns_found']['geometric'])}")
    
    # Rubik's cube pattern analysis
    rubiks = simulator.detect_rubiks_operations(simulator.transformation_log)
    print(f"\nRubik's Cube-like Operations Detected:")
    print(f"Face Rotations: {rubiks['face_rotations']}")
    print(f"Slice Moves: {rubiks['slice_moves']}")
    print(f"Corner Cycles: {rubiks['corner_cycles']}")
    
    print("\nVisualizations created: sha256_grid_evolution.png, sha256_morphism.gif")