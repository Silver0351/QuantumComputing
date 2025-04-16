"""
Extended time series analysis of static pattern with more time steps.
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

def simulate_extended_time_steps(image_path, num_steps=12):
    """Simulate more time steps to detect oscillation patterns."""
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
            
            # 1. Get base region
            region = gray[center_y-region_size//2:center_y+region_size//2,
                         center_x-region_size//2:center_x+region_size//2].copy()
            
            # 2. Add noise with intensity modulated by time
            # Use sine wave to create oscillating noise pattern
            noise_amplitude = 5.0 + 2.0 * np.sin(t * np.pi / 3)  # Oscillating noise amplitude
            noise = np.random.normal(0, noise_amplitude, (region_size, region_size))
            region = np.clip(region + noise, 0, 255).astype(np.uint8)
            
            # 3. Apply subtle transformation based on time
            # Alternate between blur and sharpen to create oscillating effect
            if t % 3 == 1:
                # Apply small blur
                kernel_size = 3
                region = cv2.GaussianBlur(region, (kernel_size, kernel_size), 0)
            elif t % 3 == 2:
                # Apply slight sharpening
                blurred = cv2.GaussianBlur(region, (3, 3), 0)
                region = cv2.addWeighted(region, 1.5, blurred, -0.5, 0)
                region = np.clip(region, 0, 255).astype(np.uint8)
                
            # 4. Subtle contrast adjustment with oscillating pattern
            contrast_factor = 1.0 + 0.1 * np.sin(t * np.pi / 2)
            region = np.clip((region.astype(float) - 128) * contrast_factor + 128, 0, 255).astype(np.uint8)
        
        # Store the region image for visualization
        region_img = region.copy()
        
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
        
        # Calculate entropy
        non_zero_probs = dr_distribution[dr_distribution > 0]
        entropy = -np.sum(non_zero_probs * np.log2(non_zero_probs))
        
        # Create a composite image showing Tesla nodes
        tesla_img = np.zeros((*digital_root_map.shape, 3), dtype=np.uint8)
        tesla_img[tesla_nodes_3] = [255, 0, 0]    # Red for 3
        tesla_img[tesla_nodes_6] = [0, 255, 0]    # Green for 6
        tesla_img[tesla_nodes_9] = [0, 0, 255]    # Blue for 9
        
        # Store results
        results = {
            'time_step': t,
            'region': region_img,
            'digital_root_map': digital_root_map,
            'tesla_node_ratio': tesla_node_ratio,
            'tesla_3_ratio': tesla_3_ratio,
            'tesla_6_ratio': tesla_6_ratio,
            'tesla_9_ratio': tesla_9_ratio,
            'dr_distribution': dr_distribution,
            'entropy': entropy,
            'tesla_visualization': tesla_img
        }
        
        time_step_results.append(results)
    
    return img_rgb, time_step_results

def analyze_extended_time_series(time_step_results, save_path=None):
    """Analyze the extended time series data for patterns."""
    # Extract key metrics
    time_steps = [r['time_step'] for r in time_step_results]
    tesla_ratios = [r['tesla_node_ratio'] for r in time_step_results]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in time_step_results]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in time_step_results]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in time_step_results]
    entropies = [r['entropy'] for r in time_step_results]
    
    # Create figure
    fig = plt.figure(figsize=(14, 12))
    fig.suptitle('Extended Tesla Numbers Evolution Analysis', fontsize=16)
    
    # Plot Tesla ratios
    plt.subplot(3, 2, 1)
    plt.plot(time_steps, tesla_ratios, 'ko-', label='Total Tesla')
    plt.plot(time_steps, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(time_steps, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(time_steps, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.xlabel('Time Step')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios')
    plt.legend()
    plt.grid(True)
    
    # Plot entropy
    plt.subplot(3, 2, 2)
    plt.plot(time_steps, entropies, 'mo-')
    plt.xlabel('Time Step')
    plt.ylabel('Entropy')
    plt.title('Digital Root Entropy')
    plt.grid(True)
    
    # Calculate changes between time steps
    if len(time_steps) > 1:
        changes_3 = [tesla_3_ratios[i+1] - tesla_3_ratios[i] for i in range(len(tesla_3_ratios)-1)]
        changes_6 = [tesla_6_ratios[i+1] - tesla_6_ratios[i] for i in range(len(tesla_6_ratios)-1)]
        changes_9 = [tesla_9_ratios[i+1] - tesla_9_ratios[i] for i in range(len(tesla_9_ratios)-1)]
        change_times = time_steps[:-1]
        
        plt.subplot(3, 2, 3)
        plt.plot(change_times, changes_3, 'ro-', label='Tesla 3')
        plt.plot(change_times, changes_6, 'go-', label='Tesla 6')
        plt.plot(change_times, changes_9, 'bo-', label='Tesla 9')
        plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        plt.xlabel('Time Step')
        plt.ylabel('Change in Ratio')
        plt.title('Tesla Ratio Changes')
        plt.legend()
        plt.grid(True)
        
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
        
        # Plot oscillations
        plt.subplot(3, 2, 4)
        plt.plot(time_steps, tesla_3_ratios, 'ro-', alpha=0.5)
        for osc in osc_3:
            plt.axvline(x=time_steps[osc], color='r', linestyle='--', alpha=0.5)
        plt.plot(time_steps, tesla_6_ratios, 'go-', alpha=0.5)
        for osc in osc_6:
            plt.axvline(x=time_steps[osc], color='g', linestyle='--', alpha=0.5)
        plt.plot(time_steps, tesla_9_ratios, 'bo-', alpha=0.5)
        for osc in osc_9:
            plt.axvline(x=time_steps[osc], color='b', linestyle='--', alpha=0.5)
        plt.xlabel('Time Step')
        plt.ylabel('Ratio')
        plt.title('Oscillation Points (vertical lines)')
        plt.grid(True)
        
        # Histogram of oscillation intervals
        plt.subplot(3, 2, 5)
        
        # Calculate intervals between oscillations
        intervals_3 = [osc_3[i+1] - osc_3[i] for i in range(len(osc_3)-1)] if len(osc_3) > 1 else []
        intervals_6 = [osc_6[i+1] - osc_6[i] for i in range(len(osc_6)-1)] if len(osc_6) > 1 else []
        intervals_9 = [osc_9[i+1] - osc_9[i] for i in range(len(osc_9)-1)] if len(osc_9) > 1 else []
        
        # Plot histograms (if we have intervals)
        if intervals_3 or intervals_6 or intervals_9:
            bins = np.arange(0.5, 6.5, 1)  # 1-6 time steps
            
            if intervals_3:
                plt.hist(intervals_3, bins=bins, alpha=0.5, color='red', label='Tesla 3')
            if intervals_6:
                plt.hist(intervals_6, bins=bins, alpha=0.5, color='green', label='Tesla 6')
            if intervals_9:
                plt.hist(intervals_9, bins=bins, alpha=0.5, color='blue', label='Tesla 9')
                
            plt.xlabel('Interval Length (time steps)')
            plt.ylabel('Frequency')
            plt.title('Oscillation Interval Distribution')
            plt.legend()
            plt.grid(True)
        else:
            plt.text(0.5, 0.5, "Insufficient oscillation data", 
                     ha='center', va='center', transform=plt.gca().transAxes)
        
        # Spectral analysis
        plt.subplot(3, 2, 6)
        
        if len(time_steps) >= 4:  # Need minimum length for FFT
            # Detrend the data (remove DC component)
            detrended_3 = tesla_3_ratios - np.mean(tesla_3_ratios)
            detrended_6 = tesla_6_ratios - np.mean(tesla_6_ratios)
            detrended_9 = tesla_9_ratios - np.mean(tesla_9_ratios)
            
            # Compute FFT
            fft_3 = np.abs(np.fft.rfft(detrended_3))
            fft_6 = np.abs(np.fft.rfft(detrended_6))
            fft_9 = np.abs(np.fft.rfft(detrended_9))
            
            # Frequencies
            freqs = np.fft.rfftfreq(len(time_steps))
            
            # Plot power spectrum
            plt.plot(freqs, fft_3, 'r-', label='Tesla 3')
            plt.plot(freqs, fft_6, 'g-', label='Tesla 6')
            plt.plot(freqs, fft_9, 'b-', label='Tesla 9')
            plt.xlabel('Frequency')
            plt.ylabel('Amplitude')
            plt.title('Spectral Analysis')
            plt.legend()
            plt.grid(True)
        else:
            plt.text(0.5, 0.5, "Insufficient data for spectral analysis", 
                     ha='center', va='center', transform=plt.gca().transAxes)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save if requested
    if save_path:
        plt.savefig(save_path)
        print(f"Extended time series visualization saved to: {save_path}")
    
    # Check for patterns and analyze
    oscillation_analysis = {}
    if len(time_steps) > 2:
        # Analyze patterns for each Tesla number
        def analyze_pattern(oscillations, label):
            if len(oscillations) < 2:
                return f"{label}: Insufficient oscillation points to detect pattern"
            
            intervals = [oscillations[i+1] - oscillations[i] for i in range(len(oscillations)-1)]
            if not intervals:
                return f"{label}: No intervals detected"
            
            avg_interval = sum(intervals) / len(intervals)
            variation = np.std(intervals) / avg_interval if avg_interval > 0 else float('inf')
            
            frequency = 1.0 / avg_interval if avg_interval > 0 else 0
            
            if variation < 0.2:  # Low variation = consistent pattern
                return f"{label}: Consistent oscillation pattern detected! Average interval: {avg_interval:.2f} steps, Frequency: {frequency:.3f} cycles/step, Variation: {variation:.3f}"
            else:
                return f"{label}: No clear regular pattern. Average interval: {avg_interval:.2f} steps, Variation: {variation:.3f}"
        
        # Create analysis for each Tesla number
        pattern_analysis = [
            analyze_pattern(osc_3, "Tesla 3"),
            analyze_pattern(osc_6, "Tesla 6"),
            analyze_pattern(osc_9, "Tesla 9")
        ]
        
        # Check if there's a relationship between oscillations
        def analyze_relationships(osc_3, osc_6, osc_9):
            results = []
            
            # Check if oscillations of different Tesla numbers tend to coincide or alternate
            if osc_3 and osc_6:
                # Find minimum distances between oscillation points
                min_distances = []
                for p3 in osc_3:
                    distances = [abs(p3 - p6) for p6 in osc_6]
                    min_distances.append(min(distances))
                
                avg_min_distance = sum(min_distances) / len(min_distances) if min_distances else float('inf')
                
                if avg_min_distance < 1.1:  # Very close to each other
                    results.append("Tesla 3 and 6 oscillations tend to coincide (appear at similar time steps)")
                elif 1.1 <= avg_min_distance <= 2.0:
                    results.append("Tesla 3 and 6 oscillations tend to alternate (appear at different time steps)")
                else:
                    results.append("No clear relationship between Tesla 3 and 6 oscillations")
            
            # Check if there's a pattern in the sequence of oscillations
            all_oscillations = [(p, 3) for p in osc_3] + [(p, 6) for p in osc_6] + [(p, 9) for p in osc_9]
            all_oscillations.sort()
            
            if len(all_oscillations) >= 3:
                # Look at the sequence of Tesla numbers
                sequence = [o[1] for o in all_oscillations]
                
                # Look for patterns like 3-6-9, 3-6-9, etc.
                if sequence[:3] == [3, 6, 9] and len(set(sequence[::3])) == 1 and len(set(sequence[1::3])) == 1 and len(set(sequence[2::3])) == 1:
                    results.append("Found 3-6-9 repeating pattern in oscillation sequence!")
                # Look for patterns like 3-6-9-6-3, 3-6-9-6-3, etc.
                elif len(sequence) >= 5 and sequence[:5] == [3, 6, 9, 6, 3]:
                    results.append("Found 3-6-9-6-3 mirror pattern in oscillation sequence!")
                # Look for any repeating sub-pattern
                else:
                    # Check for repeating patterns of length 2 or 3
                    for pattern_length in [2, 3]:
                        if len(sequence) >= pattern_length * 2:
                            has_pattern = True
                            pattern = sequence[:pattern_length]
                            
                            for i in range(pattern_length, len(sequence), pattern_length):
                                if i + pattern_length > len(sequence):
                                    break
                                
                                if sequence[i:i+pattern_length] != pattern:
                                    has_pattern = False
                                    break
                            
                            if has_pattern:
                                results.append(f"Found repeating pattern: {pattern} in oscillation sequence!")
                                break
            
            return results
        
        relationship_analysis = analyze_relationships(osc_3, osc_6, osc_9)
        
        oscillation_analysis = {
            'tesla_3': {'points': osc_3, 'intervals': intervals_3 if len(osc_3) > 1 else []},
            'tesla_6': {'points': osc_6, 'intervals': intervals_6 if len(osc_6) > 1 else []},
            'tesla_9': {'points': osc_9, 'intervals': intervals_9 if len(osc_9) > 1 else []},
            'pattern_analysis': pattern_analysis,
            'relationship_analysis': relationship_analysis
        }
    
    return fig, oscillation_analysis

def visualize_time_series_frames(time_step_results, save_path=None):
    """Create a visualization showing the static pattern and Tesla nodes at each time step."""
    num_steps = len(time_step_results)
    
    # Create figure
    fig = plt.figure(figsize=(15, 3 * ((num_steps + 3) // 4)))
    fig.suptitle('Static Pattern Evolution Over Time', fontsize=16)
    
    # Set up subplots - 4 columns, enough rows for all time steps
    rows = (num_steps + 3) // 4
    
    for i, results in enumerate(time_step_results):
        # Static pattern
        plt.subplot(rows, 4, i+1)
        plt.imshow(results['region'], cmap='gray')
        plt.title(f"t={results['time_step']}: Tesla Ratio={results['tesla_node_ratio']:.3f}")
        plt.axis('off')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save if requested
    if save_path:
        plt.savefig(save_path)
        print(f"Time series frames visualization saved to: {save_path}")
    
    return fig

def visualize_tesla_nodes_evolution(time_step_results, save_path=None):
    """Create a visualization showing the Tesla nodes evolution at each time step."""
    num_steps = len(time_step_results)
    
    # Create figure
    fig = plt.figure(figsize=(15, 3 * ((num_steps + 3) // 4)))
    fig.suptitle('Tesla Nodes Evolution Over Time', fontsize=16)
    
    # Set up subplots - 4 columns, enough rows for all time steps
    rows = (num_steps + 3) // 4
    
    for i, results in enumerate(time_step_results):
        # Tesla node visualization
        plt.subplot(rows, 4, i+1)
        plt.imshow(results['tesla_visualization'])
        plt.title(f"t={results['time_step']}: 3={results['tesla_3_ratio']:.2f}, 6={results['tesla_6_ratio']:.2f}, 9={results['tesla_9_ratio']:.2f}")
        plt.axis('off')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save if requested
    if save_path:
        plt.savefig(save_path)
        print(f"Tesla nodes evolution visualization saved to: {save_path}")
    
    return fig

if __name__ == "__main__":
    # Image path
    image_path = "attached_assets/image_1744837460217.png"
    
    print("Starting extended DR9 static pattern time analysis...")
    
    # Simulate extended time steps
    print("\nSimulating extended time steps...")
    img_rgb, time_series = simulate_extended_time_steps(image_path, num_steps=12)
    
    if time_series:
        # Visualize frames
        frames_output_path = "time_series_frames.png"
        visualize_time_series_frames(time_series, frames_output_path)
        
        # Visualize Tesla nodes evolution
        tesla_output_path = "tesla_nodes_evolution.png"
        visualize_tesla_nodes_evolution(time_series, tesla_output_path)
        
        # Analyze time series
        output_path = "extended_time_analysis.png"
        fig, oscillation_results = analyze_extended_time_series(time_series, output_path)
        
        # Display oscillation results
        print("\nOscillation Pattern Analysis:")
        for pattern in oscillation_results.get('pattern_analysis', []):
            print(pattern)
        
        print("\nRelationship Analysis:")
        for relationship in oscillation_results.get('relationship_analysis', []):
            print(relationship)
    
    print("\nAnalysis complete!")