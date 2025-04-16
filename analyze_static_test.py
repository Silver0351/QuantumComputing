"""
Temporary script to analyze TV static patterns from YouTube.
This script doesn't modify the main application but extracts 
frames for our theoretical analysis.
"""

import os
import tempfile
import cv2
import numpy as np
import matplotlib.pyplot as plt
from pytube import YouTube
import time

# Create a temporary directory
temp_dir = tempfile.mkdtemp()
print(f"Using temporary directory: {temp_dir}")

# URL to the TV static video
video_url = "https://youtu.be/Mq3gSUn6aBY?si=VEsUZhImnjHKWAq1"

def download_youtube_video(url, output_path):
    """Download YouTube video for analysis."""
    try:
        print(f"Downloading YouTube video: {url}")
        
        # Create YouTube object
        yt = YouTube(url)
        
        # Get the video stream
        video_stream = yt.streams.filter(progressive=True, file_extension='mp4').first()
        
        if not video_stream:
            print("No suitable video stream found.")
            return None
            
        # Download the video
        video_path = video_stream.download(output_path=output_path)
        
        print(f"Video downloaded successfully: {yt.title}")
        return video_path
        
    except Exception as e:
        print(f"Error downloading video: {str(e)}")
        return None

def extract_frames(video_path, sample_rate=1, max_frames=5):
    """Extract frames from the video at the specified sample rate."""
    if not os.path.exists(video_path):
        print("Video file not found.")
        return None
        
    try:
        # Open the video file
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print("Error opening video file.")
            return None
            
        # Get video properties
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        
        print(f"Video properties: {fps:.2f} fps, {duration:.2f} seconds, {total_frames} frames")
        
        # Calculate frame indices to extract
        sample_frame_interval = int(fps * sample_rate)
        if sample_frame_interval < 1:
            sample_frame_interval = 1
            
        # Ensure we don't extract too many frames
        frame_indices = list(range(0, total_frames, sample_frame_interval))
        if len(frame_indices) > max_frames:
            # Select evenly distributed frames
            frame_indices = [frame_indices[i] for i in 
                            np.linspace(0, len(frame_indices)-1, max_frames, dtype=int)]
            
        # Extract the frames
        frames = []
        frame_timestamps = []
        
        for frame_idx in frame_indices:
            # Set the position
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            
            # Read the frame
            ret, frame = cap.read()
            
            if ret:
                # Convert from BGR to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(frame_rgb)
                
                # Calculate timestamp
                timestamp = frame_idx / fps
                frame_timestamps.append(timestamp)
        
        # Release the video
        cap.release()
        
        print(f"Extracted {len(frames)} frames from the video.")
        
        return frames, frame_timestamps
        
    except Exception as e:
        print(f"Error extracting frames: {str(e)}")
        return None, None

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_frame(frame):
    """Analyze a frame for DR9 patterns."""
    # Convert to grayscale
    if len(frame.shape) == 3:
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    else:
        gray = frame
        
    # Normalize pixel values to 0-255 range
    if gray.max() > 1.0:
        normalized = gray
    else:
        normalized = (gray * 255).astype(np.uint8)
        
    # Map to digital roots (1-9)
    digital_root_map = np.zeros_like(normalized)
    for i in range(normalized.shape[0]):
        for j in range(normalized.shape[1]):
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
        'tesla_visualization': tesla_img
    }
    
    return results

def visualize_results(frame, results, title=None):
    """Create visualizations of the analysis results."""
    # Create a figure
    fig = plt.figure(figsize=(14, 10))
    
    if title:
        fig.suptitle(title, fontsize=16)
    
    # Original frame
    plt.subplot(2, 2, 1)
    plt.imshow(frame, cmap='gray')
    plt.title('Original Frame')
    plt.axis('off')
    
    # Digital root map
    plt.subplot(2, 2, 2)
    plt.imshow(results['digital_root_map'], cmap='viridis')
    plt.title('Digital Root Map')
    plt.colorbar(label='Digital Root')
    plt.axis('off')
    
    # Tesla nodes visualization
    plt.subplot(2, 2, 3)
    plt.imshow(results['tesla_visualization'])
    plt.title('Tesla Nodes (3=Red, 6=Green, 9=Blue)')
    plt.axis('off')
    
    # Digital root distribution
    plt.subplot(2, 2, 4)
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
    return fig

def compare_time_steps(results_series, timestamps):
    """Compare metrics across multiple time steps."""
    # Extract metrics over time
    tesla_ratios = [r['tesla_node_ratio'] for r in results_series]
    tesla_3_ratios = [r['tesla_3_ratio'] for r in results_series]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in results_series]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in results_series]
    entropies = [r['entropy'] for r in results_series]
    balances = [r['tesla_balance'] for r in results_series]
    
    # Create a figure
    fig = plt.figure(figsize=(14, 10))
    fig.suptitle('DR9 Pattern Evolution Over Time', fontsize=16)
    
    # Tesla ratios
    plt.subplot(2, 2, 1)
    plt.plot(timestamps, tesla_ratios, 'o-', label='Total Tesla')
    plt.plot(timestamps, tesla_3_ratios, 'ro-', label='Tesla 3')
    plt.plot(timestamps, tesla_6_ratios, 'go-', label='Tesla 6')
    plt.plot(timestamps, tesla_9_ratios, 'bo-', label='Tesla 9')
    plt.xlabel('Time (s)')
    plt.ylabel('Ratio')
    plt.title('Tesla Node Ratios Over Time')
    plt.legend()
    plt.grid(True)
    
    # Entropy
    plt.subplot(2, 2, 2)
    plt.plot(timestamps, entropies, 'o-')
    plt.xlabel('Time (s)')
    plt.ylabel('Entropy')
    plt.title('Digital Root Entropy Over Time')
    plt.grid(True)
    
    # Tesla balance
    plt.subplot(2, 2, 3)
    plt.plot(timestamps, balances, 'o-')
    plt.xlabel('Time (s)')
    plt.ylabel('Balance (0=perfect)')
    plt.title('Tesla Balance Over Time')
    plt.grid(True)
    
    # Calculate changes between consecutive time steps
    if len(timestamps) > 1:
        changes_3 = [tesla_3_ratios[i+1] - tesla_3_ratios[i] for i in range(len(tesla_3_ratios)-1)]
        changes_6 = [tesla_6_ratios[i+1] - tesla_6_ratios[i] for i in range(len(tesla_6_ratios)-1)]
        changes_9 = [tesla_9_ratios[i+1] - tesla_9_ratios[i] for i in range(len(tesla_9_ratios)-1)]
        change_times = [(timestamps[i] + timestamps[i+1])/2 for i in range(len(timestamps)-1)]
        
        plt.subplot(2, 2, 4)
        plt.plot(change_times, changes_3, 'ro-', label='Tesla 3')
        plt.plot(change_times, changes_6, 'go-', label='Tesla 6')
        plt.plot(change_times, changes_9, 'bo-', label='Tesla 9')
        plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        plt.xlabel('Time (s)')
        plt.ylabel('Change in Ratio')
        plt.title('Tesla Number Changes Between Frames')
        plt.legend()
        plt.grid(True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    return fig

def analyze_oscillation_patterns(results_series, timestamps):
    """Analyze oscillation patterns in the time series."""
    # Extract metrics over time
    tesla_3_ratios = [r['tesla_3_ratio'] for r in results_series]
    tesla_6_ratios = [r['tesla_6_ratio'] for r in results_series]
    tesla_9_ratios = [r['tesla_9_ratio'] for r in results_series]
    
    # Calculate changes between consecutive time steps
    if len(timestamps) > 1:
        changes_3 = [tesla_3_ratios[i+1] - tesla_3_ratios[i] for i in range(len(tesla_3_ratios)-1)]
        changes_6 = [tesla_6_ratios[i+1] - tesla_6_ratios[i] for i in range(len(tesla_6_ratios)-1)]
        changes_9 = [tesla_9_ratios[i+1] - tesla_9_ratios[i] for i in range(len(tesla_9_ratios)-1)]
        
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
        
        # Calculate oscillation frequency
        duration = timestamps[-1] - timestamps[0]
        
        if duration > 0:
            freq_3 = len(oscillations_3) / duration if oscillations_3 else 0
            freq_6 = len(oscillations_6) / duration if oscillations_6 else 0
            freq_9 = len(oscillations_9) / duration if oscillations_9 else 0
            
            # Check for pattern consistency
            def check_interval_consistency(oscillations, timestamps, threshold=0.2):
                if len(oscillations) < 2:
                    return None, 0
                
                intervals = []
                for i in range(len(oscillations)-1):
                    idx1 = oscillations[i]
                    idx2 = oscillations[i+1]
                    interval = timestamps[idx2] - timestamps[idx1]
                    intervals.append(interval)
                
                avg_interval = sum(intervals) / len(intervals)
                
                # Check if intervals are consistent
                is_consistent = all(abs(i - avg_interval) / avg_interval < threshold for i in intervals)
                
                return is_consistent, avg_interval
            
            consistent_3, interval_3 = check_interval_consistency(oscillations_3, timestamps)
            consistent_6, interval_6 = check_interval_consistency(oscillations_6, timestamps)
            consistent_9, interval_9 = check_interval_consistency(oscillations_9, timestamps)
            
            return {
                'oscillations_3': oscillations_3,
                'oscillations_6': oscillations_6,
                'oscillations_9': oscillations_9,
                'frequency_3': freq_3,
                'frequency_6': freq_6,
                'frequency_9': freq_9,
                'consistent_3': consistent_3,
                'consistent_6': consistent_6,
                'consistent_9': consistent_9,
                'interval_3': interval_3,
                'interval_6': interval_6,
                'interval_9': interval_9
            }
    
    return None

# Main execution
if __name__ == "__main__":
    print("Starting TV static pattern analysis...")
    
    # Download the video
    video_path = download_youtube_video(video_url, temp_dir)
    
    if video_path and os.path.exists(video_path):
        # Extract frames
        frames, timestamps = extract_frames(video_path, sample_rate=0.5, max_frames=10)
        
        if frames and timestamps:
            # Analyze each frame
            results_series = []
            
            print("\n--- Frame Analysis Results ---")
            for i, (frame, timestamp) in enumerate(zip(frames, timestamps)):
                print(f"\nAnalyzing frame {i+1} at {timestamp:.2f}s...")
                
                # Crop a portion of the frame to focus on
                h, w = frame.shape[:2]
                cropped_frame = frame[h//4:3*h//4, w//4:3*w//4]
                
                # Analyze the cropped frame
                results = analyze_frame(cropped_frame)
                results_series.append(results)
                
                # Print key metrics
                print(f"Tesla Node Ratio: {results['tesla_node_ratio']:.3f}")
                print(f"Tesla 3:6:9 Ratios: {results['tesla_3_ratio']:.3f} : {results['tesla_6_ratio']:.3f} : {results['tesla_9_ratio']:.3f}")
                print(f"Tesla Balance: {results['tesla_balance']:.3f}")
                print(f"Digital Root Entropy: {results['entropy']:.3f}")
                
                # Generate visualization
                fig = visualize_results(cropped_frame, results, f"Frame at {timestamp:.2f}s")
                
                # Save the visualization
                output_path = os.path.join(temp_dir, f"frame_{i+1}_analysis.png")
                fig.savefig(output_path)
                print(f"Saved visualization to: {output_path}")
                plt.close(fig)
            
            # Compare time steps
            if len(results_series) > 1:
                print("\n--- Time Step Comparison ---")
                comparison_fig = compare_time_steps(results_series, timestamps)
                comparison_path = os.path.join(temp_dir, "time_step_comparison.png")
                comparison_fig.savefig(comparison_path)
                print(f"Saved time step comparison to: {comparison_path}")
                plt.close(comparison_fig)
                
                # Analyze oscillation patterns
                oscillation_results = analyze_oscillation_patterns(results_series, timestamps)
                
                if oscillation_results:
                    print("\n--- Oscillation Pattern Analysis ---")
                    print(f"Tesla 3 Oscillations: {len(oscillation_results['oscillations_3'])}")
                    print(f"Tesla 6 Oscillations: {len(oscillation_results['oscillations_6'])}")
                    print(f"Tesla 9 Oscillations: {len(oscillation_results['oscillations_9'])}")
                    
                    print(f"Tesla 3 Oscillation Frequency: {oscillation_results['frequency_3']:.2f} Hz")
                    print(f"Tesla 6 Oscillation Frequency: {oscillation_results['frequency_6']:.2f} Hz")
                    print(f"Tesla 9 Oscillation Frequency: {oscillation_results['frequency_9']:.2f} Hz")
                    
                    if oscillation_results['consistent_3']:
                        print(f"Consistent Tesla 3 oscillation pattern detected! Interval: {oscillation_results['interval_3']:.2f}s")
                    
                    if oscillation_results['consistent_6']:
                        print(f"Consistent Tesla 6 oscillation pattern detected! Interval: {oscillation_results['interval_6']:.2f}s")
                    
                    if oscillation_results['consistent_9']:
                        print(f"Consistent Tesla 9 oscillation pattern detected! Interval: {oscillation_results['interval_9']:.2f}s")
            
            print(f"\nAll analysis results saved to: {temp_dir}")
            print("You can examine the PNG files for visualizations.")
    
    print("\nAnalysis complete!")