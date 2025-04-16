"""
Real TV static analysis using high-resolution video frames.
"""

import os
import tempfile
import numpy as np
import matplotlib.pyplot as plt
import cv2
from yt_dlp import YoutubeDL
import time

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def download_video_segment(url, output_dir, start_time=0, duration=5):
    """
    Download a segment of a YouTube video.
    
    Args:
        url: YouTube URL
        output_dir: Directory to save the video
        start_time: Start time in seconds
        duration: Duration in seconds
    
    Returns:
        Path to downloaded video
    """
    print(f"Downloading {duration}s segment from {url} starting at {start_time}s...")
    
    # Options for yt-dlp
    options = {
        'format': 'best',
        'outtmpl': os.path.join(output_dir, 'static_segment.%(ext)s'),
        'postprocessor_args': ['-ss', str(start_time), '-t', str(duration)],
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
    }
    
    # Download the video
    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        output_path = os.path.join(output_dir, f"static_segment.mp4")
        
        # If the file doesn't exist, construct the path from the info
        if not os.path.exists(output_path):
            output_path = ydl.prepare_filename(info).replace(info['ext'], 'mp4')
    
    print(f"Downloaded video segment to: {output_path}")
    return output_path

def extract_frames(video_path, num_frames=30, skip_frames=1):
    """
    Extract frames from a video.
    
    Args:
        video_path: Path to the video file
        num_frames: Number of frames to extract
        skip_frames: Number of frames to skip between extractions
    
    Returns:
        List of extracted frames
    """
    print(f"Extracting {num_frames} frames from {video_path}...")
    
    # Open the video
    cap = cv2.VideoCapture(video_path)
    
    # Check if opened successfully
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return None
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"Video properties: {fps} fps, {total_frames} total frames")
    
    # Extract frames
    frames = []
    frame_indices = []
    
    frame_idx = 0
    count = 0
    
    while count < num_frames and frame_idx < total_frames:
        # Set the position
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
        
        # Read the frame
        ret, frame = cap.read()
        
        if ret:
            # Convert from BGR to RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frames.append(frame_rgb)
            frame_indices.append(frame_idx)
            count += 1
        
        # Skip frames
        frame_idx += skip_frames
    
    # Release the video capture
    cap.release()
    
    print(f"Extracted {len(frames)} frames")
    return frames, frame_indices, fps

def analyze_frames(frames, region_size=150):
    """
    Analyze frames for Tesla patterns.
    
    Args:
        frames: List of frames to analyze
        region_size: Size of the region to analyze in each frame
    
    Returns:
        List of results for each frame
    """
    print(f"Analyzing {len(frames)} frames...")
    
    results = []
    
    for i, frame in enumerate(frames):
        print(f"Analyzing frame {i+1}/{len(frames)}...")
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
        
        # Select center region
        h, w = gray.shape
        center_y, center_x = h // 2, w // 2
        
        region = gray[center_y-region_size//2:center_y+region_size//2,
                     center_x-region_size//2:center_x+region_size//2]
        
        # Map to digital roots (1-9)
        digital_root_map = np.zeros_like(region)
        for i in range(region.shape[0]):
            for j in range(region.shape[1]):
                digital_root_map[i, j] = calculate_digital_root(region[i, j])
        
        # Identify Tesla nodes (3, 6, 9)
        tesla_nodes_3 = (digital_root_map == 3)
        tesla_nodes_6 = (digital_root_map == 6)
        tesla_nodes_9 = (digital_root_map == 9)
        all_tesla_nodes = np.logical_or(np.logical_or(tesla_nodes_3, tesla_nodes_6), tesla_nodes_9)
        
        # Calculate Tesla node ratio
        total_nodes = digital_root_map.size
        tesla_count = np.sum(all_tesla_nodes)
        tesla_node_ratio = tesla_count / total_nodes
        
        # Count occurrences of each digital root
        dr_counts = np.zeros(10)
        for i in range(1, 10):
            dr_counts[i] = np.sum(digital_root_map == i)
        
        # Calculate digital root distribution
        dr_distribution = dr_counts / total_nodes
        
        # Tesla number distribution
        tesla_3_ratio = np.sum(tesla_nodes_3) / total_nodes
        tesla_6_ratio = np.sum(tesla_nodes_6) / total_nodes
        tesla_9_ratio = np.sum(tesla_nodes_9) / total_nodes
        
        # Calculate entropy
        non_zero_probs = dr_distribution[dr_distribution > 0]
        entropy = -np.sum(non_zero_probs * np.log2(non_zero_probs))
        
        # Create a composite image showing Tesla nodes
        tesla_img = np.zeros((*digital_root_map.shape, 3), dtype=np.uint8)
        tesla_img[tesla_nodes_3] = [255, 0, 0]    # Red for 3
        tesla_img[tesla_nodes_6] = [0, 255, 0]    # Green for 6
        tesla_img[tesla_nodes_9] = [0, 0, 255]    # Blue for 9
        
        # Generate energy flow map
        resistance = np.ones_like(digital_root_map, dtype=float) * 10.0
        resistance[tesla_nodes_3] = 3.0
        resistance[tesla_nodes_6] = 2.0
        resistance[tesla_nodes_9] = 1.0
        
        # Calculate energy flow through resistance
        energy_flow = simulate_energy_flow(resistance)
        
        # Store results
        frame_results = {
            'frame_index': i,
            'region': region,
            'digital_root_map': digital_root_map,
            'tesla_node_ratio': tesla_node_ratio,
            'tesla_3_ratio': tesla_3_ratio,
            'tesla_6_ratio': tesla_6_ratio,
            'tesla_9_ratio': tesla_9_ratio,
            'tesla_visualization': tesla_img,
            'energy_flow': energy_flow,
            'entropy': entropy,
            'dr_distribution': dr_distribution
        }
        
        results.append(frame_results)
    
    return results

def simulate_energy_flow(resistance_map, iterations=50):
    """
    Simulate energy flow through the resistance map.
    
    Args:
        resistance_map: 2D array of resistance values
        iterations: Number of diffusion iterations
    
    Returns:
        2D array of energy flow
    """
    h, w = resistance_map.shape
    
    # Initialize energy at center
    energy = np.zeros_like(resistance_map, dtype=float)
    energy[h//2, w//2] = 100.0
    
    # Conductance is inverse of resistance
    conductance = 1.0 / (resistance_map + 0.1)  # Add small value to avoid division by zero
    
    # Run diffusion for several iterations
    for _ in range(iterations):
        # Create a new energy map for this iteration
        new_energy = energy.copy()
        
        # For each cell, calculate energy flow to/from neighbors
        for i in range(1, h-1):
            for j in range(1, w-1):
                # Energy flows from high to low, proportional to conductance
                # Check each of 4 neighbors (up, down, left, right)
                neighbors = [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]
                
                for ni, nj in neighbors:
                    # Calculate energy gradient
                    gradient = energy[i, j] - energy[ni, nj]
                    
                    if gradient > 0:  # Energy flows from high to low
                        # Flow is proportional to gradient and conductance
                        flow = gradient * conductance[i, j] * 0.2
                        
                        # Update energy levels (move energy from current cell to neighbor)
                        new_energy[i, j] -= flow
                        new_energy[ni, nj] += flow
        
        # Update energy map for next iteration
        energy = new_energy
    
    return energy

def track_specific_regions(frames, results):
    """
    Track specific regions across frames to analyze oscillation patterns.
    
    Args:
        frames: List of frames
        results: List of frame analysis results
    
    Returns:
        Dictionary of tracking results
    """
    print("Tracking specific regions across frames...")
    
    # Number of frames
    num_frames = len(frames)
    
    # We'll track 9 equally spaced points in the region
    region_size = results[0]['region'].shape[0]
    grid_points = []
    
    # Create 3x3 grid of points to track
    for i in range(3):
        for j in range(3):
            # Calculate grid point position (center of each grid cell)
            y = int((i + 0.5) * region_size / 3)
            x = int((j + 0.5) * region_size / 3)
            grid_points.append((y, x))
    
    # Dictionary to store tracking results for each point
    tracking_results = {
        'grid_points': grid_points,
        'point_data': []
    }
    
    # For each grid point, track its digital root and Tesla status over time
    for point_idx, (y, x) in enumerate(grid_points):
        digital_roots = []
        is_tesla = []
        tesla_number = []
        
        for frame_idx in range(num_frames):
            dr_map = results[frame_idx]['digital_root_map']
            dr = dr_map[y, x]
            
            digital_roots.append(dr)
            is_tesla.append(dr in [3, 6, 9])
            tesla_number.append(dr if dr in [3, 6, 9] else 0)
        
        point_data = {
            'point_idx': point_idx,
            'position': (y, x),
            'digital_roots': digital_roots,
            'is_tesla': is_tesla,
            'tesla_number': tesla_number
        }
        
        tracking_results['point_data'].append(point_data)
    
    return tracking_results

def analyze_tracking_results(tracking_results, fps):
    """
    Analyze tracking results to find oscillation patterns.
    
    Args:
        tracking_results: Dictionary of tracking results
        fps: Frames per second of the video
    
    Returns:
        Dictionary of oscillation analysis
    """
    print("Analyzing tracking results for oscillation patterns...")
    
    # Analysis results
    oscillation_analysis = {
        'point_oscillations': [],
        'tesla_oscillations': [],
        'dr_transitions': []
    }
    
    # For each tracked point
    for point_data in tracking_results['point_data']:
        digital_roots = point_data['digital_roots']
        tesla_number = point_data['tesla_number']
        
        # Find where digital root changes (oscillations)
        changes = [i for i in range(1, len(digital_roots)) if digital_roots[i] != digital_roots[i-1]]
        
        # Find where Tesla status changes
        tesla_changes = [i for i in range(1, len(tesla_number)) if (tesla_number[i] in [3, 6, 9]) != (tesla_number[i-1] in [3, 6, 9])]
        
        # Calculate intervals between changes
        intervals = [changes[i] - changes[i-1] for i in range(1, len(changes))]
        
        # Calculate average interval and frequency
        avg_interval = sum(intervals) / len(intervals) if intervals else 0
        frequency = fps / avg_interval if avg_interval > 0 else 0
        
        # Calculate variation in intervals
        variation = np.std(intervals) / avg_interval if intervals and avg_interval > 0 else float('inf')
        
        # Analyze transitions between digital roots
        transitions = {}
        for i in range(1, len(digital_roots)):
            from_dr = digital_roots[i-1]
            to_dr = digital_roots[i]
            
            if from_dr != to_dr:
                key = (from_dr, to_dr)
                transitions[key] = transitions.get(key, 0) + 1
        
        # Identify dominant transitions
        if transitions:
            total_transitions = sum(transitions.values())
            transition_probs = {k: v / total_transitions for k, v in transitions.items()}
            dominant_transitions = [k for k, v in transition_probs.items() if v > 0.1]  # >10% of transitions
        else:
            dominant_transitions = []
        
        # Store results for this point
        point_oscillations = {
            'point_idx': point_data['point_idx'],
            'position': point_data['position'],
            'change_points': changes,
            'intervals': intervals,
            'avg_interval': avg_interval,
            'frequency_fps': frequency,
            'variation': variation,
            'transitions': transitions,
            'dominant_transitions': dominant_transitions
        }
        
        # Store results for Tesla transitions
        tesla_oscillations = {
            'point_idx': point_data['point_idx'],
            'position': point_data['position'],
            'tesla_changes': tesla_changes
        }
        
        oscillation_analysis['point_oscillations'].append(point_oscillations)
        oscillation_analysis['tesla_oscillations'].append(tesla_oscillations)
    
    # Overall Digital Root transitions across all points
    all_transitions = {}
    for point_osc in oscillation_analysis['point_oscillations']:
        for transition, count in point_osc['transitions'].items():
            all_transitions[transition] = all_transitions.get(transition, 0) + count
    
    # Calculate transition probabilities
    total_all_transitions = sum(all_transitions.values())
    if total_all_transitions > 0:
        transition_probs = {k: v / total_all_transitions for k, v in all_transitions.items()}
        
        # Sort by probability
        sorted_transitions = sorted(transition_probs.items(), key=lambda x: x[1], reverse=True)
        
        # Store transition analysis
        oscillation_analysis['dr_transitions'] = {
            'transitions': all_transitions,
            'probabilities': transition_probs,
            'sorted_transitions': sorted_transitions
        }
    
    return oscillation_analysis

def analyze_energy_pathways(frame_results):
    """
    Analyze energy flow pathways across frames.
    
    Args:
        frame_results: List of frame analysis results
    
    Returns:
        Dictionary of energy pathway analysis
    """
    print("Analyzing energy flow pathways...")
    
    num_frames = len(frame_results)
    
    # We'll track the stability of energy pathways over time
    energy_flows = [r['energy_flow'] for r in frame_results]
    
    # Calculate the high-energy pathway regions for each frame
    # These are regions where energy flow is in the top 25%
    pathways = []
    for flow in energy_flows:
        threshold = np.percentile(flow, 75)
        pathway = flow > threshold
        pathways.append(pathway)
    
    # Calculate pathway stability (what percentage of pixels remain in a pathway across frames)
    pathway_counts = np.zeros_like(pathways[0], dtype=int)
    
    for pathway in pathways:
        pathway_counts += pathway
    
    # Normalize to get percentage of frames where each pixel was in a pathway
    pathway_stability = pathway_counts / num_frames
    
    # Identify stable pathways (present in >50% of frames)
    stable_pathways = pathway_stability > 0.5
    
    # Calculate what percentage of potential pathway pixels are stable
    total_pathway_pixels = np.sum(pathway_counts > 0)
    stable_pathway_pixels = np.sum(stable_pathways)
    
    if total_pathway_pixels > 0:
        stability_ratio = stable_pathway_pixels / total_pathway_pixels
    else:
        stability_ratio = 0
    
    # Analyze whether stable pathways tend to form through Tesla nodes
    tesla_maps = []
    for r in frame_results:
        tesla_map = np.zeros_like(r['digital_root_map'], dtype=bool)
        tesla_map |= (r['digital_root_map'] == 3)
        tesla_map |= (r['digital_root_map'] == 6)
        tesla_map |= (r['digital_root_map'] == 9)
        tesla_maps.append(tesla_map)
    
    # Calculate average Tesla map
    avg_tesla_map = np.zeros_like(tesla_maps[0], dtype=float)
    for tesla_map in tesla_maps:
        avg_tesla_map += tesla_map
    avg_tesla_map /= len(tesla_maps)
    
    # Calculate what percentage of stable pathway pixels are in Tesla nodes
    if np.sum(stable_pathways) > 0:
        pathway_tesla_ratio = np.sum(avg_tesla_map[stable_pathways]) / np.sum(stable_pathways)
    else:
        pathway_tesla_ratio = 0
    
    # Expected Tesla ratio if pathways were random
    expected_tesla_ratio = np.mean(avg_tesla_map)
    
    # Pathway-Tesla correlation
    if expected_tesla_ratio > 0:
        pathway_tesla_correlation = pathway_tesla_ratio / expected_tesla_ratio
    else:
        pathway_tesla_correlation = 0
    
    return {
        'pathway_stability': pathway_stability,
        'stable_pathways': stable_pathways,
        'stability_ratio': stability_ratio,
        'pathway_tesla_ratio': pathway_tesla_ratio,
        'expected_tesla_ratio': expected_tesla_ratio,
        'pathway_tesla_correlation': pathway_tesla_correlation
    }

def analyze_fractal_properties(frame_results):
    """
    Analyze fractal properties at different scales to identify self-similar patterns.
    
    Args:
        frame_results: List of frame analysis results
    
    Returns:
        Dictionary of fractal analysis results
    """
    print("Analyzing fractal properties...")
    
    # We'll analyze the digital root maps at different scales
    dr_maps = [r['digital_root_map'] for r in frame_results]
    
    # Choose a representative frame for detailed analysis
    middle_frame = len(dr_maps) // 2
    original_map = dr_maps[middle_frame]
    
    # Analysis results
    fractal_analysis = {
        'scale_metrics': [],
        'self_similarity': {},
        'dr9_alignment': {}
    }
    
    # Analyze at different scales
    scales = [1, 2, 4, 8]  # 100%, 50%, 25%, 12.5% of original size
    
    for scale in scales:
        # Calculate new dimensions
        h, w = original_map.shape
        new_h, new_w = h // scale, w // scale
        
        # Skip if too small
        if new_h < 10 or new_w < 10:
            continue
        
        # Downsample by local averaging
        downsampled = np.zeros((new_h, new_w), dtype=int)
        
        for i in range(new_h):
            for j in range(new_w):
                # Get block from original
                block = original_map[i*scale:(i+1)*scale, j*scale:(j+1)*scale]
                
                # Most common digital root in block
                values, counts = np.unique(block, return_counts=True)
                most_common_idx = np.argmax(counts)
                downsampled[i, j] = values[most_common_idx]
        
        # Calculate Tesla metrics for this scale
        tesla_nodes_3 = (downsampled == 3)
        tesla_nodes_6 = (downsampled == 6)
        tesla_nodes_9 = (downsampled == 9)
        all_tesla_nodes = np.logical_or(np.logical_or(tesla_nodes_3, tesla_nodes_6), tesla_nodes_9)
        
        tesla_ratio = np.sum(all_tesla_nodes) / downsampled.size
        tesla_3_ratio = np.sum(tesla_nodes_3) / downsampled.size
        tesla_6_ratio = np.sum(tesla_nodes_6) / downsampled.size
        tesla_9_ratio = np.sum(tesla_nodes_9) / downsampled.size
        
        # Count for each digital root
        dr_counts = np.zeros(10, dtype=int)
        for i in range(1, 10):
            dr_counts[i] = np.sum(downsampled == i)
        
        # Calculate distribution
        dr_distribution = dr_counts / downsampled.size
        
        # Store results for this scale
        scale_metrics = {
            'scale': scale,
            'dimensions': (new_h, new_w),
            'tesla_ratio': tesla_ratio,
            'tesla_3_ratio': tesla_3_ratio,
            'tesla_6_ratio': tesla_6_ratio,
            'tesla_9_ratio': tesla_9_ratio,
            'dr_distribution': dr_distribution
        }
        
        fractal_analysis['scale_metrics'].append(scale_metrics)
    
    # Calculate self-similarity metrics
    if len(fractal_analysis['scale_metrics']) > 1:
        # Compare Tesla ratios across scales
        tesla_ratios = [m['tesla_ratio'] for m in fractal_analysis['scale_metrics']]
        
        # Standard deviation of Tesla ratios across scales
        tesla_std = np.std(tesla_ratios)
        
        # Mean Tesla ratio
        tesla_mean = np.mean(tesla_ratios)
        
        # Coefficient of variation (lower means more self-similar)
        if tesla_mean > 0:
            tesla_cv = tesla_std / tesla_mean
        else:
            tesla_cv = float('inf')
        
        # Compare DR distributions across scales
        dr_distributions = [m['dr_distribution'] for m in fractal_analysis['scale_metrics']]
        
        # Calculate Kullback-Leibler divergence between distributions
        kl_divs = []
        for i in range(len(dr_distributions)):
            for j in range(i+1, len(dr_distributions)):
                dist1 = dr_distributions[i]
                dist2 = dr_distributions[j]
                
                # Add small epsilon to avoid division by zero
                dist1 = dist1 + 1e-10
                dist2 = dist2 + 1e-10
                
                # Normalize
                dist1 = dist1 / np.sum(dist1)
                dist2 = dist2 / np.sum(dist2)
                
                # KL divergence
                kl_div = np.sum(dist1 * np.log(dist1 / dist2))
                kl_divs.append(kl_div)
        
        # Average KL divergence (lower means more self-similar)
        avg_kl_div = np.mean(kl_divs) if kl_divs else float('inf')
        
        fractal_analysis['self_similarity'] = {
            'tesla_std': tesla_std,
            'tesla_mean': tesla_mean,
            'tesla_cv': tesla_cv,
            'avg_kl_div': avg_kl_div
        }
    
    # Calculate DR9 alignment (how well the fractal structure aligns with our DR9 framework)
    # Ideal DR9 alignment would show:
    # 1. High Tesla ratio at all scales
    # 2. Self-similarity across scales
    # 3. Stable relationships between Tesla numbers
    
    # Calculate average Tesla ratio across scales
    avg_tesla_ratio = np.mean([m['tesla_ratio'] for m in fractal_analysis['scale_metrics']])
    
    # Calculate how much higher this is than expected (33.3% for random)
    expected_tesla_ratio = 1/3  # 3 out of 9 digital roots are Tesla numbers
    
    # DR9 alignment score (how much better than random)
    if expected_tesla_ratio > 0:
        dr9_alignment_score = avg_tesla_ratio / expected_tesla_ratio
    else:
        dr9_alignment_score = 0
    
    # Self-similarity score (inverse of coefficient of variation, higher is better)
    self_similarity_score = 1 / (1 + fractal_analysis['self_similarity'].get('tesla_cv', float('inf')))
    
    # Overall DR9 fractal score
    dr9_fractal_score = (dr9_alignment_score + self_similarity_score) / 2
    
    fractal_analysis['dr9_alignment'] = {
        'avg_tesla_ratio': avg_tesla_ratio,
        'expected_tesla_ratio': expected_tesla_ratio,
        'dr9_alignment_score': dr9_alignment_score,
        'self_similarity_score': self_similarity_score,
        'dr9_fractal_score': dr9_fractal_score
    }
    
    return fractal_analysis

def visualize_results(frames, frame_results, tracking_results, energy_analysis, fractal_analysis):
    """
    Visualize the analysis results.
    
    Args:
        frames: List of video frames
        frame_results: Frame analysis results
        tracking_results: Results of tracking specific regions
        energy_analysis: Energy pathway analysis
        fractal_analysis: Fractal property analysis
    
    Returns:
        Dictionary of visualization figures
    """
    print("Creating visualizations...")
    
    visualizations = {}
    
    # 1. Tesla node visualization
    fig1 = plt.figure(figsize=(15, 10))
    fig1.suptitle('Tesla Node Analysis of Real Static Pattern', fontsize=16)
    
    # Choose a representative frame
    middle_frame = len(frames) // 2
    
    # Original frame
    plt.subplot(2, 3, 1)
    plt.imshow(frames[middle_frame])
    plt.title('Original Frame')
    plt.axis('off')
    
    # Center region
    plt.subplot(2, 3, 2)
    plt.imshow(frame_results[middle_frame]['region'], cmap='gray')
    plt.title('Center Region')
    plt.axis('off')
    
    # Digital root map
    plt.subplot(2, 3, 3)
    plt.imshow(frame_results[middle_frame]['digital_root_map'], cmap='viridis')
    plt.title('Digital Root Map')
    plt.colorbar(label='Digital Root')
    plt.axis('off')
    
    # Tesla visualization
    plt.subplot(2, 3, 4)
    plt.imshow(frame_results[middle_frame]['tesla_visualization'])
    plt.title('Tesla Nodes (3=Red, 6=Green, 9=Blue)')
    plt.axis('off')
    
    # Energy flow
    plt.subplot(2, 3, 5)
    plt.imshow(frame_results[middle_frame]['energy_flow'], cmap='hot')
    plt.title('Energy Flow')
    plt.colorbar(label='Energy Level')
    plt.axis('off')
    
    # Digital root distribution
    plt.subplot(2, 3, 6)
    bar_positions = np.arange(1, 10)
    plt.bar(bar_positions, frame_results[middle_frame]['dr_distribution'][1:10])
    plt.xlabel('Digital Root')
    plt.ylabel('Frequency')
    plt.title('Digital Root Distribution')
    plt.xticks(bar_positions)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    visualizations['tesla_nodes'] = fig1
    
    # 2. Tesla ratio evolution over frames
    fig2 = plt.figure(figsize=(15, 6))
    fig2.suptitle('Tesla Ratio Evolution Across Frames', fontsize=16)
    
    # Tesla ratios over frames
    plt.subplot(1, 2, 1)
    frame_indices = [r['frame_index'] for r in frame_results]
    tesla_ratios = [r['tesla_node_ratio'] for r in frame_results]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in frame_results]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in frame_results]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in frame_results]
    
    plt.plot(frame_indices, tesla_ratios, 'ko-', label='Total Tesla')
    plt.plot(frame_indices, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(frame_indices, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(frame_indices, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.xlabel('Frame Index')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios')
    plt.legend()
    plt.grid(True)
    
    # Tesla balance
    plt.subplot(1, 2, 2)
    
    # For each frame, calculate Tesla balance
    tesla_balances = []
    for r in frame_results:
        tesla_3 = r['tesla_3_ratio']
        tesla_6 = r['tesla_6_ratio']
        tesla_9 = r['tesla_9_ratio']
        
        total_tesla = tesla_3 + tesla_6 + tesla_9
        
        if total_tesla > 0:
            balance_3 = tesla_3 / total_tesla
            balance_6 = tesla_6 / total_tesla
            balance_9 = tesla_9 / total_tesla
            
            # Perfect balance would give 0, complete imbalance would approach 1
            balance = 1 - (3 * min(balance_3, balance_6, balance_9))
        else:
            balance = 1.0
        
        tesla_balances.append(balance)
    
    plt.plot(frame_indices, tesla_balances, 'mo-')
    plt.xlabel('Frame Index')
    plt.ylabel('Tesla Balance (0=perfect)')
    plt.title('Tesla Number Balance')
    plt.grid(True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    visualizations['tesla_evolution'] = fig2
    
    # 3. Region tracking visualization
    fig3 = plt.figure(figsize=(15, 10))
    fig3.suptitle('Tracking Specific Regions for Oscillation Patterns', fontsize=16)
    
    # Select a subset of tracked points to visualize
    points_to_show = min(4, len(tracking_results['point_data']))
    point_indices = list(range(points_to_show))
    
    for i, point_idx in enumerate(point_indices):
        point_data = tracking_results['point_data'][point_idx]
        y, x = point_data['position']
        
        # Digital root evolution
        plt.subplot(points_to_show, 2, 2*i+1)
        plt.plot(frame_indices, point_data['digital_roots'], 'ko-')
        plt.axhline(y=3, color='r', linestyle='--', alpha=0.5)
        plt.axhline(y=6, color='g', linestyle='--', alpha=0.5)
        plt.axhline(y=9, color='b', linestyle='--', alpha=0.5)
        plt.xlabel('Frame Index')
        plt.ylabel('Digital Root')
        plt.title(f'Point {point_idx+1} at ({y},{x}): Digital Root Evolution')
        plt.ylim(0.5, 9.5)
        plt.yticks(range(1, 10))
        plt.grid(True)
        
        # Tesla status
        plt.subplot(points_to_show, 2, 2*i+2)
        plt.plot(frame_indices, point_data['tesla_number'], 'ko-')
        plt.xlabel('Frame Index')
        plt.ylabel('Tesla Number (0=not Tesla)')
        plt.title(f'Point {point_idx+1}: Tesla Number Evolution')
        plt.yticks([0, 3, 6, 9])
        plt.grid(True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    visualizations['region_tracking'] = fig3
    
    # 4. Energy pathway visualization
    fig4 = plt.figure(figsize=(15, 6))
    fig4.suptitle('Energy Pathway Analysis', fontsize=16)
    
    # Pathway stability map
    plt.subplot(1, 3, 1)
    plt.imshow(energy_analysis['pathway_stability'], cmap='viridis')
    plt.title('Pathway Stability')
    plt.colorbar(label='Stability (0-1)')
    plt.axis('off')
    
    # Stable pathways
    plt.subplot(1, 3, 2)
    plt.imshow(energy_analysis['stable_pathways'], cmap='gray')
    plt.title(f'Stable Pathways (>50% frames)')
    plt.axis('off')
    
    # Pathway-Tesla correlation
    plt.subplot(1, 3, 3)
    labels = ['Pathway-Tesla\nCorrelation', 'Stability\nRatio']
    values = [energy_analysis['pathway_tesla_correlation'], energy_analysis['stability_ratio']]
    plt.bar(labels, values)
    plt.ylabel('Value')
    plt.title('Energy Pathway Metrics')
    for i, v in enumerate(values):
        plt.text(i, v + 0.01, f'{v:.2f}', ha='center')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    visualizations['energy_pathways'] = fig4
    
    # 5. Fractal property visualization
    fig5 = plt.figure(figsize=(15, 6))
    fig5.suptitle('Fractal Property Analysis', fontsize=16)
    
    # Tesla ratio across scales
    plt.subplot(1, 3, 1)
    scales = [m['scale'] for m in fractal_analysis['scale_metrics']]
    tesla_ratios = [m['tesla_ratio'] for m in fractal_analysis['scale_metrics']]
    tesla_3_ratios = [m['tesla_3_ratio'] for m in fractal_analysis['scale_metrics']]
    tesla_6_ratios = [m['tesla_6_ratio'] for m in fractal_analysis['scale_metrics']]
    tesla_9_ratios = [m['tesla_9_ratio'] for m in fractal_analysis['scale_metrics']]
    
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
    
    # DR9 alignment
    plt.subplot(1, 3, 2)
    labels = ['DR9 Alignment', 'Self-Similarity', 'DR9 Fractal Score']
    values = [
        fractal_analysis['dr9_alignment']['dr9_alignment_score'],
        fractal_analysis['dr9_alignment']['self_similarity_score'],
        fractal_analysis['dr9_alignment']['dr9_fractal_score']
    ]
    plt.bar(labels, values)
    plt.ylabel('Score (higher is better)')
    plt.title('DR9 Fractal Alignment Metrics')
    plt.ylim(0, max(values) * 1.1)
    for i, v in enumerate(values):
        plt.text(i, v + 0.01, f'{v:.2f}', ha='center')
    
    # Digital root distribution across scales
    plt.subplot(1, 3, 3)
    
    for i, scale_metric in enumerate(fractal_analysis['scale_metrics']):
        plt.plot(range(1, 10), scale_metric['dr_distribution'][1:10], 'o-', 
                label=f'Scale {scale_metric["scale"]}')
    
    plt.xlabel('Digital Root')
    plt.ylabel('Frequency')
    plt.title('Digital Root Distribution Across Scales')
    plt.xticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    visualizations['fractal_properties'] = fig5
    
    # Save all visualizations
    for name, fig in visualizations.items():
        output_path = f'{name}_visualization.png'
        fig.savefig(output_path)
        print(f"Saved {name} visualization to: {output_path}")
    
    return visualizations

def main():
    # Create a temporary directory
    temp_dir = tempfile.mkdtemp()
    print(f"Using temporary directory: {temp_dir}")
    
    # YouTube URL for TV static
    url = 'https://www.youtube.com/watch?v=t0I4mTEdAf8'
    
    # Download a segment of the video
    video_path = download_video_segment(url, temp_dir, start_time=30, duration=2)
    
    if video_path and os.path.exists(video_path):
        # Extract frames
        frames, frame_indices, fps = extract_frames(video_path, num_frames=10, skip_frames=2)
        
        if frames:
            # Analyze frames
            frame_results = analyze_frames(frames, region_size=150)
            
            # Track specific regions
            tracking_results = track_specific_regions(frames, frame_results)
            
            # Analyze tracking results
            oscillation_analysis = analyze_tracking_results(tracking_results, fps)
            
            # Analyze energy pathways
            energy_analysis = analyze_energy_pathways(frame_results)
            
            # Analyze fractal properties
            fractal_analysis = analyze_fractal_properties(frame_results)
            
            # Visualize results
            visualizations = visualize_results(frames, frame_results, tracking_results, energy_analysis, fractal_analysis)
            
            # Print summary of findings
            print("\n----- SUMMARY OF FINDINGS -----")
            
            # Tesla node statistics
            tesla_ratios = [r['tesla_node_ratio'] for r in frame_results]
            avg_tesla_ratio = sum(tesla_ratios) / len(tesla_ratios)
            
            print(f"Average Tesla Node Ratio: {avg_tesla_ratio:.3f}")
            print(f"Expected Tesla Node Ratio (random): 0.333")
            print(f"Tesla Ratio Deviation: {(avg_tesla_ratio - 1/3) / (1/3):.1%}")
            
            # Oscillation patterns
            print("\nOscillation Patterns:")
            
            # Count points with consistent oscillations
            consistent_oscillations = 0
            oscillation_frequencies = []
            
            for point_osc in oscillation_analysis['point_oscillations']:
                if point_osc['variation'] < 0.3 and point_osc['avg_interval'] > 0:  # Low variation = consistent pattern
                    consistent_oscillations += 1
                    oscillation_frequencies.append(point_osc['frequency_fps'])
            
            total_points = len(oscillation_analysis['point_oscillations'])
            
            print(f"Points with consistent oscillations: {consistent_oscillations}/{total_points}")
            
            if oscillation_frequencies:
                avg_freq = sum(oscillation_frequencies) / len(oscillation_frequencies)
                print(f"Average oscillation frequency: {avg_freq:.2f} Hz")
            
            # Dominant DR transitions
            if 'dr_transitions' in oscillation_analysis and 'sorted_transitions' in oscillation_analysis['dr_transitions']:
                dominant_transitions = [t for t, p in oscillation_analysis['dr_transitions']['sorted_transitions'] if p > 0.05]
                
                print("\nDominant Digital Root Transitions (>5% probability):")
                for transition, prob in [(t, oscillation_analysis['dr_transitions']['probabilities'][t]) for t in dominant_transitions]:
                    from_dr, to_dr = transition
                    print(f"  {from_dr} -> {to_dr}: {prob:.2f}")
            
            # Energy pathway findings
            print("\nEnergy Pathway Analysis:")
            print(f"Pathway stability ratio: {energy_analysis['stability_ratio']:.3f}")
            print(f"Pathway-Tesla correlation: {energy_analysis['pathway_tesla_correlation']:.3f} (>1 means pathways prefer Tesla nodes)")
            
            # Fractal properties
            print("\nFractal Property Analysis:")
            print(f"DR9 alignment score: {fractal_analysis['dr9_alignment']['dr9_alignment_score']:.3f}")
            print(f"Self-similarity score: {fractal_analysis['dr9_alignment']['self_similarity_score']:.3f}")
            print(f"Overall DR9 fractal score: {fractal_analysis['dr9_alignment']['dr9_fractal_score']:.3f}")
            
            # Overall conclusion
            print("\nOVERALL CONCLUSION:")
            if (avg_tesla_ratio > 0.34 and  # Higher than expected Tesla ratio
                consistent_oscillations > total_points/4 and  # At least 25% of points show consistent oscillations
                energy_analysis['pathway_tesla_correlation'] > 1.0 and  # Pathways prefer Tesla nodes
                fractal_analysis['dr9_alignment']['dr9_fractal_score'] > 0.5):  # Good DR9 alignment
                
                print("The static pattern shows significant alignment with our DR9 framework:")
                print("- Higher than expected Tesla node presence")
                print("- Consistent oscillation patterns in multiple regions")
                print("- Energy pathways preferentially forming through Tesla nodes")
                print("- Good fractal self-similarity with DR9 alignment across scales")
                print("These findings support the theory that TV static contains structured energy oscillation pathways.")
            else:
                print("The static pattern shows some alignment with our DR9 framework, but the evidence is not conclusive:")
                
                if avg_tesla_ratio > 0.34:
                    print("+ Higher than expected Tesla node presence")
                else:
                    print("- Tesla node presence close to random expectation")
                
                if consistent_oscillations > total_points/4:
                    print(f"+ Consistent oscillation patterns in {consistent_oscillations}/{total_points} regions")
                else:
                    print(f"- Few consistent oscillation patterns ({consistent_oscillations}/{total_points} regions)")
                
                if energy_analysis['pathway_tesla_correlation'] > 1.0:
                    print("+ Energy pathways preferentially forming through Tesla nodes")
                else:
                    print("- Energy pathways do not show strong preference for Tesla nodes")
                
                if fractal_analysis['dr9_alignment']['dr9_fractal_score'] > 0.5:
                    print("+ Good fractal self-similarity with DR9 alignment across scales")
                else:
                    print("- Limited fractal self-similarity with DR9 alignment")
                
                print("More detailed analysis with higher quality data would be needed for conclusive results.")
    
    print(f"\nAll analysis files saved to: {os.getcwd()}")
    print("\nAnalysis complete!")

if __name__ == "__main__":
    main()