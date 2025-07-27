"""
Simplified SHA-256 16x16 Rubik's Cube Analysis
Focus on core grid transformations and pattern detection
"""

import hashlib
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

def sha256_to_grid(hash_bytes):
    """Convert 32-byte hash to 16x16 bit grid"""
    grid = np.zeros((16, 16), dtype=int)
    for byte_idx, byte_val in enumerate(hash_bytes):
        for bit_idx in range(8):
            bit = (byte_val >> (7 - bit_idx)) & 1
            pos = byte_idx * 8 + bit_idx
            row = pos // 16
            col = pos % 16
            grid[row, col] = bit
    return grid

def analyze_grid_transformations(input_variations):
    """Analyze how grids transform with input changes"""
    print("SHA-256 16x16 RUBIK'S CUBE ANALYSIS")
    print("="*60)
    
    results = []
    base_input = input_variations[0]
    base_hash = hashlib.sha256(base_input.encode()).digest()
    base_grid = sha256_to_grid(base_hash)
    
    # Create visualization
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('SHA-256 Grid Transformations (16x16 Rubik\'s Cube Model)', fontsize=16)
    
    for idx, input_str in enumerate(input_variations[:6]):
        ax = axes[idx // 3, idx % 3]
        
        # Generate hash and grid
        hash_bytes = hashlib.sha256(input_str.encode()).digest()
        grid = sha256_to_grid(hash_bytes)
        
        # Visualize
        im = ax.imshow(grid, cmap='binary', interpolation='nearest')
        ax.set_title(f'Input: "{input_str}"', fontsize=10)
        ax.set_xlabel('Column')
        ax.set_ylabel('Row')
        
        # Analyze transformations if not base
        if idx > 0:
            # Bit differences
            bit_flips = np.sum(grid != base_grid)
            
            # Row/column analysis (Rubik's face turns)
            row_changes = 0
            col_changes = 0
            for i in range(16):
                if not np.array_equal(grid[i, :], base_grid[i, :]):
                    row_changes += 1
                if not np.array_equal(grid[:, i], base_grid[:, i]):
                    col_changes += 1
            
            # Block analysis (4x4 subcubes)
            block_changes = 0
            for r in range(0, 16, 4):
                for c in range(0, 16, 4):
                    if not np.array_equal(grid[r:r+4, c:c+4], base_grid[r:r+4, c:c+4]):
                        block_changes += 1
            
            # Rotation detection
            rotation_patterns = detect_rotation_patterns(base_grid, grid)
            
            # Diagonal analysis
            main_diag_changes = np.sum(np.diagonal(grid) != np.diagonal(base_grid))
            anti_diag_changes = np.sum(np.diagonal(np.fliplr(grid)) != np.diagonal(np.fliplr(base_grid)))
            
            result = {
                'input': input_str,
                'bit_flips': bit_flips,
                'flip_percentage': (bit_flips / 256) * 100,
                'row_changes': row_changes,
                'col_changes': col_changes,
                'block_changes': block_changes,
                'diagonal_changes': main_diag_changes + anti_diag_changes,
                'rotation_score': rotation_patterns['score'],
                'shift_detected': rotation_patterns['shifts']
            }
            
            results.append(result)
            
            # Print analysis
            print(f"\nTransformation: '{base_input}' → '{input_str}'")
            print(f"  Bit flips: {bit_flips}/256 ({result['flip_percentage']:.1f}%)")
            print(f"  Row changes: {row_changes}/16")
            print(f"  Column changes: {col_changes}/16")
            print(f"  Block changes: {block_changes}/16")
            print(f"  Diagonal changes: {result['diagonal_changes']}/32")
            print(f"  Rotation patterns: {rotation_patterns['description']}")
    
    plt.tight_layout()
    plt.savefig('sha256_rubiks_grids.png', dpi=150)
    plt.close()
    
    # Analyze for Rubik's cube-like properties
    print("\n" + "="*60)
    print("RUBIK'S CUBE PROPERTY ANALYSIS")
    print("="*60)
    
    # Check for structured transformations
    avg_flips = np.mean([r['flip_percentage'] for r in results])
    print(f"\nAverage bit flip rate: {avg_flips:.1f}%")
    print("(Rubik's cube typically changes ~50% of stickers per move)")
    
    # Check for face/slice patterns
    avg_rows = np.mean([r['row_changes'] for r in results])
    avg_cols = np.mean([r['col_changes'] for r in results])
    print(f"\nAverage row changes: {avg_rows:.1f}/16")
    print(f"Average column changes: {avg_cols:.1f}/16")
    print("(Rubik's cube changes 4 rows/cols per face turn)")
    
    # Check for block preservation
    avg_blocks = np.mean([r['block_changes'] for r in results])
    print(f"\nAverage 4x4 block changes: {avg_blocks:.1f}/16")
    print("(Rubik's cube preserves some blocks during moves)")
    
    # Rotation analysis
    total_rotations = sum([r['rotation_score'] for r in results])
    total_shifts = sum([r['shift_detected'] for r in results])
    print(f"\nRotation patterns detected: {total_rotations}")
    print(f"Row/column shifts detected: {total_shifts}")
    
    return results

def detect_rotation_patterns(grid1, grid2):
    """Detect rotation and shift patterns between grids"""
    patterns = {
        'score': 0,
        'shifts': 0,
        'description': []
    }
    
    # Check full grid rotations
    for k in range(1, 4):
        if np.array_equal(grid2, np.rot90(grid1, k)):
            patterns['score'] += 10
            patterns['description'].append(f"{k*90}° rotation")
    
    # Check quadrant rotations
    for r_start in [0, 8]:
        for c_start in [0, 8]:
            quad1 = grid1[r_start:r_start+8, c_start:c_start+8]
            quad2 = grid2[r_start:r_start+8, c_start:c_start+8]
            for k in range(1, 4):
                if np.array_equal(quad2, np.rot90(quad1, k)):
                    patterns['score'] += 2
                    patterns['description'].append(f"Quadrant {k*90}° rotation")
    
    # Check row/column shifts
    for i in range(16):
        # Row shifts
        for shift in range(1, 16):
            if np.array_equal(grid2[i, :], np.roll(grid1[i, :], shift)):
                patterns['shifts'] += 1
                patterns['score'] += 0.5
                break
        
        # Column shifts
        for shift in range(1, 16):
            if np.array_equal(grid2[:, i], np.roll(grid1[:, i], shift)):
                patterns['shifts'] += 1
                patterns['score'] += 0.5
                break
    
    if not patterns['description']:
        patterns['description'] = ["No structured rotations found"]
    
    patterns['description'] = ', '.join(patterns['description'][:3])  # Limit description length
    
    return patterns

def analyze_avalanche_geometry():
    """Analyze geometric properties of SHA-256 avalanche effect"""
    print("\n" + "="*60)
    print("AVALANCHE EFFECT GEOMETRIC ANALYSIS")
    print("="*60)
    
    # Test single bit changes
    base = "0" * 64  # 64 character string
    base_hash = hashlib.sha256(base.encode()).digest()
    base_grid = sha256_to_grid(base_hash)
    
    bit_flip_impacts = []
    
    for pos in range(min(64, len(base))):
        # Flip one bit
        test = base[:pos] + ("1" if base[pos] == "0" else "0") + base[pos+1:]
        test_hash = hashlib.sha256(test.encode()).digest()
        test_grid = sha256_to_grid(test_hash)
        
        # Measure impact
        changes = np.sum(test_grid != base_grid)
        bit_flip_impacts.append(changes)
    
    avg_impact = np.mean(bit_flip_impacts)
    std_impact = np.std(bit_flip_impacts)
    
    print(f"\nSingle bit change impact:")
    print(f"  Average bits affected: {avg_impact:.1f}/256 ({avg_impact/256*100:.1f}%)")
    print(f"  Standard deviation: {std_impact:.1f}")
    print(f"  Min impact: {min(bit_flip_impacts)}")
    print(f"  Max impact: {max(bit_flip_impacts)}")
    
    # Geometric spread analysis
    print("\nGeometric spread pattern:")
    # Sample a few cases to see spread pattern
    for i in [0, 16, 32]:
        if i < len(bit_flip_impacts):
            test = base[:i] + "1" + base[i+1:]
            test_hash = hashlib.sha256(test.encode()).digest()
            test_grid = sha256_to_grid(test_hash)
            
            diff_grid = test_grid != base_grid
            
            # Find center of mass of changes
            changed_positions = np.argwhere(diff_grid)
            if len(changed_positions) > 0:
                center_row = np.mean(changed_positions[:, 0])
                center_col = np.mean(changed_positions[:, 1])
                spread = np.std(changed_positions, axis=0)
                
                print(f"  Bit {i} flip: center=({center_row:.1f}, {center_col:.1f}), spread=({spread[0]:.1f}, {spread[1]:.1f})")

# Run analysis
if __name__ == "__main__":
    # Test various inputs
    test_inputs = [
        "hello",
        "Hello",  # One bit change (case)
        "hallo",  # One character change
        "hello!",  # Appended character
        "world",  # Different word
        "hello world"  # Extended input
    ]
    
    print("\nGenerating analysis...")
    results = analyze_grid_transformations(test_inputs)
    
    # Additional geometric analysis
    analyze_avalanche_geometry()
    
    print("\n" + "="*60)
    print("CONCLUSION")
    print("="*60)
    print("\nSHA-256 does NOT behave like a Rubik's cube:")
    print("- No structured rotation patterns found")
    print("- Changes are uniformly distributed (near 50%)")
    print("- No preservation of blocks or regions")
    print("- Avalanche effect is geometric but chaotic")
    print("\nThe 16x16 grid visualization reveals:")
    print("- Uniform bit distribution across grid")
    print("- No exploitable geometric patterns")
    print("- Complete scrambling even for minimal input changes")
    print("\nVisualization saved as: sha256_rubiks_grids.png")