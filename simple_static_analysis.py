"""
Simplified static pattern analysis to test the theory.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_static_region(image_path):
    """Analyze a region of the static pattern."""
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    
    # Select center region for faster analysis
    h, w = gray.shape
    center_y, center_x = h // 2, w // 2
    region_size = 150  # Smaller region for quick analysis
    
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
    
    # Calculate Tesla balance
    total_tesla = tesla_3_ratio + tesla_6_ratio + tesla_9_ratio
    if total_tesla > 0:
        balance_3 = tesla_3_ratio / total_tesla
        balance_6 = tesla_6_ratio / total_tesla
        balance_9 = tesla_9_ratio / total_tesla
        tesla_balance = 1 - (3 * min(balance_3, balance_6, balance_9))
    else:
        tesla_balance = 1.0
    
    # Calculate entropy
    non_zero_probs = dr_distribution[dr_distribution > 0]
    entropy = -np.sum(non_zero_probs * np.log2(non_zero_probs))
    
    # Create a composite image showing Tesla nodes
    tesla_img = np.zeros((*digital_root_map.shape, 3), dtype=np.uint8)
    tesla_img[tesla_nodes_3] = [255, 0, 0]    # Red for 3
    tesla_img[tesla_nodes_6] = [0, 255, 0]    # Green for 6
    tesla_img[tesla_nodes_9] = [0, 0, 255]    # Blue for 9
    
    # Generate energy flow map based on Tesla nodes
    # Create resistance map (inverse of conductance)
    resistance = np.ones_like(digital_root_map, dtype=float) * 10.0  # Base resistance
    
    # Tesla nodes have lower resistance
    resistance[tesla_nodes_3] = 3.0
    resistance[tesla_nodes_6] = 2.0
    resistance[tesla_nodes_9] = 1.0  # Lowest resistance for 9
    
    # Return results
    results = {
        'region': region,
        'digital_root_map': digital_root_map,
        'tesla_node_ratio': tesla_node_ratio,
        'dr_distribution': dr_distribution,
        'tesla_3_ratio': tesla_3_ratio,
        'tesla_6_ratio': tesla_6_ratio,
        'tesla_9_ratio': tesla_9_ratio,
        'tesla_balance': tesla_balance,
        'entropy': entropy,
        'tesla_visualization': tesla_img,
        'resistance_map': resistance
    }
    
    return img_rgb, results

def visualize_results(img_rgb, region, results, save_path=None):
    """Create visualization of the analysis results."""
    # Create figure
    fig = plt.figure(figsize=(12, 10))
    fig.suptitle('DR9 Static Pattern Analysis', fontsize=16)
    
    # Original image with region highlighted
    plt.subplot(2, 3, 1)
    plt.imshow(img_rgb)
    h, w = img_rgb.shape[:2]
    center_y, center_x = h // 2, w // 2
    region_size = region.shape[0]
    
    # Draw rectangle around the analyzed region
    rect = plt.Rectangle(
        (center_x - region_size//2, center_y - region_size//2),
        region_size, region_size,
        edgecolor='yellow', linewidth=2, fill=False
    )
    plt.gca().add_patch(rect)
    plt.title('Original Image with Region')
    plt.axis('off')
    
    # Region
    plt.subplot(2, 3, 2)
    plt.imshow(region, cmap='gray')
    plt.title('Analyzed Region')
    plt.axis('off')
    
    # Digital root map
    plt.subplot(2, 3, 3)
    plt.imshow(results['digital_root_map'], cmap='viridis')
    plt.title('Digital Root Map')
    plt.colorbar(label='Digital Root')
    plt.axis('off')
    
    # Tesla visualization
    plt.subplot(2, 3, 4)
    plt.imshow(results['tesla_visualization'])
    plt.title('Tesla Nodes (3=Red, 6=Green, 9=Blue)')
    plt.axis('off')
    
    # Digital root distribution
    plt.subplot(2, 3, 5)
    bar_positions = np.arange(1, 10)
    plt.bar(bar_positions, results['dr_distribution'][1:10])
    plt.xlabel('Digital Root')
    plt.ylabel('Frequency')
    plt.title('Digital Root Distribution')
    plt.xticks(bar_positions)
    
    # Tesla distribution
    plt.subplot(2, 3, 6)
    tesla_values = [results['tesla_3_ratio'], results['tesla_6_ratio'], results['tesla_9_ratio']]
    tesla_labels = ['Tesla 3', 'Tesla 6', 'Tesla 9']
    plt.pie(tesla_values, labels=tesla_labels, colors=['red', 'green', 'blue'],
           autopct='%1.1f%%', startangle=90)
    plt.title('Tesla Number Distribution')
    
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
    
    # Save if requested
    if save_path:
        plt.savefig(save_path)
        print(f"Visualization saved to: {save_path}")
    
    plt.close(fig)
    
    return fig

def simulate_time_steps(image_path, num_steps=5):
    """Simulate time steps by applying small transformations."""
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Convert to RGB (from BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    
    # Select center region
    h, w = gray.shape
    center_y, center_x = h // 2, w // 2
    region_size = 150  # Smaller region for quick analysis
    
    # Results for each time step
    time_step_results = []
    
    for t in range(num_steps):
        print(f"Processing time step {t+1}/{num_steps}...")
        
        # Create a slightly transformed version of the region for each "time step"
        if t == 0:
            # Original region
            region = gray[center_y-region_size//2:center_y+region_size//2,
                         center_x-region_size//2:center_x+region_size//2]
        else:
            # Apply small transformations to simulate changes over time
            # Small random noise
            noise_level = 5.0
            noise = np.random.normal(0, noise_level, (region_size, region_size))
            
            # Get region with noise
            region = gray[center_y-region_size//2:center_y+region_size//2,
                         center_x-region_size//2:center_x+region_size//2].copy()
            
            # Add noise
            region = np.clip(region + noise, 0, 255).astype(np.uint8)
            
            # Small blur (increases with time steps to simulate evolution)
            if t > 1:
                kernel_size = 3
                region = cv2.GaussianBlur(region, (kernel_size, kernel_size), 0)
        
        # Analyze this region
        results = {}
        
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
        
        # Store results
        results = {
            'time_step': t,
            'region': region,
            'digital_root_map': digital_root_map,
            'tesla_node_ratio': tesla_node_ratio,
            'tesla_3_ratio': tesla_3_ratio,
            'tesla_6_ratio': tesla_6_ratio,
            'tesla_9_ratio': tesla_9_ratio,
            'dr_distribution': dr_distribution
        }
        
        time_step_results.append(results)
    
    return img_rgb, time_step_results

def analyze_time_series(time_step_results, save_path=None):
    """Analyze the time series data for patterns."""
    # Extract key metrics
    time_steps = [r['time_step'] for r in time_step_results]
    tesla_ratios = [r['tesla_node_ratio'] for r in time_step_results]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in time_step_results]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in time_step_results]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in time_step_results]
    
    # Create figure
    fig = plt.figure(figsize=(12, 6))
    fig.suptitle('Tesla Numbers Evolution Over Time Steps', fontsize=16)
    
    # Plot ratios
    plt.subplot(1, 2, 1)
    plt.plot(time_steps, tesla_ratios, 'ko-', label='Total Tesla')
    plt.plot(time_steps, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(time_steps, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(time_steps, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.xlabel('Time Step')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios')
    plt.legend()
    plt.grid(True)
    
    # Calculate changes between time steps
    if len(time_steps) > 1:
        changes_3 = [tesla_3_ratios[i+1] - tesla_3_ratios[i] for i in range(len(tesla_3_ratios)-1)]
        changes_6 = [tesla_6_ratios[i+1] - tesla_6_ratios[i] for i in range(len(tesla_6_ratios)-1)]
        changes_9 = [tesla_9_ratios[i+1] - tesla_9_ratios[i] for i in range(len(tesla_9_ratios)-1)]
        change_times = time_steps[:-1]
        
        plt.subplot(1, 2, 2)
        plt.plot(change_times, changes_3, 'ro-', label='Tesla 3')
        plt.plot(change_times, changes_6, 'go-', label='Tesla 6')
        plt.plot(change_times, changes_9, 'bo-', label='Tesla 9')
        plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        plt.xlabel('Time Step')
        plt.ylabel('Change in Ratio')
        plt.title('Tesla Ratio Changes')
        plt.legend()
        plt.grid(True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save if requested
    if save_path:
        plt.savefig(save_path)
        print(f"Time series visualization saved to: {save_path}")
    
    # Calculate oscillations (where change direction reverses)
    oscillations = {}
    if len(time_steps) > 2:
        # Find oscillation points (where derivative changes sign)
        def find_oscillations(changes):
            oscillations = []
            for i in range(len(changes)-1):
                if changes[i] * changes[i+1] < 0:  # Sign change
                    oscillations.append(i+1)
            return oscillations
        
        # Find oscillations for each Tesla number
        osc_3 = find_oscillations(changes_3) if len(changes_3) > 1 else []
        osc_6 = find_oscillations(changes_6) if len(changes_6) > 1 else []
        osc_9 = find_oscillations(changes_9) if len(changes_9) > 1 else []
        
        # Check for patterns
        def analyze_pattern(oscillations):
            if len(oscillations) < 2:
                return "Insufficient data"
            
            intervals = [oscillations[i+1] - oscillations[i] for i in range(len(oscillations)-1)]
            if not intervals:
                return "No intervals detected"
            
            avg_interval = sum(intervals) / len(intervals)
            variation = np.std(intervals) / avg_interval if avg_interval > 0 else float('inf')
            
            if variation < 0.2:  # Low variation = consistent pattern
                return f"Consistent pattern detected. Average interval: {avg_interval:.2f} steps"
            else:
                return f"No clear pattern. Variation: {variation:.2f}"
        
        oscillations = {
            'tesla_3': {'points': osc_3, 'pattern': analyze_pattern(osc_3)},
            'tesla_6': {'points': osc_6, 'pattern': analyze_pattern(osc_6)},
            'tesla_9': {'points': osc_9, 'pattern': analyze_pattern(osc_9)}
        }
    
    plt.close(fig)
    
    return fig, oscillations

if __name__ == "__main__":
    # Image path
    image_path = "attached_assets/image_1744837460217.png"
    
    print("Starting simplified DR9 static pattern analysis...")
    
    # Analyze single region
    print("\nAnalyzing center region of static pattern...")
    img_rgb, results = analyze_static_region(image_path)
    
    if results:
        # Display key metrics
        print(f"Tesla Node Ratio: {results['tesla_node_ratio']:.3f}")
        print(f"Tesla 3 Ratio: {results['tesla_3_ratio']:.3f}")
        print(f"Tesla 6 Ratio: {results['tesla_6_ratio']:.3f}")
        print(f"Tesla 9 Ratio: {results['tesla_9_ratio']:.3f}")
        print(f"Tesla Balance: {results['tesla_balance']:.3f}")
        print(f"Digital Root Entropy: {results['entropy']:.3f}")
        
        # Visualize results
        output_path = "static_analysis_results.png"
        visualize_results(img_rgb, results['region'], results, output_path)
    
    # Simulate time steps
    print("\nSimulating time steps...")
    img_rgb, time_series = simulate_time_steps(image_path, num_steps=5)
    
    if time_series:
        # Analyze time series
        output_path = "time_series_analysis.png"
        fig, oscillation_results = analyze_time_series(time_series, output_path)
        
        # Display oscillation results
        print("\nOscillation Analysis:")
        for tesla_num, data in oscillation_results.items():
            print(f"{tesla_num}: {data['pattern']}")
    
    print("\nAnalysis complete!")