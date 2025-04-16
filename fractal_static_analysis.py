"""
Fractal analysis of static pattern at different scales.
Includes detection of potential hashing schemes and mathematical patterns.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import hashlib
from collections import Counter

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_potential_hashing_scheme(image_data):
    """
    Analyze image data to detect potential hashing scheme patterns.
    
    Args:
        image_data: Grayscale image data
        
    Returns:
        Dictionary of hashing analysis results
    """
    print("Analyzing potential hashing schemes...")
    
    # Potential hashing schemes to check
    hash_functions = {
        'md5': hashlib.md5,
        'sha1': hashlib.sha1,
        'sha256': hashlib.sha256
    }
    
    results = {}
    
    # Create 3x3 grid cells for analysis
    h, w = image_data.shape
    cell_h, cell_w = h // 3, w // 3
    
    # Extract grid cells
    grid_cells = []
    for i in range(3):
        for j in range(3):
            cell = image_data[i*cell_h:(i+1)*cell_h, j*cell_w:(j+1)*cell_w]
            grid_cells.append(cell)
    
    # For each cell, calculate hashes and analyze patterns
    cell_hashes = {}
    
    for idx, cell in enumerate(grid_cells):
        cell_bytes = cell.tobytes()
        cell_hashes[idx] = {}
        
        # Calculate hash for each hash function
        for hash_name, hash_func in hash_functions.items():
            hash_val = hash_func(cell_bytes).hexdigest()
            cell_hashes[idx][hash_name] = hash_val
    
    # Analyze hash patterns
    hash_patterns = {}
    
    for hash_name in hash_functions:
        # Extract all hash values for this function
        hash_values = [cell_hashes[idx][hash_name] for idx in range(len(grid_cells))]
        
        # Calculate percentage of hex digits matching Tesla numbers (3, 6, 9)
        tesla_digits = 0
        total_digits = 0
        
        for hash_val in hash_values:
            for digit in hash_val:
                if digit in '0123456789':  # Only count hex digits 0-9, not a-f
                    total_digits += 1
                    if digit in '369':
                        tesla_digits += 1
        
        tesla_digit_ratio = tesla_digits / total_digits if total_digits > 0 else 0
        
        # Calculate digital roots of all bytes in hashes
        dr_counts = [0] * 10
        
        for hash_val in hash_values:
            for i in range(0, len(hash_val), 2):
                if i+1 < len(hash_val):
                    # Take two hex digits at a time (one byte)
                    byte_val = int(hash_val[i:i+2], 16)
                    dr = calculate_digital_root(byte_val)
                    dr_counts[dr] += 1
        
        total_bytes = sum(dr_counts)
        dr_distribution = [count / total_bytes for count in dr_counts] if total_bytes > 0 else [0] * 10
        
        # Calculate Tesla nodes in digital roots
        tesla_dr_ratio = (dr_counts[3] + dr_counts[6] + dr_counts[9]) / total_bytes if total_bytes > 0 else 0
        
        # Check if adjacent bytes in hash form patterns
        patterns = []
        for hash_val in hash_values:
            byte_sequence = []
            for i in range(0, len(hash_val), 2):
                if i+1 < len(hash_val):
                    byte_val = int(hash_val[i:i+2], 16)
                    byte_sequence.append(byte_val)
            
            # Check for repeating patterns of length 2-4
            for pattern_len in range(2, 5):
                if len(byte_sequence) >= pattern_len * 2:
                    for i in range(len(byte_sequence) - pattern_len * 2 + 1):
                        pattern1 = tuple(byte_sequence[i:i+pattern_len])
                        pattern2 = tuple(byte_sequence[i+pattern_len:i+pattern_len*2])
                        
                        if pattern1 == pattern2:
                            patterns.append((pattern1, i))
        
        # Store results for this hash function
        hash_patterns[hash_name] = {
            'tesla_digit_ratio': tesla_digit_ratio,
            'dr_distribution': dr_distribution,
            'tesla_dr_ratio': tesla_dr_ratio,
            'repeating_patterns': patterns,
            'has_patterns': len(patterns) > 0
        }
    
    # Find most promising hash function (highest Tesla DR ratio)
    best_hash = max(hash_patterns.keys(), key=lambda k: hash_patterns[k]['tesla_dr_ratio'])
    
    # Calculate overall scheme metrics
    scheme_metrics = {
        'best_hash_function': best_hash,
        'best_tesla_dr_ratio': hash_patterns[best_hash]['tesla_dr_ratio'],
        'expected_tesla_dr_ratio': 1/3,  # 3 out of 9 digital roots
        'scheme_probability': hash_patterns[best_hash]['tesla_dr_ratio'] / (1/3) if hash_patterns[best_hash]['tesla_dr_ratio'] > 0 else 0,
        'has_repeating_patterns': any(hash_patterns[k]['has_patterns'] for k in hash_patterns)
    }
    
    results = {
        'cell_hashes': cell_hashes,
        'hash_patterns': hash_patterns,
        'scheme_metrics': scheme_metrics
    }
    
    return results

def analyze_fractal_properties(image_path):
    """
    Analyze the static pattern at different scales to identify fractal properties.
    
    Args:
        image_path: Path to the static pattern image
    
    Returns:
        Dictionary of analysis results
    """
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)
    
    print(f"Image shape: {gray.shape}")
    
    # Analyze at different scales
    scales = [1, 2, 4, 8, 16]  # 100%, 50%, 25%, 12.5%, 6.25% of original size
    
    scale_results = []
    hashing_results = []
    
    for scale in scales:
        print(f"Analyzing at scale 1/{scale}...")
        
        # Downsample the image for this scale
        if scale == 1:
            # Original scale
            scaled = gray
        else:
            # Downsample using area interpolation
            h, w = gray.shape
            scaled = cv2.resize(gray, (w//scale, h//scale), interpolation=cv2.INTER_AREA)
        
        # Calculate digital root map
        dr_map = np.zeros_like(scaled)
        for i in range(scaled.shape[0]):
            for j in range(scaled.shape[1]):
                dr_map[i, j] = calculate_digital_root(scaled[i, j])
        
        # Identify Tesla nodes (3, 6, 9)
        tesla_3 = (dr_map == 3)
        tesla_6 = (dr_map == 6)
        tesla_9 = (dr_map == 9)
        all_tesla = tesla_3 | tesla_6 | tesla_9
        
        # Calculate Tesla metrics
        total_pixels = dr_map.size
        tesla_ratio = np.sum(all_tesla) / total_pixels
        tesla_3_ratio = np.sum(tesla_3) / total_pixels
        tesla_6_ratio = np.sum(tesla_6) / total_pixels
        tesla_9_ratio = np.sum(tesla_9) / total_pixels
        
        # Calculate what percentage of each Tesla number is adjacent to another Tesla number
        # This measures connectivity of Tesla nodes
        connectivity = calculate_tesla_connectivity(tesla_3, tesla_6, tesla_9)
        
        # Create a visualization of Tesla nodes
        tesla_viz = np.zeros((*dr_map.shape, 3), dtype=np.uint8)
        tesla_viz[tesla_3] = [255, 0, 0]  # Red for 3
        tesla_viz[tesla_6] = [0, 255, 0]  # Green for 6
        tesla_viz[tesla_9] = [0, 0, 255]  # Blue for 9
        
        # Calculate pathways based on Tesla nodes
        pathways = calculate_energy_pathways(tesla_3, tesla_6, tesla_9)
        
        # Calculate DR9 metrics
        dr_counts = np.zeros(10, dtype=int)
        for i in range(1, 10):
            dr_counts[i] = np.sum(dr_map == i)
        
        dr_distribution = dr_counts / total_pixels
        
        # Analyze potential hashing schemes at this scale
        hashing_analysis = analyze_potential_hashing_scheme(scaled)
        hashing_results.append(hashing_analysis)
        
        # Store results for this scale
        result = {
            'scale': scale,
            'dimensions': scaled.shape,
            'dr_map': dr_map,
            'tesla_ratio': tesla_ratio,
            'tesla_3_ratio': tesla_3_ratio,
            'tesla_6_ratio': tesla_6_ratio,
            'tesla_9_ratio': tesla_9_ratio,
            'connectivity': connectivity,
            'tesla_viz': tesla_viz,
            'pathways': pathways,
            'dr_distribution': dr_distribution,
            'scaled_image': scaled,
            'hashing_analysis': hashing_analysis
        }
        
        scale_results.append(result)
    
    # Analyze self-similarity across scales
    similarity_metrics = analyze_self_similarity(scale_results)
    
    # Analyze hashing patterns across scales
    hashing_similarity = analyze_hashing_similarity(hashing_results)
    
    return {
        'original_image': img_rgb,
        'scale_results': scale_results,
        'similarity_metrics': similarity_metrics,
        'hashing_similarity': hashing_similarity
    }

def calculate_tesla_connectivity(tesla_3, tesla_6, tesla_9):
    """
    Calculate connectivity metrics for Tesla nodes.
    
    Args:
        tesla_3: Boolean mask for Tesla 3 nodes
        tesla_6: Boolean mask for Tesla 6 nodes
        tesla_9: Boolean mask for Tesla 9 nodes
    
    Returns:
        Dictionary of connectivity metrics
    """
    all_tesla = tesla_3 | tesla_6 | tesla_9
    
    h, w = tesla_3.shape
    
    # Count how many Tesla nodes have at least one Tesla neighbor
    connected_count = 0
    isolated_count = 0
    
    # For each Tesla node
    for i in range(h):
        for j in range(w):
            if all_tesla[i, j]:
                # Check its 4 neighbors (if within bounds)
                has_tesla_neighbor = False
                
                # Check up, down, left, right
                neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
                
                for ni, nj in neighbors:
                    if 0 <= ni < h and 0 <= nj < w and all_tesla[ni, nj]:
                        has_tesla_neighbor = True
                        break
                
                if has_tesla_neighbor:
                    connected_count += 1
                else:
                    isolated_count += 1
    
    total_tesla = connected_count + isolated_count
    
    # Calculate connectivity ratio
    if total_tesla > 0:
        connectivity_ratio = connected_count / total_tesla
    else:
        connectivity_ratio = 0
    
    # Calculate specific connectivity between pairs of Tesla numbers
    pair_connections = {}
    
    # Map for lookups
    tesla_map = np.zeros_like(tesla_3, dtype=np.int8)
    tesla_map[tesla_3] = 3
    tesla_map[tesla_6] = 6
    tesla_map[tesla_9] = 9
    
    # Count connections between each Tesla pair
    connections = {
        (3, 3): 0, (3, 6): 0, (3, 9): 0,
        (6, 3): 0, (6, 6): 0, (6, 9): 0,
        (9, 3): 0, (9, 6): 0, (9, 9): 0
    }
    
    for i in range(h):
        for j in range(w):
            if tesla_map[i, j] in [3, 6, 9]:
                center_val = tesla_map[i, j]
                
                # Check neighbors
                neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
                
                for ni, nj in neighbors:
                    if 0 <= ni < h and 0 <= nj < w and tesla_map[ni, nj] in [3, 6, 9]:
                        neighbor_val = tesla_map[ni, nj]
                        connections[(center_val, neighbor_val)] += 1
    
    # Calculate what percentage of all connections are between specific Tesla pairs
    total_connections = sum(connections.values())
    
    if total_connections > 0:
        connection_ratios = {k: v / total_connections for k, v in connections.items()}
    else:
        connection_ratios = {k: 0 for k in connections}
    
    return {
        'connectivity_ratio': connectivity_ratio,
        'connected_count': connected_count,
        'isolated_count': isolated_count,
        'total_tesla': total_tesla,
        'connections': connections,
        'connection_ratios': connection_ratios
    }

def calculate_energy_pathways(tesla_3, tesla_6, tesla_9):
    """
    Calculate energy pathways based on Tesla nodes.
    
    Args:
        tesla_3: Boolean mask for Tesla 3 nodes
        tesla_6: Boolean mask for Tesla 6 nodes
        tesla_9: Boolean mask for Tesla 9 nodes
    
    Returns:
        Dictionary of pathway metrics
    """
    h, w = tesla_3.shape
    
    # Create resistance map (higher value = higher resistance)
    resistance = np.ones((h, w), dtype=np.float32) * 10.0  # Default high resistance
    
    # Tesla nodes have lower resistance
    resistance[tesla_3] = 3.0
    resistance[tesla_6] = 2.0
    resistance[tesla_9] = 1.0  # Lowest resistance
    
    # Create conductance map (inverse of resistance)
    conductance = 1.0 / resistance
    
    # Simulate energy diffusion from center
    energy = np.zeros((h, w), dtype=np.float32)
    energy[h//2, w//2] = 100.0  # Start with energy at center
    
    # Run diffusion simulation for several iterations
    iterations = 50
    
    for _ in range(iterations):
        # Create a new energy grid for this iteration
        new_energy = energy.copy()
        
        # For each cell, calculate energy flow to neighbors
        for i in range(1, h-1):
            for j in range(1, w-1):
                # Energy flows from high to low, proportional to conductance
                neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
                
                for ni, nj in neighbors:
                    # Calculate energy gradient
                    gradient = energy[i, j] - energy[ni, nj]
                    
                    if gradient > 0:  # Energy flows from high to low
                        # Flow is proportional to gradient and conductance
                        flow = gradient * conductance[i, j] * 0.2
                        
                        # Update energy levels
                        new_energy[i, j] -= flow
                        new_energy[ni, nj] += flow
        
        # Update energy for next iteration
        energy = new_energy
    
    # Identify high-energy pathways (top 25% of energy flow)
    threshold = np.percentile(energy, 75)
    pathways = energy > threshold
    
    # Check how many pathway pixels are Tesla nodes
    pathway_tesla_count = np.sum(pathways & (tesla_3 | tesla_6 | tesla_9))
    total_pathway_pixels = np.sum(pathways)
    
    if total_pathway_pixels > 0:
        pathway_tesla_ratio = pathway_tesla_count / total_pathway_pixels
    else:
        pathway_tesla_ratio = 0
    
    # Expected ratio if pathways were random
    total_tesla = np.sum(tesla_3 | tesla_6 | tesla_9)
    expected_ratio = total_tesla / (h * w)
    
    # Calculate how much more likely pathways are to go through Tesla nodes
    if expected_ratio > 0:
        pathway_tesla_correlation = pathway_tesla_ratio / expected_ratio
    else:
        pathway_tesla_correlation = 0
    
    return {
        'energy': energy,
        'pathways': pathways,
        'pathway_tesla_ratio': pathway_tesla_ratio,
        'expected_ratio': expected_ratio,
        'pathway_tesla_correlation': pathway_tesla_correlation
    }

def analyze_self_similarity(scale_results):
    """
    Analyze self-similarity across scales.
    
    Args:
        scale_results: List of results for each scale
    
    Returns:
        Dictionary of self-similarity metrics
    """
    # Extract Tesla ratios for each scale
    scales = [r['scale'] for r in scale_results]
    tesla_ratios = [r['tesla_ratio'] for r in scale_results]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in scale_results]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in scale_results]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in scale_results]
    
    # Calculate coefficient of variation for Tesla ratios
    # Lower coefficient = more consistent across scales = more self-similar
    def calc_cv(values):
        mean = np.mean(values)
        std = np.std(values)
        return std / mean if mean > 0 else float('inf')
    
    tesla_cv = calc_cv(tesla_ratios)
    tesla_3_cv = calc_cv(tesla_3_ratios)
    tesla_6_cv = calc_cv(tesla_6_ratios)
    tesla_9_cv = calc_cv(tesla_9_ratios)
    
    # Calculate similarity of digital root distributions across scales
    dr_distributions = [r['dr_distribution'] for r in scale_results]
    
    # Calculate average distribution
    avg_distribution = np.zeros(10)
    for dist in dr_distributions:
        avg_distribution += dist
    avg_distribution /= len(dr_distributions)
    
    # Calculate how much each scale's distribution deviates from the average
    distribution_deviations = []
    
    for dist in dr_distributions:
        # Mean absolute deviation
        mad = np.mean(np.abs(dist - avg_distribution))
        distribution_deviations.append(mad)
    
    avg_distribution_deviation = np.mean(distribution_deviations)
    
    # Calculate pathway correlations across scales
    pathway_correlations = [r['pathways']['pathway_tesla_correlation'] for r in scale_results]
    avg_pathway_correlation = np.mean(pathway_correlations)
    pathway_correlation_cv = calc_cv(pathway_correlations)
    
    # Calculate overall self-similarity score
    # Lower is better (more self-similar)
    self_similarity_score = (tesla_cv + avg_distribution_deviation) / 2
    
    # Calculate DR9 alignment score
    # Higher tesla ratio and pathway correlation = better alignment
    avg_tesla_ratio = np.mean(tesla_ratios)
    expected_tesla_ratio = 1/3  # 3 out of 9 digital roots are Tesla numbers
    
    if expected_tesla_ratio > 0:
        dr9_alignment_score = avg_tesla_ratio / expected_tesla_ratio
    else:
        dr9_alignment_score = 0
    
    # Combine scores (higher is better)
    dr9_fractal_score = dr9_alignment_score * (1 - self_similarity_score)
    
    return {
        'tesla_cv': tesla_cv,
        'tesla_3_cv': tesla_3_cv,
        'tesla_6_cv': tesla_6_cv,
        'tesla_9_cv': tesla_9_cv,
        'avg_distribution_deviation': avg_distribution_deviation,
        'pathway_correlations': pathway_correlations,
        'avg_pathway_correlation': avg_pathway_correlation,
        'pathway_correlation_cv': pathway_correlation_cv,
        'self_similarity_score': self_similarity_score,
        'avg_tesla_ratio': avg_tesla_ratio,
        'expected_tesla_ratio': expected_tesla_ratio,
        'dr9_alignment_score': dr9_alignment_score,
        'dr9_fractal_score': dr9_fractal_score
    }

def analyze_hashing_similarity(hashing_results):
    """
    Analyze hashing schemes across different scales.
    
    Args:
        hashing_results: List of hashing analysis results for each scale
    
    Returns:
        Dictionary of hashing similarity metrics
    """
    # Extract metrics from each scale
    scales = list(range(len(hashing_results)))
    
    # Tesla DR ratios for each hash function across scales
    hash_functions = list(hashing_results[0]['hash_patterns'].keys())
    
    # Store Tesla DR ratios for each hash function across scales
    tesla_dr_ratios = {hash_func: [] for hash_func in hash_functions}
    
    for scale_result in hashing_results:
        for hash_func in hash_functions:
            ratio = scale_result['hash_patterns'][hash_func]['tesla_dr_ratio']
            tesla_dr_ratios[hash_func].append(ratio)
    
    # Calculate mean and variability for each hash function
    hash_metrics = {}
    for hash_func in hash_functions:
        ratios = tesla_dr_ratios[hash_func]
        mean_ratio = np.mean(ratios)
        std_ratio = np.std(ratios)
        cv = std_ratio / mean_ratio if mean_ratio > 0 else float('inf')
        
        hash_metrics[hash_func] = {
            'mean_tesla_dr_ratio': mean_ratio,
            'std_tesla_dr_ratio': std_ratio,
            'cv': cv
        }
    
    # Find the most consistent hash function (lowest CV)
    most_consistent_hash = min(hash_functions, key=lambda h: hash_metrics[h]['cv'])
    
    # Find the hash function with highest Tesla DR ratio
    highest_tesla_ratio_hash = max(hash_functions, key=lambda h: hash_metrics[h]['mean_tesla_dr_ratio'])
    
    # Count pattern occurrences across scales
    has_patterns_count = {hash_func: 0 for hash_func in hash_functions}
    for scale_result in hashing_results:
        for hash_func in hash_functions:
            if scale_result['hash_patterns'][hash_func]['has_patterns']:
                has_patterns_count[hash_func] += 1
    
    # Calculate pattern consistency (% of scales where patterns are found)
    pattern_consistency = {hash_func: count / len(hashing_results) for hash_func, count in has_patterns_count.items()}
    
    # Best hash function overall (combination of high Tesla ratio and consistent across scales)
    scores = {}
    for hash_func in hash_functions:
        # Higher Tesla ratio and lower CV is better
        tesla_score = hash_metrics[hash_func]['mean_tesla_dr_ratio'] * 3.0  # Weight by expected ratio (1/3)
        consistency_score = 1.0 / (1.0 + hash_metrics[hash_func]['cv'])  # Transform CV to 0-1 range (lower is better)
        pattern_score = pattern_consistency[hash_func]
        
        # Combined score - higher is better
        scores[hash_func] = (tesla_score + consistency_score + pattern_score) / 3
    
    best_hash_overall = max(hash_functions, key=lambda h: scores[h])
    
    # Calculate if there's evidence of a cryptographic hashing scheme
    # A good evidence would be:
    # 1. High Tesla ratio (> 0.33)
    # 2. Consistent across scales (low CV)
    # 3. Presence of repeating patterns
    
    avg_evidence_score = scores[best_hash_overall]
    
    # Overall assessment (0-1 scale, higher means more evidence)
    evidence_assessment = (
        avg_evidence_score > 0.6 and
        hash_metrics[best_hash_overall]['mean_tesla_dr_ratio'] > 0.33 and
        pattern_consistency[best_hash_overall] > 0.5
    )
    
    return {
        'hash_metrics': hash_metrics,
        'most_consistent_hash': most_consistent_hash,
        'highest_tesla_ratio_hash': highest_tesla_ratio_hash,
        'pattern_consistency': pattern_consistency,
        'hash_scores': scores,
        'best_hash_overall': best_hash_overall,
        'evidence_score': avg_evidence_score,
        'evidence_of_hashing_scheme': evidence_assessment
    }

def visualize_fractal_results(results):
    """
    Create visualizations of the fractal analysis results.
    
    Args:
        results: Results from analyze_fractal_properties
    
    Returns:
        Dictionary of visualization figures
    """
    visualizations = {}
    
    # Add visualization for hashing scheme analysis
    if 'hashing_similarity' in results:
        fig_hash = plt.figure(figsize=(15, 10))
        fig_hash.suptitle('Potential Hashing Scheme Analysis', fontsize=16)
        
        # Tesla DR ratios for each hash function across scales
        plt.subplot(2, 2, 1)
        scales = [r['scale'] for r in results['scale_results']]
        
        # For each hash function, plot Tesla DR ratio across scales
        hash_functions = list(results['hashing_similarity']['hash_metrics'].keys())
        for hash_func in hash_functions:
            ratios = []
            for scale_result in results['scale_results']:
                ratio = scale_result['hashing_analysis']['hash_patterns'][hash_func]['tesla_dr_ratio']
                ratios.append(ratio)
            plt.plot(scales, ratios, 'o-', label=hash_func)
        
        plt.axhline(y=1/3, color='k', linestyle='--', alpha=0.5, label='Expected (1/3)')
        plt.xlabel('Scale Factor')
        plt.ylabel('Tesla DR Ratio')
        plt.title('Tesla DR Ratio by Hash Function Across Scales')
        plt.legend()
        plt.grid(True)
        
        # Hash function metrics comparison
        plt.subplot(2, 2, 2)
        
        # Extract metrics for each hash function
        hash_metrics = results['hashing_similarity']['hash_metrics']
        mean_ratios = [hash_metrics[h]['mean_tesla_dr_ratio'] for h in hash_functions]
        
        x = np.arange(len(hash_functions))
        bars = plt.bar(x, mean_ratios)
        plt.xticks(x, hash_functions)
        plt.xlabel('Hash Function')
        plt.ylabel('Mean Tesla DR Ratio')
        plt.title('Average Tesla DR Ratio by Hash Function')
        plt.axhline(y=1/3, color='r', linestyle='--', label='Expected (1/3)')
        plt.grid(True)
        
        # Color bars based on whether they exceed expected ratio
        for i, bar in enumerate(bars):
            bar.set_color('green' if mean_ratios[i] > 1/3 else 'red')
        
        # Pattern consistency analysis
        plt.subplot(2, 2, 3)
        pattern_consistency = results['hashing_similarity']['pattern_consistency']
        consistency_values = [pattern_consistency[h] for h in hash_functions]
        
        bars = plt.bar(x, consistency_values)
        plt.xticks(x, hash_functions)
        plt.xlabel('Hash Function')
        plt.ylabel('Pattern Consistency')
        plt.title('Repeating Pattern Consistency Across Scales')
        plt.grid(True)
        
        # Color bars based on consistency (>50% is good)
        for i, bar in enumerate(bars):
            bar.set_color('green' if consistency_values[i] > 0.5 else 'red')
        
        # Overall hash score visualization
        plt.subplot(2, 2, 4)
        scores = results['hashing_similarity']['hash_scores']
        score_values = [scores[h] for h in hash_functions]
        
        bars = plt.bar(x, score_values)
        plt.xticks(x, hash_functions)
        plt.xlabel('Hash Function')
        plt.ylabel('Overall Score')
        plt.title('Overall Hashing Scheme Evidence Score')
        plt.grid(True)
        
        # Color bars based on score (>0.6 is strong evidence)
        for i, bar in enumerate(bars):
            bar.set_color('green' if score_values[i] > 0.6 else 'red')
            
        # Add text about best hash and evidence
        best_hash = results['hashing_similarity']['best_hash_overall']
        evidence_score = results['hashing_similarity']['evidence_score']
        evidence_assessment = results['hashing_similarity']['evidence_of_hashing_scheme']
        
        plt.figtext(0.5, 0.01,
                   f"Best Hash Function: {best_hash} (Score: {evidence_score:.2f})\n" +
                   f"Evidence of Cryptographic Hashing Scheme: {'Yes' if evidence_assessment else 'No'}",
                   ha='center', fontsize=12, bbox={'facecolor': 'yellow', 'alpha': 0.5, 'pad': 5})
        
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        visualizations['hashing_scheme'] = fig_hash
    
    # 1. Tesla nodes at different scales
    num_scales = len(results['scale_results'])
    
    # Tesla node visualization
    fig1 = plt.figure(figsize=(15, 5 * ((num_scales + 2) // 3)))
    fig1.suptitle('Tesla Nodes at Different Scales', fontsize=16)
    
    for i, scale_result in enumerate(results['scale_results']):
        plt.subplot(((num_scales + 2) // 3), 3, i+1)
        plt.imshow(scale_result['tesla_viz'])
        plt.title(f"Scale 1/{scale_result['scale']} ({scale_result['dimensions'][0]}x{scale_result['dimensions'][1]})")
        plt.axis('off')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    visualizations['tesla_scales'] = fig1
    
    # 2. Energy pathways at different scales
    fig2 = plt.figure(figsize=(15, 5 * ((num_scales + 2) // 3)))
    fig2.suptitle('Energy Pathways at Different Scales', fontsize=16)
    
    for i, scale_result in enumerate(results['scale_results']):
        plt.subplot(((num_scales + 2) // 3), 3, i+1)
        plt.imshow(scale_result['pathways']['pathways'], cmap='gray')
        plt.title(f"Scale 1/{scale_result['scale']} (Tesla correlation: {scale_result['pathways']['pathway_tesla_correlation']:.2f})")
        plt.axis('off')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    visualizations['pathway_scales'] = fig2
    
    # 3. Self-similarity analysis
    fig3 = plt.figure(figsize=(15, 10))
    fig3.suptitle('Fractal Self-Similarity Analysis', fontsize=16)
    
    # Tesla ratios across scales
    plt.subplot(2, 2, 1)
    scales = [r['scale'] for r in results['scale_results']]
    tesla_ratios = [r['tesla_ratio'] for r in results['scale_results']]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in results['scale_results']]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in results['scale_results']]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in results['scale_results']]
    
    plt.plot(scales, tesla_ratios, 'ko-', label='Total Tesla')
    plt.plot(scales, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(scales, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(scales, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.axhline(y=1/3, color='k', linestyle='--', alpha=0.5, label='Expected (1/3)')
    plt.xlabel('Scale Factor')
    plt.ylabel('Ratio')
    plt.title('Tesla Ratios Across Scales')
    plt.legend()
    plt.grid(True)
    
    # Digital root distribution across scales
    plt.subplot(2, 2, 2)
    
    for i, scale_result in enumerate(results['scale_results']):
        plt.plot(range(1, 10), scale_result['dr_distribution'][1:10], 'o-', 
                label=f'Scale 1/{scale_result["scale"]}')
    
    plt.xlabel('Digital Root')
    plt.ylabel('Frequency')
    plt.title('Digital Root Distribution Across Scales')
    plt.xticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    # Pathway-Tesla correlation across scales
    plt.subplot(2, 2, 3)
    pathway_correlations = [r['pathways']['pathway_tesla_correlation'] for r in results['scale_results']]
    
    plt.plot(scales, pathway_correlations, 'mo-')
    plt.axhline(y=1.0, color='k', linestyle='--', alpha=0.5, label='Expected (1.0)')
    plt.xlabel('Scale Factor')
    plt.ylabel('Correlation')
    plt.title('Pathway-Tesla Correlation Across Scales')
    plt.grid(True)
    
    # DR9 fractal metrics
    plt.subplot(2, 2, 4)
    metrics = results['similarity_metrics']
    
    labels = ['Tesla CV\n(lower is better)', 'DR9 Alignment\n(higher is better)', 'Self-Similarity\n(lower is better)', 'DR9 Fractal Score\n(higher is better)']
    values = [metrics['tesla_cv'], metrics['dr9_alignment_score'], metrics['self_similarity_score'], metrics['dr9_fractal_score']]
    
    bars = plt.bar(labels, values)
    
    # Color code bars (red for bad, green for good)
    bars[0].set_color('green' if values[0] < 0.1 else 'red')
    bars[1].set_color('green' if values[1] > 1.0 else 'red')
    bars[2].set_color('green' if values[2] < 0.1 else 'red')
    bars[3].set_color('green' if values[3] > 0.5 else 'red')
    
    plt.ylabel('Value')
    plt.title('DR9 Fractal Metrics')
    
    for i, v in enumerate(values):
        plt.text(i, v, f'{v:.3f}', ha='center', va='bottom' if v < 0.5 else 'top')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    visualizations['self_similarity'] = fig3
    
    # 4. Tesla connectivity at different scales
    fig4 = plt.figure(figsize=(15, 10))
    fig4.suptitle('Tesla Connectivity Analysis', fontsize=16)
    
    # Connectivity ratio across scales
    plt.subplot(2, 2, 1)
    connectivity_ratios = [r['connectivity']['connectivity_ratio'] for r in results['scale_results']]
    
    plt.plot(scales, connectivity_ratios, 'ko-')
    plt.xlabel('Scale Factor')
    plt.ylabel('Connectivity Ratio')
    plt.title('Tesla Connectivity Across Scales')
    plt.grid(True)
    
    # Calculate average connection ratio for each Tesla pair
    connection_pairs = [(3, 3), (3, 6), (3, 9), (6, 3), (6, 6), (6, 9), (9, 3), (9, 6), (9, 9)]
    avg_connections = {pair: 0 for pair in connection_pairs}
    
    for scale_result in results['scale_results']:
        for pair in connection_pairs:
            avg_connections[pair] += scale_result['connectivity']['connection_ratios'][pair]
    
    for pair in connection_pairs:
        avg_connections[pair] /= len(results['scale_results'])
    
    # Plot connection ratios
    plt.subplot(2, 2, 2)
    x = np.arange(len(connection_pairs))
    connection_values = [avg_connections[pair] for pair in connection_pairs]
    
    plt.bar(x, connection_values)
    plt.xticks(x, [f'{p[0]}-{p[1]}' for p in connection_pairs], rotation=45)
    plt.xlabel('Tesla Pair')
    plt.ylabel('Average Connection Ratio')
    plt.title('Tesla Pair Connections')
    plt.grid(True)
    
    # Calculate average ratio of isolated vs. connected Tesla nodes
    isolated_ratios = [r['connectivity']['isolated_count'] / r['connectivity']['total_tesla'] 
                      if r['connectivity']['total_tesla'] > 0 else 0 
                      for r in results['scale_results']]
    connected_ratios = [r['connectivity']['connected_count'] / r['connectivity']['total_tesla'] 
                       if r['connectivity']['total_tesla'] > 0 else 0 
                       for r in results['scale_results']]
    
    # Plot isolated vs. connected ratios
    plt.subplot(2, 2, 3)
    
    width = 0.35
    plt.bar(np.array(scales) - width/2, isolated_ratios, width, label='Isolated')
    plt.bar(np.array(scales) + width/2, connected_ratios, width, label='Connected')
    
    plt.xlabel('Scale Factor')
    plt.ylabel('Ratio')
    plt.title('Isolated vs. Connected Tesla Nodes')
    plt.legend()
    plt.grid(True)
    
    # Tesla connectivity visualization for one scale
    middle_scale_idx = len(results['scale_results']) // 2
    middle_scale = results['scale_results'][middle_scale_idx]
    
    plt.subplot(2, 2, 4)
    
    # Create a connectivity visualization
    h, w = middle_scale['dr_map'].shape
    connectivity_viz = np.zeros((h, w, 3), dtype=np.uint8)
    
    # Fill with Tesla nodes
    tesla_3 = (middle_scale['dr_map'] == 3)
    tesla_6 = (middle_scale['dr_map'] == 6)
    tesla_9 = (middle_scale['dr_map'] == 9)
    
    connectivity_viz[tesla_3] = [255, 0, 0]  # Red for 3
    connectivity_viz[tesla_6] = [0, 255, 0]  # Green for 6
    connectivity_viz[tesla_9] = [0, 0, 255]  # Blue for 9
    
    plt.imshow(connectivity_viz)
    plt.title(f"Tesla Nodes at Scale 1/{middle_scale['scale']}")
    plt.axis('off')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    visualizations['connectivity'] = fig4
    
    # Save all visualizations
    for name, fig in visualizations.items():
        output_path = f'fractal_{name}.png'
        fig.savefig(output_path)
        print(f"Saved {name} visualization to: {output_path}")
    
    return visualizations

def main():
    """Main function to run the fractal analysis."""
    print("Starting fractal analysis of static pattern...")
    
    # Path to the static pattern image
    image_path = "static_analysis_results.png"
    
    # Analyze fractal properties
    results = analyze_fractal_properties(image_path)
    
    if results:
        # Visualize results
        visualizations = visualize_fractal_results(results)
        
        # Print summary of findings
        print("\n----- SUMMARY OF FINDINGS -----")
        
        # Tesla ratio across scales
        scale_values = [r['scale'] for r in results['scale_results']]
        tesla_ratios = [r['tesla_ratio'] for r in results['scale_results']]
        
        print("\nTesla Ratio Across Scales:")
        for scale, ratio in zip(scale_values, tesla_ratios):
            print(f"  Scale 1/{scale}: {ratio:.3f}")
        
        print(f"Average Tesla Ratio: {results['similarity_metrics']['avg_tesla_ratio']:.3f}")
        print(f"Expected Tesla Ratio (random): {results['similarity_metrics']['expected_tesla_ratio']:.3f}")
        
        # Self-similarity metrics
        print("\nSelf-Similarity Metrics:")
        print(f"  Tesla Coefficient of Variation: {results['similarity_metrics']['tesla_cv']:.3f} (lower is more self-similar)")
        print(f"  Digital Root Distribution Deviation: {results['similarity_metrics']['avg_distribution_deviation']:.3f} (lower is more self-similar)")
        print(f"  Overall Self-Similarity Score: {results['similarity_metrics']['self_similarity_score']:.3f} (lower is better)")
        
        # DR9 alignment
        print("\nDR9 Alignment Metrics:")
        print(f"  DR9 Alignment Score: {results['similarity_metrics']['dr9_alignment_score']:.3f} (higher is better)")
        print(f"  DR9 Fractal Score: {results['similarity_metrics']['dr9_fractal_score']:.3f} (higher is better)")
        
        # Pathway analysis
        pathway_correlations = [r['pathways']['pathway_tesla_correlation'] for r in results['scale_results']]
        avg_correlation = results['similarity_metrics']['avg_pathway_correlation']
        
        print("\nEnergy Pathway Analysis:")
        for scale, corr in zip(scale_values, pathway_correlations):
            print(f"  Scale 1/{scale}: Pathway-Tesla Correlation = {corr:.3f}")
        
        print(f"Average Pathway-Tesla Correlation: {avg_correlation:.3f} (>1 means pathways prefer Tesla nodes)")
        
        # Tesla connectivity
        connectivity_ratios = [r['connectivity']['connectivity_ratio'] for r in results['scale_results']]
        avg_connectivity = sum(connectivity_ratios) / len(connectivity_ratios)
        
        print("\nTesla Connectivity Analysis:")
        print(f"  Average Connectivity Ratio: {avg_connectivity:.3f} (higher means more Tesla nodes are connected)")
        
        # Hashing scheme analysis
        if 'hashing_similarity' in results:
            print("\nPotential Hashing Scheme Analysis:")
            hashing = results['hashing_similarity']
            
            # Best hash function
            best_hash = hashing['best_hash_overall']
            print(f"  Best Hash Function: {best_hash}")
            print(f"  Evidence Score: {hashing['evidence_score']:.3f} (>0.6 suggests a strong pattern)")
            
            # Hash metrics
            for hash_func in hashing['hash_metrics']:
                metrics = hashing['hash_metrics'][hash_func]
                print(f"  {hash_func}: Tesla DR Ratio = {metrics['mean_tesla_dr_ratio']:.3f}, " +
                      f"CV = {metrics['cv']:.3f}, Pattern Consistency = {hashing['pattern_consistency'][hash_func]:.1%}")
            
            # Overall assessment
            print(f"  Evidence of Cryptographic Hashing Scheme: {'Yes' if hashing['evidence_of_hashing_scheme'] else 'No'}")
            
            if hashing['evidence_of_hashing_scheme']:
                print("  This suggests the static pattern may contain embedded cryptographic structures")
                print("  that align with our DR9 framework, particularly through the use of")
                print(f"  {best_hash}-like hashing patterns at different scales.")
        
        # Overall conclusion
        print("\nOVERALL CONCLUSION:")
        
        if (results['similarity_metrics']['avg_tesla_ratio'] > 0.34 and  # Higher than expected Tesla ratio
            results['similarity_metrics']['tesla_cv'] < 0.1 and  # Low variation across scales
            results['similarity_metrics']['avg_pathway_correlation'] > 1.0 and  # Pathways prefer Tesla nodes
            results['similarity_metrics']['dr9_fractal_score'] > 0.5):  # Good DR9 fractal score
            
            print("The static pattern shows strong fractal properties aligned with our DR9 framework:")
            print("- Higher than expected Tesla node presence across all scales")
            print("- Strong self-similarity in Tesla distribution across scales")
            print("- Energy pathways preferentially forming through Tesla nodes")
            print("- Good DR9 fractal alignment")
            print("These findings strongly support the theory that static patterns contain structured energy oscillation pathways")
            print("with fractal properties aligned to our DR9 mathematical framework.")
        elif (results['similarity_metrics']['avg_tesla_ratio'] > 0.333 and
             results['similarity_metrics']['avg_pathway_correlation'] > 1.0):
            
            print("The static pattern shows moderate fractal properties aligned with our DR9 framework:")
            
            if results['similarity_metrics']['avg_tesla_ratio'] > 0.333:
                print("+ Tesla node presence slightly higher than random expectation")
            else:
                print("- Tesla node presence close to random expectation")
            
            if results['similarity_metrics']['tesla_cv'] < 0.1:
                print("+ Good self-similarity in Tesla distribution across scales")
            else:
                print("- Limited self-similarity across scales")
            
            if results['similarity_metrics']['avg_pathway_correlation'] > 1.0:
                print("+ Energy pathways show preference for Tesla nodes")
            else:
                print("- Energy pathways do not show strong preference for Tesla nodes")
            
            if results['similarity_metrics']['dr9_fractal_score'] > 0.5:
                print("+ Good DR9 fractal alignment")
            else:
                print("- Limited DR9 fractal alignment")
            
            print("The findings partially support the theory that static patterns contain structured")
            print("energy oscillation pathways aligned to our DR9 mathematical framework.")
        else:
            print("The static pattern shows limited fractal properties aligned with our DR9 framework.")
            print("The findings do not strongly support the theory that static patterns contain")
            print("structured energy oscillation pathways aligned to our DR9 mathematical framework.")
    
    print("\nAnalysis complete!")

if __name__ == "__main__":
    main()