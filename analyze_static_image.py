"""
Temporary script to analyze static pattern from the image.
This script doesn't modify the main application but analyzes 
the static pattern image using our DR9 framework principles.
"""

import os
import tempfile
import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import time

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_image(image_path):
    """Analyze a static pattern image using DR9 framework principles."""
    print(f"Analyzing image: {image_path}")
    
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    
    # Analyze the image
    analysis_results = analyze_pattern(gray)
    
    return img_rgb, analysis_results

def analyze_pattern(gray_image):
    """Apply DR9 analysis to a grayscale image."""
    # Normalize pixel values to 0-255 range
    if gray_image.max() > 1.0:
        normalized = gray_image
    else:
        normalized = (gray_image * 255).astype(np.uint8)
        
    # Map to digital roots (1-9)
    h, w = normalized.shape
    digital_root_map = np.zeros_like(normalized)
    for i in range(h):
        for j in range(w):
            digital_root_map[i, j] = calculate_digital_root(normalized[i, j])
            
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
    
    # Calculate Tesla balance - perfect balance would be equal distribution (0.333 each)
    total_tesla = tesla_3_ratio + tesla_6_ratio + tesla_9_ratio
    if total_tesla > 0:
        balance_3 = tesla_3_ratio / total_tesla
        balance_6 = tesla_6_ratio / total_tesla
        balance_9 = tesla_9_ratio / total_tesla
        
        # Perfect balance would give 0, complete imbalance would approach 1
        tesla_balance = 1 - (3 * min(balance_3, balance_6, balance_9))
    else:
        tesla_balance = 1.0
    
    # Calculate entropy of the distribution
    # Low entropy means more organized pattern
    non_zero_probs = dr_distribution[dr_distribution > 0]
    entropy = -np.sum(non_zero_probs * np.log2(non_zero_probs))
    
    # Create a composite image showing Tesla nodes
    tesla_img = np.zeros((*digital_root_map.shape, 3), dtype=np.uint8)
    tesla_img[tesla_nodes_3] = [255, 0, 0]    # Red for 3
    tesla_img[tesla_nodes_6] = [0, 255, 0]    # Green for 6
    tesla_img[tesla_nodes_9] = [0, 0, 255]    # Blue for 9
    
    # Generate energy flow map based on Tesla nodes
    # We simulate energy flow through paths of least resistance (Tesla nodes)
    energy_flow = generate_energy_flow(digital_root_map)
    
    # Find energy pathways (regions of high energy flow)
    energy_pathways = find_energy_pathways(energy_flow)
    
    # Return analysis results
    results = {
        'digital_root_map': digital_root_map,
        'tesla_node_ratio': tesla_node_ratio,
        'dr_distribution': dr_distribution,
        'tesla_3_ratio': tesla_3_ratio,
        'tesla_6_ratio': tesla_6_ratio,
        'tesla_9_ratio': tesla_9_ratio,
        'tesla_balance': tesla_balance,
        'entropy': entropy,
        'tesla_visualization': tesla_img,
        'energy_flow': energy_flow,
        'energy_pathways': energy_pathways
    }
    
    return results

def generate_energy_flow(digital_root_map):
    """
    Generate energy flow map based on the digital root map.
    Energy flows more easily through Tesla nodes (3, 6, 9).
    """
    h, w = digital_root_map.shape
    
    # Create resistance map (inverse of conductance)
    # Lower values for Tesla nodes = less resistance = more energy flow
    resistance = np.ones_like(digital_root_map, dtype=float) * 10.0  # Base resistance
    
    # Tesla nodes have lower resistance
    resistance[digital_root_map == 3] = 3.0
    resistance[digital_root_map == 6] = 2.0
    resistance[digital_root_map == 9] = 1.0  # Lowest resistance for 9
    
    # Initialize energy map with a point source in the center
    energy = np.zeros_like(digital_root_map, dtype=float)
    energy[h//2, w//2] = 100.0  # Center energy source
    
    # Simulate energy diffusion with resistance
    # Higher conductance (lower resistance) = more energy flow
    conductance = 1.0 / resistance
    
    # Run diffusion for several iterations
    iterations = 50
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

def find_energy_pathways(energy_flow):
    """
    Identify energy pathways (regions of high energy flow).
    """
    # Threshold energy flow to find pathways
    threshold = np.percentile(energy_flow, 75)  # Top 25% of energy flow
    pathways = energy_flow > threshold
    
    return pathways

def visualize_results(original_img, results, output_path=None):
    """Create visualizations of the analysis results."""
    # Create a figure
    fig = plt.figure(figsize=(14, 10))
    fig.suptitle('DR9 Static Pattern Analysis', fontsize=16)
    
    # Original image
    plt.subplot(2, 3, 1)
    plt.imshow(original_img)
    plt.title('Original Image')
    plt.axis('off')
    
    # Digital root map
    plt.subplot(2, 3, 2)
    plt.imshow(results['digital_root_map'], cmap='viridis')
    plt.title('Digital Root Map')
    plt.colorbar(label='Digital Root')
    plt.axis('off')
    
    # Tesla nodes visualization
    plt.subplot(2, 3, 3)
    plt.imshow(results['tesla_visualization'])
    plt.title('Tesla Nodes (3=Red, 6=Green, 9=Blue)')
    plt.axis('off')
    
    # Energy flow visualization
    plt.subplot(2, 3, 4)
    plt.imshow(results['energy_flow'], cmap='hot')
    plt.title('Energy Flow')
    plt.colorbar(label='Energy Level')
    plt.axis('off')
    
    # Energy pathways visualization
    plt.subplot(2, 3, 5)
    plt.imshow(results['energy_pathways'], cmap='gray')
    plt.title('Energy Pathways')
    plt.axis('off')
    
    # Digital root distribution
    plt.subplot(2, 3, 6)
    bar_positions = np.arange(1, 10)
    plt.bar(bar_positions, results['dr_distribution'][1:10])
    plt.xlabel('Digital Root')
    plt.ylabel('Frequency')
    plt.title('Digital Root Distribution')
    plt.xticks(bar_positions)
    
    # Add metrics as text
    metrics_text = f"""
    Tesla Node Ratio: {results['tesla_node_ratio']:.3f}
    Tesla 3 Ratio: {results['tesla_3_ratio']:.3f}
    Tesla 6 Ratio: {results['tesla_6_ratio']:.3f}
    Tesla 9 Ratio: {results['tesla_9_ratio']:.3f}
    Tesla Balance: {results['tesla_balance']:.3f}
    Digital Root Entropy: {results['entropy']:.3f}
    """
    plt.figtext(0.5, 0.01, metrics_text, ha='center', fontsize=12, bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    
    plt.tight_layout(rect=[0, 0.05, 1, 0.95])
    
    # Save figure if output path provided
    if output_path:
        plt.savefig(output_path)
        print(f"Visualization saved to: {output_path}")
    
    return fig

def analyze_static_regions(image_path, num_regions=5):
    """Analyze multiple regions of the static pattern."""
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    
    h, w = gray.shape
    region_size = min(h, w) // 4  # Size of each region to analyze
    
    # Define regions to analyze (different parts of the image)
    regions = []
    
    # Center region
    center_x, center_y = w // 2, h // 2
    regions.append((
        'Center',
        gray[center_y-region_size//2:center_y+region_size//2,
             center_x-region_size//2:center_x+region_size//2]
    ))
    
    # Corner regions
    regions.append((
        'Top Left',
        gray[0:region_size, 0:region_size]
    ))
    
    regions.append((
        'Top Right',
        gray[0:region_size, w-region_size:w]
    ))
    
    regions.append((
        'Bottom Left',
        gray[h-region_size:h, 0:region_size]
    ))
    
    regions.append((
        'Bottom Right',
        gray[h-region_size:h, w-region_size:w]
    ))
    
    # Analyze each region
    region_results = []
    
    for region_name, region_img in regions:
        print(f"Analyzing region: {region_name}")
        results = analyze_pattern(region_img)
        region_results.append((region_name, region_img, results))
    
    return img_rgb, region_results

def visualize_region_comparison(region_results, output_path=None):
    """Compare Tesla patterns across different regions."""
    # Extract metrics
    region_names = [r[0] for r in region_results]
    tesla_ratios = [r[2]['tesla_node_ratio'] for r in region_results]
    tesla_3_ratios = [r[2]['tesla_3_ratio'] for r in region_results]
    tesla_6_ratios = [r[2]['tesla_6_ratio'] for r in region_results]
    tesla_9_ratios = [r[2]['tesla_9_ratio'] for r in region_results]
    entropies = [r[2]['entropy'] for r in region_results]
    balances = [r[2]['tesla_balance'] for r in region_results]
    
    # Create a figure
    fig = plt.figure(figsize=(14, 10))
    fig.suptitle('Region Comparison', fontsize=16)
    
    # Tesla ratios by region
    plt.subplot(2, 2, 1)
    x = np.arange(len(region_names))
    width = 0.2
    
    plt.bar(x - width*1.5, tesla_3_ratios, width, label='Tesla 3', color='red')
    plt.bar(x - width/2, tesla_6_ratios, width, label='Tesla 6', color='green')
    plt.bar(x + width/2, tesla_9_ratios, width, label='Tesla 9', color='blue')
    plt.bar(x + width*1.5, tesla_ratios, width, label='Total Tesla', color='purple')
    
    plt.xlabel('Region')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios by Region')
    plt.xticks(x, region_names, rotation=45)
    plt.legend()
    
    # Digital root entropy by region
    plt.subplot(2, 2, 2)
    plt.bar(region_names, entropies, color='teal')
    plt.xlabel('Region')
    plt.ylabel('Entropy')
    plt.title('Digital Root Entropy by Region')
    plt.xticks(rotation=45)
    
    # Tesla balance by region
    plt.subplot(2, 2, 3)
    plt.bar(region_names, balances, color='orange')
    plt.xlabel('Region')
    plt.ylabel('Balance (0=perfect)')
    plt.title('Tesla Balance by Region')
    plt.xticks(rotation=45)
    
    # Energy pathways
    plt.subplot(2, 2, 4)
    
    # Create a pie chart of Tesla number distribution
    avg_3 = np.mean(tesla_3_ratios)
    avg_6 = np.mean(tesla_6_ratios)
    avg_9 = np.mean(tesla_9_ratios)
    
    tesla_distribution = [avg_3, avg_6, avg_9]
    labels = ['Tesla 3', 'Tesla 6', 'Tesla 9']
    colors = ['red', 'green', 'blue']
    
    plt.pie(tesla_distribution, labels=labels, colors=colors, autopct='%1.1f%%',
            startangle=90, explode=(0.05, 0.05, 0.05))
    plt.title('Overall Tesla Number Distribution')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save figure if output path provided
    if output_path:
        plt.savefig(output_path)
        print(f"Visualization saved to: {output_path}")
    
    return fig

def analyze_and_visualize_simulated_time_steps(image_path, num_time_steps=9):
    """
    Simulate a time series by applying subtle transformations to the static image.
    This mimics how the static pattern might change over time.
    """
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    
    # Create simulated time steps by applying transformations
    time_series_results = []
    
    for t in range(num_time_steps):
        print(f"Simulating time step {t+1}/{num_time_steps}...")
        
        # Copy original image
        time_step_img = gray.copy()
        
        if t > 0:
            # Apply a transformation to simulate time evolution
            # Options:
            # 1. Small random noise addition
            # 2. Slight rotation
            # 3. Small brightness/contrast change
            # 4. Subtle blur
            # We'll use a combination of these
            
            # 1. Add small amount of random noise
            noise = np.random.normal(0, 5, time_step_img.shape).astype(np.int16)
            time_step_img = np.clip(time_step_img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
            
            # 2. Apply a very small rotation (less than 1 degree)
            angle = (t * 0.2) % 1.0  # Small rotation angle (0-1 degrees)
            M = cv2.getRotationMatrix2D((time_step_img.shape[1]//2, time_step_img.shape[0]//2), angle, 1)
            time_step_img = cv2.warpAffine(time_step_img, M, (time_step_img.shape[1], time_step_img.shape[0]))
            
            # 3. Slight brightness adjustment
            brightness = 5 * np.sin(t * np.pi / 4)  # Oscillating brightness change
            time_step_img = np.clip(time_step_img.astype(np.int16) + brightness, 0, 255).astype(np.uint8)
        
        # Analyze this time step
        results = analyze_pattern(time_step_img)
        time_series_results.append((t, time_step_img, results))
    
    # Visualize the time series results
    return visualize_time_series(time_series_results)

def visualize_time_series(time_series_results, output_path=None):
    """Visualize the time series analysis and detect oscillation patterns."""
    # Extract metrics over time
    time_steps = [r[0] for r in time_series_results]
    tesla_ratios = [r[2]['tesla_node_ratio'] for r in time_series_results]
    tesla_3_ratios = [r[2]['tesla_3_ratio'] for r in time_series_results]
    tesla_6_ratios = [r[2]['tesla_6_ratio'] for r in time_series_results]
    tesla_9_ratios = [r[2]['tesla_9_ratio'] for r in time_series_results]
    entropies = [r[2]['entropy'] for r in time_series_results]
    
    # Create a figure
    fig = plt.figure(figsize=(14, 10))
    fig.suptitle('Static Pattern Evolution Over Time', fontsize=16)
    
    # Tesla ratios over time
    plt.subplot(2, 2, 1)
    plt.plot(time_steps, tesla_ratios, 'o-', label='Total Tesla')
    plt.plot(time_steps, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(time_steps, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(time_steps, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.xlabel('Time Step')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios Over Time')
    plt.legend()
    plt.grid(True)
    
    # Entropy over time
    plt.subplot(2, 2, 2)
    plt.plot(time_steps, entropies, 'o-')
    plt.xlabel('Time Step')
    plt.ylabel('Entropy')
    plt.title('Digital Root Entropy Over Time')
    plt.grid(True)
    
    # Calculate oscillations (changes in direction)
    if len(time_steps) > 2:
        # Calculate changes between time steps
        changes_3 = [tesla_3_ratios[i+1] - tesla_3_ratios[i] for i in range(len(tesla_3_ratios)-1)]
        changes_6 = [tesla_6_ratios[i+1] - tesla_6_ratios[i] for i in range(len(tesla_6_ratios)-1)]
        changes_9 = [tesla_9_ratios[i+1] - tesla_9_ratios[i] for i in range(len(tesla_9_ratios)-1)]
        change_times = time_steps[:-1]
        
        # Plot changes
        plt.subplot(2, 2, 3)
        plt.plot(change_times, changes_3, 'ro-', label='Tesla 3')
        plt.plot(change_times, changes_6, 'go-', label='Tesla 6')
        plt.plot(change_times, changes_9, 'bo-', label='Tesla 9')
        plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        plt.xlabel('Time Step')
        plt.ylabel('Change in Ratio')
        plt.title('Tesla Number Changes Between Time Steps')
        plt.legend()
        plt.grid(True)
        
        # Find oscillation points (where sign changes)
        def find_oscillations(changes):
            oscillations = []
            for i in range(len(changes)-1):
                if changes[i] * changes[i+1] < 0:  # Sign change
                    oscillations.append(i+1)
            return oscillations
        
        oscillations_3 = find_oscillations(changes_3)
        oscillations_6 = find_oscillations(changes_6)
        oscillations_9 = find_oscillations(changes_9)
        
        # Annotate oscillation points
        for osc in oscillations_3:
            plt.axvline(x=change_times[osc], color='r', linestyle='--', alpha=0.5)
        
        for osc in oscillations_6:
            plt.axvline(x=change_times[osc], color='g', linestyle='--', alpha=0.5)
        
        for osc in oscillations_9:
            plt.axvline(x=change_times[osc], color='b', linestyle='--', alpha=0.5)
        
        # Display oscillation stats
        oscillation_stats = f"""
        Tesla 3 Oscillations: {len(oscillations_3)}
        Tesla 6 Oscillations: {len(oscillations_6)}
        Tesla 9 Oscillations: {len(oscillations_9)}
        """
        
        plt.subplot(2, 2, 4)
        plt.axis('off')
        plt.text(0.1, 0.8, oscillation_stats, fontsize=12)
        
        # Check for pattern consistency
        def check_interval_consistency(oscillations, threshold=0.2):
            if len(oscillations) < 2:
                return "No oscillation pattern detected."
            
            intervals = [oscillations[i+1] - oscillations[i] for i in range(len(oscillations)-1)]
            
            if not intervals:
                return "Insufficient data for pattern analysis."
            
            avg_interval = sum(intervals) / len(intervals)
            
            # Check if intervals are consistent
            is_consistent = all(abs(i - avg_interval) / avg_interval < threshold for i in intervals)
            
            if is_consistent:
                return f"Consistent oscillation pattern detected! Average interval: {avg_interval:.2f} time steps"
            else:
                return "No consistent oscillation pattern detected."
        
        pattern_3 = check_interval_consistency(oscillations_3)
        pattern_6 = check_interval_consistency(oscillations_6)
        pattern_9 = check_interval_consistency(oscillations_9)
        
        pattern_text = f"""
        Tesla 3: {pattern_3}
        
        Tesla 6: {pattern_6}
        
        Tesla 9: {pattern_9}
        """
        
        plt.text(0.1, 0.6, pattern_text, fontsize=10)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save figure if output path provided
    if output_path:
        plt.savefig(output_path)
        print(f"Visualization saved to: {output_path}")
    
    return fig

def main():
    """Main function to run the static pattern analysis."""
    # Path to the image
    image_path = "attached_assets/image_1744837460217.png"
    
    print("Starting DR9 static pattern analysis...")
    
    # Create a temporary directory for output
    temp_dir = tempfile.mkdtemp()
    print(f"Using temporary directory: {temp_dir}")
    
    # Basic analysis
    print("\n--- Basic Analysis ---")
    img, results = analyze_image(image_path)
    
    # Visualize results
    output_path = os.path.join(temp_dir, "basic_analysis.png")
    visualize_results(img, results, output_path)
    
    # Region comparison
    print("\n--- Region Comparison ---")
    img, region_results = analyze_static_regions(image_path)
    
    # Visualize region comparison
    region_output_path = os.path.join(temp_dir, "region_comparison.png")
    visualize_region_comparison(region_results, region_output_path)
    
    # Time series analysis
    print("\n--- Time Series Analysis ---")
    time_series_fig = analyze_and_visualize_simulated_time_steps(image_path, num_time_steps=9)
    
    # Save time series visualization
    time_series_output_path = os.path.join(temp_dir, "time_series.png")
    time_series_fig.savefig(time_series_output_path)
    print(f"Time series visualization saved to: {time_series_output_path}")
    
    print(f"\nAll analysis results saved to: {temp_dir}")
    print("You can examine the PNG files for visualizations.")
    
    print("\nAnalysis complete!")
    
    return {
        'basic_results': results,
        'region_results': region_results,
        'output_dir': temp_dir
    }

if __name__ == "__main__":
    main()