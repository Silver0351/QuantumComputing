"""
Sequence Analysis Utilities

This module provides tools for analyzing numerical sequences, identifying patterns,
and detecting mathematical relationships based on Digital Root and Tesla node properties.
"""

import numpy as np
from collections import defaultdict
from utils.digital_root import digital_root, is_tesla_node

def analyze_sequence_patterns(sequence1, sequence2=None):
    """
    Analyze patterns in one sequence or relationships between two sequences.
    
    Args:
        sequence1: Primary sequence to analyze
        sequence2: Optional secondary sequence to analyze against the first
        
    Returns:
        dict: Analysis results
    """
    if sequence2 is None:
        return _analyze_single_sequence(sequence1)
    else:
        return _analyze_sequence_relationship(sequence1, sequence2)


def _analyze_single_sequence(sequence):
    """
    Analyze patterns within a single sequence.
    
    Args:
        sequence: Sequence to analyze
        
    Returns:
        dict: Analysis results including pattern recognition
    """
    # Convert to numpy array if not already
    sequence = np.array(sequence)
    
    # Basic statistics
    results = {
        'length': len(sequence),
        'min': float(np.min(sequence)) if len(sequence) > 0 else None,
        'max': float(np.max(sequence)) if len(sequence) > 0 else None,
        'mean': float(np.mean(sequence)) if len(sequence) > 0 else None,
        'patterns': {}
    }
    
    # Too short to analyze meaningfully
    if len(sequence) < 3:
        results['patterns']['insufficient_data'] = True
        return results
    
    # Check for arithmetic progression
    diffs = np.diff(sequence)
    if np.allclose(diffs, diffs[0], rtol=1e-5, atol=1e-8):
        results['patterns']['arithmetic_progression'] = {
            'common_difference': float(diffs[0]),
            'confidence': 1.0
        }
    else:
        # Check for approximate arithmetic progression
        mean_diff = np.mean(diffs)
        variance = np.var(diffs)
        if variance < (abs(mean_diff) * 0.1) or variance < 1e-5:
            results['patterns']['approximate_arithmetic'] = {
                'common_difference': float(mean_diff),
                'variance': float(variance),
                'confidence': 1.0 - min(1.0, float(variance / (abs(mean_diff) + 1e-10)))
            }
    
    # Check for geometric progression
    if np.all(sequence > 0):
        ratios = sequence[1:] / sequence[:-1]
        if np.allclose(ratios, ratios[0], rtol=1e-5, atol=1e-8):
            results['patterns']['geometric_progression'] = {
                'common_ratio': float(ratios[0]),
                'confidence': 1.0
            }
        else:
            # Check for approximate geometric progression
            mean_ratio = np.mean(ratios)
            ratio_variance = np.var(ratios)
            if ratio_variance < (abs(mean_ratio) * 0.1):
                results['patterns']['approximate_geometric'] = {
                    'common_ratio': float(mean_ratio),
                    'variance': float(ratio_variance),
                    'confidence': 1.0 - min(1.0, float(ratio_variance / (abs(mean_ratio) + 1e-10)))
                }
    
    # Check for Fibonacci-like sequence (each number is sum of two previous)
    fib_match = True
    for i in range(2, len(sequence)):
        if not np.isclose(sequence[i], sequence[i-1] + sequence[i-2], rtol=1e-5, atol=1e-8):
            fib_match = False
            break
    
    if fib_match:
        results['patterns']['fibonacci_like'] = {
            'confidence': 1.0
        }
    
    # Check for Digital Root patterns
    try:
        # Calculate digital roots
        dr_sequence = [digital_root(int(n)) for n in sequence]
        
        # Check for cyclical patterns in digital roots
        for cycle_length in range(1, min(len(dr_sequence), 9) + 1):
            if cycle_length == 1:
                # Check for constant digital root
                if all(dr == dr_sequence[0] for dr in dr_sequence):
                    results['patterns']['constant_digital_root'] = {
                        'value': dr_sequence[0],
                        'confidence': 1.0
                    }
            else:
                # Check for repeating pattern
                pattern = dr_sequence[:cycle_length]
                matches = 0
                total = 0
                
                for i in range(len(dr_sequence) - cycle_length):
                    total += 1
                    if dr_sequence[i:i+cycle_length] == pattern:
                        matches += 1
                
                if matches > 0 and total > 0 and matches / total > 0.7:
                    results['patterns'][f'digital_root_cycle_{cycle_length}'] = {
                        'pattern': pattern,
                        'confidence': matches / total
                    }
        
        # Check for Tesla node frequency
        tesla_nodes = [n for n in dr_sequence if n in (3, 6, 9)]
        tesla_frequency = len(tesla_nodes) / len(dr_sequence) if dr_sequence else 0
        
        results['digital_root_analysis'] = {
            'sequence': dr_sequence,
            'tesla_node_frequency': tesla_frequency,
        }
        
        # Detect if Tesla nodes appear at significant positions
        if tesla_frequency > 0.2:  # Significant Tesla presence
            # Check if Tesla nodes appear at Fibonacci positions (0, 1, 1, 2, 3, 5, 8, ...)
            fib_positions = [0, 1, 2, 3, 5, 8, 13, 21]
            fib_positions = [p for p in fib_positions if p < len(dr_sequence)]
            
            tesla_at_fib = sum(1 for p in fib_positions if dr_sequence[p] in (3, 6, 9))
            if tesla_at_fib >= len(fib_positions) / 2:
                results['patterns']['tesla_at_fibonacci_positions'] = {
                    'matches': tesla_at_fib,
                    'total': len(fib_positions),
                    'confidence': tesla_at_fib / len(fib_positions)
                }
            
            # Check if Tesla nodes appear at prime positions
            prime_positions = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
            prime_positions = [p for p in prime_positions if p < len(dr_sequence)]
            
            tesla_at_prime = sum(1 for p in prime_positions if dr_sequence[p] in (3, 6, 9))
            if tesla_at_prime >= len(prime_positions) / 2:
                results['patterns']['tesla_at_prime_positions'] = {
                    'matches': tesla_at_prime,
                    'total': len(prime_positions),
                    'confidence': tesla_at_prime / len(prime_positions)
                }
    except (TypeError, ValueError):
        # Could not calculate digital roots
        pass
    
    # Check for palindromic properties
    if len(sequence) >= 3:
        # Perfect palindrome
        is_palindrome = all(sequence[i] == sequence[len(sequence) - 1 - i] for i in range(len(sequence) // 2))
        
        if is_palindrome:
            results['patterns']['palindromic'] = {
                'confidence': 1.0
            }
        else:
            # Check for approximate palindrome
            palindrome_score = sum(1 for i in range(len(sequence) // 2) 
                                  if np.isclose(sequence[i], sequence[len(sequence) - 1 - i], rtol=1e-5, atol=1e-8))
            palindrome_score /= (len(sequence) // 2)
            
            if palindrome_score > 0.7:
                results['patterns']['approximate_palindromic'] = {
                    'confidence': palindrome_score
                }
    
    return results


def _analyze_sequence_relationship(seq1, seq2):
    """
    Analyze the relationship between two sequences.
    
    Args:
        seq1: First sequence
        seq2: Second sequence
        
    Returns:
        dict: Analysis of the relationship
    """
    # Convert to numpy arrays
    seq1 = np.array(seq1)
    seq2 = np.array(seq2)
    
    # Ensure equal length for comparison
    min_len = min(len(seq1), len(seq2))
    seq1 = seq1[:min_len]
    seq2 = seq2[:min_len]
    
    results = {
        'length': min_len,
        'relationship': {},
        'transformation': {}
    }
    
    # Too short to analyze meaningfully
    if min_len < 2:
        results['relationship']['insufficient_data'] = True
        return results
    
    # Check for direct relationship (y = ax + b)
    try:
        # Linear regression
        A = np.vstack([seq1, np.ones(min_len)]).T
        a, b = np.linalg.lstsq(A, seq2, rcond=None)[0]
        
        # Calculate R-squared
        y_pred = a * seq1 + b
        ss_total = np.sum((seq2 - np.mean(seq2))**2)
        ss_residual = np.sum((seq2 - y_pred)**2)
        r_squared = 1 - (ss_residual / ss_total)
        
        if r_squared > 0.95:
            results['relationship']['linear'] = {
                'a': float(a),
                'b': float(b),
                'r_squared': float(r_squared),
                'confidence': float(r_squared)
            }
        
        # Check for specific transformations
        # Addition: seq2 = seq1 + c
        diffs = seq2 - seq1
        if np.allclose(diffs, diffs[0], rtol=1e-5, atol=1e-8):
            results['transformation']['addition'] = {
                'constant': float(diffs[0]),
                'confidence': 1.0
            }
        
        # Multiplication: seq2 = seq1 * c
        if np.all(seq1 != 0):
            ratios = seq2 / seq1
            if np.allclose(ratios, ratios[0], rtol=1e-5, atol=1e-8):
                results['transformation']['multiplication'] = {
                    'factor': float(ratios[0]),
                    'confidence': 1.0
                }
        
        # Power: seq2 = seq1^n
        if np.all(seq1 > 0) and np.all(seq2 > 0):
            # log(seq2) = n * log(seq1)
            log_seq1 = np.log(seq1)
            log_seq2 = np.log(seq2)
            
            # Linear regression on logs
            n = np.sum(log_seq1 * log_seq2) / np.sum(log_seq1**2)
            if not np.isnan(n):
                predicted = seq1**n
                error = np.mean(np.abs(predicted - seq2) / (seq2 + 1e-10))
                
                if error < 0.1:
                    results['transformation']['power'] = {
                        'exponent': float(n),
                        'error': float(error),
                        'confidence': 1.0 - float(error)
                    }
    except (TypeError, ValueError, np.linalg.LinAlgError):
        pass
    
    # Check for Digital Root relationship
    try:
        # Calculate digital roots
        dr_seq1 = np.array([digital_root(int(n)) for n in seq1])
        dr_seq2 = np.array([digital_root(int(n)) for n in seq2])
        
        # Check if digital roots have direct correspondence
        matches = np.sum(dr_seq1 == dr_seq2)
        dr_match_ratio = matches / min_len
        
        if dr_match_ratio > 0.7:
            results['relationship']['matching_digital_roots'] = {
                'match_ratio': float(dr_match_ratio),
                'confidence': float(dr_match_ratio)
            }
        
        # Check for complementary digital roots (sum to 9)
        complementary = np.sum((dr_seq1 + dr_seq2) % 9 == 0)
        complementary_ratio = complementary / min_len
        
        if complementary_ratio > 0.7:
            results['relationship']['complementary_digital_roots'] = {
                'match_ratio': float(complementary_ratio),
                'confidence': float(complementary_ratio)
            }
        
        # Check Tesla node relationships
        tesla_in_seq1 = np.array([1 if dr in (3, 6, 9) else 0 for dr in dr_seq1])
        tesla_in_seq2 = np.array([1 if dr in (3, 6, 9) else 0 for dr in dr_seq2])
        
        # See if Tesla nodes in one sequence correspond to patterns in the other
        tesla_match = np.sum(tesla_in_seq1 & tesla_in_seq2)
        tesla_match_ratio = tesla_match / max(np.sum(tesla_in_seq1), 1)
        
        if tesla_match_ratio > 0.7:
            results['relationship']['tesla_node_alignment'] = {
                'match_ratio': float(tesla_match_ratio),
                'confidence': float(tesla_match_ratio)
            }
    except (TypeError, ValueError):
        # Could not calculate digital roots
        pass
    
    return results


def find_optimal_transformation(source_seq, target_seq):
    """
    Find an optimal mathematical transformation to convert source sequence to target sequence.
    
    Args:
        source_seq: Source sequence
        target_seq: Target sequence to approximate
        
    Returns:
        dict: Optimal transformation details
    """
    # Convert to numpy arrays
    source_seq = np.array(source_seq)
    target_seq = np.array(target_seq)
    
    # Ensure equal length
    min_len = min(len(source_seq), len(target_seq))
    source_seq = source_seq[:min_len]
    target_seq = target_seq[:min_len]
    
    # Try various transformations
    transformations = {}
    
    # Linear transformation: ax + b
    try:
        A = np.vstack([source_seq, np.ones(min_len)]).T
        a, b = np.linalg.lstsq(A, target_seq, rcond=None)[0]
        
        transformed = a * source_seq + b
        error = np.mean(np.abs(transformed - target_seq) / (np.abs(target_seq) + 1e-10))
        
        transformations['linear'] = {
            'a': float(a),
            'b': float(b),
            'error': float(error),
            'formula': f"y = {a:.4f}x + {b:.4f}"
        }
    except:
        pass
    
    # Polynomial transformation
    try:
        best_degree = 1
        best_error = float('inf')
        best_coeffs = None
        
        for degree in range(1, min(5, min_len - 1)):
            coeffs = np.polyfit(source_seq, target_seq, degree)
            transformed = np.polyval(coeffs, source_seq)
            error = np.mean(np.abs(transformed - target_seq) / (np.abs(target_seq) + 1e-10))
            
            if error < best_error:
                best_error = error
                best_degree = degree
                best_coeffs = coeffs
        
        if best_coeffs is not None:
            formula = "y = "
            for i, coeff in enumerate(best_coeffs):
                power = best_degree - i
                if power > 0:
                    formula += f"{coeff:.4f}x^{power} + "
                else:
                    formula += f"{coeff:.4f}"
            
            transformations['polynomial'] = {
                'degree': best_degree,
                'coefficients': [float(c) for c in best_coeffs],
                'error': float(best_error),
                'formula': formula
            }
    except:
        pass
    
    # Exponential transformation: a * e^(bx)
    try:
        if np.all(target_seq > 0):
            log_y = np.log(target_seq)
            A = np.vstack([source_seq, np.ones(min_len)]).T
            b, log_a = np.linalg.lstsq(A, log_y, rcond=None)[0]
            a = np.exp(log_a)
            
            transformed = a * np.exp(b * source_seq)
            error = np.mean(np.abs(transformed - target_seq) / (np.abs(target_seq) + 1e-10))
            
            transformations['exponential'] = {
                'a': float(a),
                'b': float(b),
                'error': float(error),
                'formula': f"y = {a:.4f} * e^({b:.4f}x)"
            }
    except:
        pass
    
    # Digital Root-based transformation
    try:
        # Get digital roots
        source_dr = np.array([digital_root(int(n)) for n in source_seq])
        target_dr = np.array([digital_root(int(n)) for n in target_seq])
        
        # Check for pattern relationships in digital roots
        dr_matches = np.sum(source_dr == target_dr)
        dr_match_ratio = dr_matches / min_len
        
        dr_complement = np.sum((source_dr + target_dr) % 9 == 0)
        dr_complement_ratio = dr_complement / min_len
        
        dr_sum = np.sum(((source_dr + target_dr) % 9 == 3) | 
                        ((source_dr + target_dr) % 9 == 6) | 
                        ((source_dr + target_dr) % 9 == 9))
        dr_sum_tesla_ratio = dr_sum / min_len
        
        best_dr_pattern = max(
            ('identity', dr_match_ratio),
            ('complement', dr_complement_ratio),
            ('tesla_sum', dr_sum_tesla_ratio),
            key=lambda x: x[1]
        )
        
        if best_dr_pattern[1] > 0.5:
            if best_dr_pattern[0] == 'identity':
                formula = "DR(y) = DR(x)"
            elif best_dr_pattern[0] == 'complement':
                formula = "DR(y) = 9 - DR(x)"
            else:  # tesla_sum
                formula = "DR(x) + DR(y) is a Tesla node (3, 6, or 9)"
            
            transformations['digital_root'] = {
                'pattern': best_dr_pattern[0],
                'match_ratio': float(best_dr_pattern[1]),
                'formula': formula
            }
    except:
        pass
    
    # Select best transformation
    if transformations:
        # Prioritize in order: digital_root (if match_ratio > 0.8), linear (if error < 0.1), 
        # polynomial, exponential
        if 'digital_root' in transformations and transformations['digital_root']['match_ratio'] > 0.8:
            best = 'digital_root'
        elif 'linear' in transformations and transformations['linear']['error'] < 0.1:
            best = 'linear'
        elif 'polynomial' in transformations:
            if 'linear' in transformations:
                if transformations['polynomial']['error'] < transformations['linear']['error']:
                    best = 'polynomial'
                else:
                    best = 'linear'
            else:
                best = 'polynomial'
        elif 'exponential' in transformations:
            best = 'exponential'
        elif 'linear' in transformations:
            best = 'linear'
        else:
            best = list(transformations.keys())[0]
        
        transformations['best'] = best
    
    return transformations


def detect_harmonic_patterns(sequence):
    """
    Detect harmonic and resonant patterns in a sequence.
    
    Args:
        sequence: Numerical sequence to analyze
        
    Returns:
        dict: Detected harmonic patterns
    """
    sequence = np.array(sequence)
    
    results = {}
    
    # Check for too short sequence
    if len(sequence) < 5:
        results['insufficient_data'] = True
        return results
    
    # Frequency analysis (FFT)
    try:
        fft = np.fft.fft(sequence)
        freqs = np.fft.fftfreq(len(sequence))
        
        # Get dominant frequencies
        magnitude = np.abs(fft)
        threshold = np.max(magnitude) * 0.2  # 20% of max magnitude
        dominant_idx = np.where(magnitude > threshold)[0]
        
        if len(dominant_idx) > 0:
            dominant_freqs = freqs[dominant_idx]
            dominant_mags = magnitude[dominant_idx]
            
            results['dominant_frequencies'] = [{
                'frequency': float(freq),
                'magnitude': float(mag)
            } for freq, mag in zip(dominant_freqs, dominant_mags)]
            
            # Check for harmonic relationships (integer ratios)
            sorted_freqs = sorted([(i, abs(freq)) for i, freq in enumerate(dominant_freqs) if freq != 0], 
                                key=lambda x: x[1])
            
            if len(sorted_freqs) >= 2:
                base_freq = sorted_freqs[0][1]
                harmonics = []
                
                for i, freq in sorted_freqs[1:]:
                    ratio = freq / base_freq
                    ratio_error = min(abs(ratio - round(ratio)), abs(ratio - round(ratio * 2) / 2))
                    
                    if ratio_error < 0.1:
                        # This is close to an integer ratio
                        closest_ratio = round(ratio * 2) / 2 if abs(ratio - round(ratio * 2) / 2) < abs(ratio - round(ratio)) else round(ratio)
                        harmonics.append({
                            'frequency': float(freq),
                            'magnitude': float(dominant_mags[i]),
                            'ratio_to_base': float(closest_ratio)
                        })
                
                if harmonics:
                    results['harmonic_relationships'] = harmonics
    except:
        pass
    
    # Check for standing wave patterns
    try:
        # Standing waves produce patterns where values repeat with sign changes
        half_len = len(sequence) // 2
        forward = sequence[:half_len]
        backward = sequence[half_len:2*half_len][::-1]
        
        if len(forward) == len(backward):
            # Check for symmetric pattern (x[i] = x[n-i])
            symmetric_match = np.mean(np.isclose(forward, backward, rtol=1e-5, atol=1e-8))
            
            # Check for antisymmetric pattern (x[i] = -x[n-i])
            antisymmetric_match = np.mean(np.isclose(forward, -backward, rtol=1e-5, atol=1e-8))
            
            if symmetric_match > 0.7:
                results['standing_wave'] = {
                    'type': 'symmetric',
                    'confidence': float(symmetric_match)
                }
            elif antisymmetric_match > 0.7:
                results['standing_wave'] = {
                    'type': 'antisymmetric',
                    'confidence': float(antisymmetric_match)
                }
    except:
        pass
    
    # Check for Tesla node resonance
    try:
        # Get digital roots
        dr_sequence = np.array([digital_root(int(n)) for n in sequence])
        
        # Count Tesla nodes
        tesla_nodes = np.sum(np.isin(dr_sequence, [3, 6, 9]))
        tesla_ratio = tesla_nodes / len(sequence)
        
        # Tesla nodes are significant if they make up more than 33% of the sequence
        if tesla_ratio > 0.33:
            # Find positioning pattern of Tesla nodes
            tesla_positions = np.where(np.isin(dr_sequence, [3, 6, 9]))[0]
            
            # Check for regular spacing
            if len(tesla_positions) >= 2:
                spacings = np.diff(tesla_positions)
                
                # Check if spacings are consistent or form a pattern
                if np.all(spacings == spacings[0]):
                    # Regular spacing
                    results['tesla_resonance'] = {
                        'type': 'regular',
                        'spacing': int(spacings[0]),
                        'tesla_ratio': float(tesla_ratio)
                    }
                else:
                    # Check for Fibonacci pattern in spacings
                    fib_pattern = True
                    for i in range(2, len(spacings)):
                        if abs(spacings[i] - (spacings[i-1] + spacings[i-2])) > 1:
                            fib_pattern = False
                            break
                    
                    if fib_pattern:
                        results['tesla_resonance'] = {
                            'type': 'fibonacci',
                            'tesla_ratio': float(tesla_ratio)
                        }
                    else:
                        # General pattern
                        results['tesla_resonance'] = {
                            'type': 'irregular',
                            'tesla_ratio': float(tesla_ratio)
                        }
    except:
        pass
    
    return results