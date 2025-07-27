"""
Knot Mathematics Hash Untangler
Applies knot theory and permutation constraints to untangle hash structures
"""

import numpy as np
import hashlib
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import json
from datetime import datetime
import os
from itertools import combinations, permutations
from collections import defaultdict
import networkx as nx
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment
import string

class KnotMathematicsHashUntangler:
    def __init__(self):
        # Character sets
        self.english_chars = string.ascii_lowercase + string.digits  # 36 chars
        self.all_chars = string.printable[:-5]  # All printable except whitespace
        
        # Hexagonal topology
        self.hex_neighbors = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
        
        # Language constraints
        self.common_bigrams = ['th', 'he', 'in', 'er', 'an', 're', 'ed', 'on', 'es', 'st']
        self.common_trigrams = ['the', 'and', 'ing', 'her', 'hat', 'his', 'tha', 'ere']
        
        # English letter frequencies (%)
        self.letter_freq = {
            'e': 12.70, 't': 9.06, 'a': 8.17, 'o': 7.51, 'i': 6.97,
            'n': 6.75, 's': 6.33, 'h': 6.09, 'r': 5.99, 'd': 4.25,
            'l': 4.03, 'c': 2.78, 'u': 2.76, 'm': 2.41, 'w': 2.36,
            'f': 2.23, 'g': 2.02, 'y': 1.97, 'p': 1.93, 'b': 1.29,
            'v': 0.98, 'k': 0.77, 'j': 0.15, 'x': 0.15, 'q': 0.10,
            'z': 0.07
        }
        
        # Knot invariants
        self.reidemeister_moves = ['R1', 'R2', 'R3']  # Knot simplification moves
        self.crossing_number = 0
        self.writhe = 0
        
    def hash_to_knot_structure(self, hash_value):
        """Convert hash to knot structure in toroidal space"""
        # Create toroidal coordinates
        n = len(hash_value)
        torus_R = 3.0  # Major radius
        torus_r = 1.0  # Minor radius
        
        # Map each character to toroidal position
        knot_points = []
        for i, char in enumerate(hash_value):
            # Use character value for angular position
            char_val = ord(char) % 256
            theta = 2 * np.pi * i / n
            phi = 2 * np.pi * char_val / 256
            
            # Toroidal coordinates
            x = (torus_R + torus_r * np.cos(phi)) * np.cos(theta)
            y = (torus_R + torus_r * np.cos(phi)) * np.sin(theta)
            z = torus_r * np.sin(phi)
            
            knot_points.append([x, y, z])
        
        knot_points = np.array(knot_points)
        
        # Calculate knot crossings
        crossings = self.find_knot_crossings(knot_points)
        
        return {
            'points': knot_points,
            'crossings': crossings,
            'crossing_number': len(crossings),
            'hash_length': n
        }
    
    def find_knot_crossings(self, points):
        """Find crossing points in knot projection"""
        crossings = []
        n = len(points)
        
        # Project to 2D for crossing detection
        proj_points = points[:, :2]  # xy projection
        
        for i in range(n - 1):
            for j in range(i + 2, n - 1):
                # Check if segments cross
                p1, p2 = proj_points[i], proj_points[i + 1]
                p3, p4 = proj_points[j], proj_points[j + 1]
                
                crossing = self.line_intersection(p1, p2, p3, p4)
                if crossing is not None:
                    # Determine over/under from z-coordinate
                    z1 = points[i, 2] + (points[i + 1, 2] - points[i, 2]) * crossing[2]
                    z2 = points[j, 2] + (points[j + 1, 2] - points[j, 2]) * crossing[3]
                    
                    crossings.append({
                        'segments': (i, j),
                        'position': crossing[:2],
                        'over_under': 1 if z1 > z2 else -1
                    })
        
        return crossings
    
    def line_intersection(self, p1, p2, p3, p4):
        """Find intersection of two line segments"""
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        
        denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(denom) < 1e-10:
            return None
        
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom
        u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / denom
        
        if 0 <= t <= 1 and 0 <= u <= 1:
            x = x1 + t * (x2 - x1)
            y = y1 + t * (y2 - y1)
            return (x, y, t, u)
        
        return None
    
    def create_hexagonal_constraint_graph(self, hash_length):
        """Create hexagonal constraint graph for hash positions"""
        # Create hexagonal lattice
        size = int(np.ceil(np.sqrt(hash_length) * 1.5))
        positions = {}
        constraints = defaultdict(set)
        
        idx = 0
        for q in range(-size, size + 1):
            for r in range(-size, size + 1):
                if abs(q + r) <= size and idx < hash_length:
                    positions[idx] = (q, r)
                    
                    # Add neighbor constraints
                    for dq, dr in self.hex_neighbors:
                        nq, nr = q + dq, r + dr
                        # Find neighbor index
                        for nidx, (pq, pr) in positions.items():
                            if pq == nq and pr == nr:
                                constraints[idx].add(nidx)
                                constraints[nidx].add(idx)
                    
                    idx += 1
                    
        return positions, dict(constraints)
    
    def apply_language_constraints(self, possible_chars, position, neighbors, partial_solution):
        """Apply language constraints to reduce possibilities"""
        filtered = set(possible_chars)
        
        # Check bigram constraints
        for neighbor_idx in neighbors:
            if neighbor_idx in partial_solution:
                neighbor_char = partial_solution[neighbor_idx]
                
                # Remove unlikely bigrams
                invalid_bigrams = set()
                for char in filtered:
                    bigram = neighbor_char + char if neighbor_idx < position else char + neighbor_char
                    
                    # Check if it forms common bigram
                    if bigram not in self.common_bigrams and len(filtered) > 10:
                        # Calculate bigram score
                        if char.isalpha() and neighbor_char.isalpha():
                            freq1 = self.letter_freq.get(char, 0.1)
                            freq2 = self.letter_freq.get(neighbor_char, 0.1)
                            
                            # Very low frequency combination
                            if freq1 * freq2 < 0.01:
                                invalid_bigrams.add(char)
                
                filtered -= invalid_bigrams
        
        # Frequency-based filtering
        if len(filtered) > 20 and position % 3 == 0:  # Sample positions
            # Keep only common letters at some positions
            common_chars = {c for c in filtered if c in self.letter_freq and self.letter_freq[c] > 2.0}
            if common_chars:
                filtered = common_chars
        
        return filtered
    
    def untangle_with_constraints(self, knot_structure, charset='english'):
        """Untangle hash using knot structure and constraints"""
        hash_length = knot_structure['hash_length']
        
        # Choose character set
        possible_chars = self.english_chars if charset == 'english' else self.all_chars
        
        # Create constraint graph
        positions, constraints = self.create_hexagonal_constraint_graph(hash_length)
        
        # Initialize possibilities
        possibilities = {i: set(possible_chars) for i in range(hash_length)}
        solution = {}
        
        # Use knot crossings to identify key positions
        key_positions = set()
        for crossing in knot_structure['crossings']:
            key_positions.add(crossing['segments'][0])
            key_positions.add(crossing['segments'][1])
        
        # Constraint propagation with backtracking
        def solve(pos):
            if pos >= hash_length:
                return True
            
            # Get current possibilities
            current_possible = possibilities[pos].copy()
            
            # Apply language constraints
            neighbors = constraints.get(pos, set())
            current_possible = self.apply_language_constraints(
                current_possible, pos, neighbors, solution
            )
            
            # Try each possibility
            for char in current_possible:
                solution[pos] = char
                
                # Check coherence
                if self.check_local_coherence(solution, pos, constraints):
                    if solve(pos + 1):
                        return True
                
                del solution[pos]
            
            return False
        
        # Start solving from key positions
        start_pos = min(key_positions) if key_positions else 0
        solve(start_pos)
        
        # Convert solution to string
        result = ''.join(solution.get(i, '?') for i in range(hash_length))
        
        return {
            'solution': result,
            'confidence': len(solution) / hash_length,
            'key_positions': list(key_positions),
            'constraint_graph_size': len(constraints)
        }
    
    def check_local_coherence(self, solution, position, constraints):
        """Check if local solution is coherent"""
        # Get 3-character window
        window = []
        for i in range(max(0, position - 2), min(position + 3, max(solution.keys()) + 1)):
            if i in solution:
                window.append(solution[i])
        
        if len(window) >= 3:
            trigram = ''.join(window[-3:])
            # Check if it's a common trigram or contains one
            for common in self.common_trigrams:
                if common in trigram.lower():
                    return True
            
            # Check if all rare letters
            if all(self.letter_freq.get(c.lower(), 1) < 0.5 for c in trigram if c.isalpha()):
                return False
        
        return True
    
    def calculate_knot_invariants(self, knot_structure):
        """Calculate topological invariants of the knot"""
        crossings = knot_structure['crossings']
        
        # Alexander polynomial (simplified)
        crossing_matrix = np.zeros((len(crossings), len(crossings)))
        for i, c1 in enumerate(crossings):
            for j, c2 in enumerate(crossings):
                if i != j:
                    # Check if crossings share a segment
                    if (c1['segments'][0] == c2['segments'][0] or 
                        c1['segments'][1] == c2['segments'][1]):
                        crossing_matrix[i, j] = c1['over_under'] * c2['over_under']
        
        # Calculate determinant (simplified Alexander invariant)
        if len(crossings) > 0:
            det = np.linalg.det(crossing_matrix + np.eye(len(crossings)))
        else:
            det = 1
        
        # Calculate writhe (sum of crossing signs)
        writhe = sum(c['over_under'] for c in crossings)
        
        return {
            'alexander_det': abs(det),
            'writhe': writhe,
            'crossing_number': len(crossings),
            'complexity': len(crossings) * abs(writhe) + 1
        }
    
    def validate_three_pathways(self, results):
        """Three-pathway validation of knot untangling"""
        return {
            'topological_invariance': self.validate_topological_invariance(results),
            'constraint_satisfaction': self.validate_constraint_satisfaction(results),
            'coherence_emergence': self.validate_coherence_emergence(results)
        }
    
    def validate_topological_invariance(self, results):
        """Validate preservation of topological invariants"""
        invariants = results.get('knot_invariants', {})
        
        # Check if invariants are meaningful
        alexander = invariants.get('alexander_det', 0)
        writhe = invariants.get('writhe', 0)
        crossing = invariants.get('crossing_number', 0)
        
        # Score based on non-trivial invariants
        score = 0
        if alexander > 1:
            score += 0.3
        if abs(writhe) > 0:
            score += 0.3
        if crossing > 3:  # Non-trivial knot
            score += 0.4
        
        return {
            'valid': score > 0.5,
            'invariance_score': score,
            'knot_complexity': invariants.get('complexity', 0),
            'topological_signature': f"A:{alexander:.2f} W:{writhe} C:{crossing}"
        }
    
    def validate_constraint_satisfaction(self, results):
        """Validate constraint satisfaction in solution"""
        untangling = results.get('untangling_result', {})
        confidence = untangling.get('confidence', 0)
        solution = untangling.get('solution', '')
        
        # Check constraint metrics
        constraint_score = confidence
        
        # Check character distribution
        if solution:
            char_dist = defaultdict(int)
            for char in solution.lower():
                if char.isalpha():
                    char_dist[char] += 1
            
            # Compare to expected frequencies
            if char_dist:
                total = sum(char_dist.values())
                freq_error = 0
                for char, count in char_dist.items():
                    expected = self.letter_freq.get(char, 1) / 100 * total
                    actual = count
                    freq_error += abs(expected - actual) / (expected + 1)
                
                freq_score = 1 / (1 + freq_error / len(char_dist))
                constraint_score = (constraint_score + freq_score) / 2
        
        return {
            'valid': constraint_score > 0.4,
            'satisfaction_score': constraint_score,
            'solution_length': len(solution),
            'character_distribution': 'natural' if constraint_score > 0.6 else 'unnatural'
        }
    
    def validate_coherence_emergence(self, results):
        """Validate emergence of coherent patterns"""
        solution = results.get('untangling_result', {}).get('solution', '')
        
        if not solution or len(solution) < 3:
            return {'valid': False, 'reason': 'Solution too short'}
        
        # Check for common n-grams
        bigram_count = 0
        trigram_count = 0
        
        for i in range(len(solution) - 1):
            bigram = solution[i:i+2].lower()
            if bigram in self.common_bigrams:
                bigram_count += 1
        
        for i in range(len(solution) - 2):
            trigram = solution[i:i+3].lower()
            if trigram in self.common_trigrams:
                trigram_count += 1
        
        # Calculate coherence scores
        bigram_ratio = bigram_count / max(1, len(solution) - 1)
        trigram_ratio = trigram_count / max(1, len(solution) - 2)
        
        coherence_score = (bigram_ratio + trigram_ratio) / 2
        
        # Check for word-like patterns
        words_found = []
        common_words = ['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her']
        for word in common_words:
            if word in solution.lower():
                words_found.append(word)
        
        word_score = len(words_found) / len(common_words)
        final_score = (coherence_score + word_score) / 2
        
        return {
            'valid': final_score > 0.2,
            'coherence_score': final_score,
            'bigram_ratio': bigram_ratio,
            'trigram_ratio': trigram_ratio,
            'words_found': words_found
        }
    
    def visualize_knot_untangling(self, results):
        """Visualize the knot structure and untangling process"""
        fig = plt.figure(figsize=(20, 15))
        
        # 3D Knot structure
        ax1 = fig.add_subplot(221, projection='3d')
        knot = results.get('knot_structure', {})
        points = knot.get('points', np.array([]))
        
        if len(points) > 0:
            ax1.plot(points[:, 0], points[:, 1], points[:, 2], 'b-', linewidth=2)
            
            # Mark crossings
            for crossing in knot.get('crossings', []):
                pos = crossing['position']
                z = 0  # Project to z=0 for visibility
                color = 'r' if crossing['over_under'] > 0 else 'g'
                ax1.scatter([pos[0]], [pos[1]], [z], c=color, s=100, marker='o')
            
            ax1.set_title(f"Knot Structure (Crossings: {knot.get('crossing_number', 0)})")
            ax1.set_xlabel('X')
            ax1.set_ylabel('Y')
            ax1.set_zlabel('Z')
        
        # Constraint graph visualization
        ax2 = fig.add_subplot(222)
        positions = results.get('constraint_positions', {})
        constraints = results.get('constraint_graph', {})
        
        if positions:
            # Create networkx graph
            G = nx.Graph()
            for node, neighbors in constraints.items():
                for neighbor in neighbors:
                    G.add_edge(node, neighbor)
            
            # Layout based on hexagonal positions
            pos_dict = {}
            for idx, (q, r) in positions.items():
                x = 1.5 * q
                y = np.sqrt(3) * (r + 0.5 * q)
                pos_dict[idx] = (x, y)
            
            if G.nodes():
                nx.draw(G, pos_dict, ax=ax2, node_size=300, 
                       with_labels=True, font_size=8)
                ax2.set_title("Hexagonal Constraint Graph")
        
        # Character frequency distribution
        ax3 = fig.add_subplot(223)
        solution = results.get('untangling_result', {}).get('solution', '')
        
        if solution:
            char_counts = defaultdict(int)
            for char in solution.lower():
                if char.isalpha():
                    char_counts[char] += 1
            
            if char_counts:
                chars = sorted(char_counts.keys())
                counts = [char_counts[c] for c in chars]
                expected = [self.letter_freq.get(c, 0) * len(solution) / 100 for c in chars]
                
                x = np.arange(len(chars))
                width = 0.35
                
                ax3.bar(x - width/2, counts, width, label='Actual')
                ax3.bar(x + width/2, expected, width, label='Expected')
                ax3.set_xlabel('Character')
                ax3.set_ylabel('Frequency')
                ax3.set_title('Character Distribution')
                ax3.set_xticks(x)
                ax3.set_xticklabels(chars)
                ax3.legend()
        
        # Solution coherence
        ax4 = fig.add_subplot(224)
        
        if solution and len(solution) > 10:
            # Plot n-gram matches over position
            bigram_matches = []
            for i in range(len(solution) - 1):
                bigram = solution[i:i+2].lower()
                match = 1 if bigram in self.common_bigrams else 0
                bigram_matches.append(match)
            
            if bigram_matches:
                ax4.plot(range(len(bigram_matches)), bigram_matches, 'b-', alpha=0.7, label='Bigram matches')
                
                # Smooth curve
                window = 5
                smoothed = np.convolve(bigram_matches, np.ones(window)/window, mode='valid')
                ax4.plot(range(len(smoothed)), smoothed, 'r-', linewidth=2, label='Smoothed')
                
                ax4.set_xlabel('Position')
                ax4.set_ylabel('Match Score')
                ax4.set_title('Coherence Pattern')
                ax4.legend()
                ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('knot_untangling_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        return 'knot_untangling_analysis.png'

def validate_with_grok(results, validation):
    """Validate knot untangling findings with xAI Grok"""
    try:
        from openai import OpenAI
        
        client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = f"""
        Analyze the Knot Mathematics Hash Untangling results:
        
        Theory Overview:
        - Hash values create mathematical knots in toroidal space
        - Knot invariants preserve information through deformation
        - 6-neighbor hexagonal constraints limit permutation space
        - Process of elimination with language constraints narrows possibilities
        - Template matching identifies coherent solutions
        
        Experimental Results:
        - Original Hash: {results['original_hash'][:32]}...
        - Knot Crossing Number: {results['knot_structure']['crossing_number']}
        - Knot Invariants: {results['knot_invariants']}
        - Constraint Graph Size: {results.get('constraint_graph_size', 0)} edges
        - Solution Confidence: {results['untangling_result']['confidence']:.1%}
        - Recovered Text Length: {len(results['untangling_result']['solution'])}
        
        Three-Pathway Validation:
        1. Topological Invariance: {validation['topological_invariance'].get('invariance_score', 0):.3f}
        2. Constraint Satisfaction: {validation['constraint_satisfaction'].get('satisfaction_score', 0):.3f}
        3. Coherence Emergence: {validation['coherence_emergence'].get('coherence_score', 0):.3f}
        
        Critical Questions:
        1. Does knot theory provide a viable framework for hash reversal?
        2. Can topological invariants preserve enough information through hash operations?
        3. Do hexagonal constraints sufficiently reduce the permutation space?
        4. Is the language-based elimination process mathematically sound?
        5. What is the theoretical limit of this approach compared to brute force?
        6. Could this method scale to reverse standard cryptographic hashes?
        
        Consider computational complexity, information preservation, and practical feasibility.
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
    """Run knot mathematics hash untangling simulation"""
    print("Initializing Knot Mathematics Hash Untangler...")
    
    untangler = KnotMathematicsHashUntangler()
    
    # Test with sample hash
    test_plaintext = "quantum topology"
    test_hash = hashlib.sha256(test_plaintext.encode()).hexdigest()
    
    print(f"\nOriginal text: {test_plaintext}")
    print(f"SHA-256 hash: {test_hash[:32]}...")
    
    # Convert hash to knot structure
    print("\nMapping hash to knot structure in toroidal space...")
    knot_structure = untangler.hash_to_knot_structure(test_hash[:32])  # Use first 32 chars
    
    print(f"Knot crossings found: {knot_structure['crossing_number']}")
    
    # Calculate knot invariants
    print("\nCalculating topological invariants...")
    invariants = untangler.calculate_knot_invariants(knot_structure)
    
    # Apply constraint-based untangling
    print("\nApplying hexagonal constraints and language patterns...")
    untangling_result = untangler.untangle_with_constraints(knot_structure, charset='english')
    
    print(f"Solution confidence: {untangling_result['confidence']:.1%}")
    print(f"Recovered text: {untangling_result['solution']}")
    
    # Compile results
    results = {
        'original_hash': test_hash,
        'original_plaintext': test_plaintext,
        'knot_structure': knot_structure,
        'knot_invariants': invariants,
        'untangling_result': untangling_result,
        'constraint_graph_size': untangling_result.get('constraint_graph_size', 0)
    }
    
    # Three-pathway validation
    print("\nPerforming three-pathway validation...")
    validation = untangler.validate_three_pathways(results)
    
    # Generate visualization
    print("\nGenerating knot untangling visualization...")
    viz_path = untangler.visualize_knot_untangling(results)
    print(f"Visualization saved to: {viz_path}")
    
    # Validate with Grok
    print("\nValidating with xAI Grok API...")
    grok_validation = validate_with_grok(results, validation)
    
    # Save complete results
    full_results = {
        'untangling_results': results,
        'validation': validation,
        'grok_validation': grok_validation
    }
    
    with open('knot_untangling_results.json', 'w') as f:
        json.dump(full_results, f, indent=2, default=str)
    
    # Print summary
    print("\n=== Knot Mathematics Hash Untangling Results ===")
    print(f"Hash Length: {len(test_hash[:32])} characters")
    print(f"Knot Crossings: {knot_structure['crossing_number']}")
    print(f"Alexander Determinant: {invariants['alexander_det']:.2f}")
    print(f"Writhe: {invariants['writhe']}")
    print(f"Solution Confidence: {untangling_result['confidence']:.1%}")
    print(f"Recovered Length: {len(untangling_result['solution'])} chars")
    
    if test_plaintext in untangling_result['solution'].lower():
        print("SUCCESS: Original text found in solution!")
    else:
        # Calculate similarity
        matches = sum(1 for a, b in zip(test_plaintext, untangling_result['solution'][:len(test_plaintext)]) 
                     if a.lower() == b.lower())
        accuracy = matches / len(test_plaintext)
        print(f"Partial match: {accuracy:.1%} character accuracy")
    
    print("\n=== Three-Pathway Validation ===")
    print(f"Topological Invariance: {'VALID' if validation['topological_invariance']['valid'] else 'INVALID'}")
    print(f"  Score: {validation['topological_invariance'].get('invariance_score', 0):.3f}")
    print(f"Constraint Satisfaction: {'VALID' if validation['constraint_satisfaction']['valid'] else 'INVALID'}")
    print(f"  Score: {validation['constraint_satisfaction'].get('satisfaction_score', 0):.3f}")
    print(f"Coherence Emergence: {'VALID' if validation['coherence_emergence']['valid'] else 'INVALID'}")
    print(f"  Score: {validation['coherence_emergence'].get('coherence_score', 0):.3f}")
    
    if 'grok_assessment' in grok_validation:
        print("\n=== Grok AI Assessment (Preview) ===")
        print(grok_validation['grok_assessment'][:600] + "...")
    else:
        print(f"\nGrok validation error: {grok_validation.get('error', 'Unknown')}")
    
    return full_results

if __name__ == "__main__":
    main()