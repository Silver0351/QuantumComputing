"""
Video Processor for Static Pattern Analysis

This module downloads YouTube videos and extracts frames to analyze
static patterns using our Digital Root 9 framework.
"""

import os
import time
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pytube import YouTube
import streamlit as st
import subprocess
import tempfile
import io
from PIL import Image

from static_pattern_analyzer import StaticPatternAnalyzer

class VideoProcessor:
    """Downloads and processes video frames for static pattern analysis."""
    
    def __init__(self):
        """Initialize the video processor."""
        self.temp_dir = tempfile.mkdtemp()
        self.video_path = None
        self.frames = None
        self.frame_timestamps = None
        self.analysis_results = {}
        
    def download_youtube_video(self, url, resolution="720p"):
        """
        Download YouTube video for analysis.
        
        Args:
            url: YouTube URL to download
            resolution: Video resolution to download
            
        Returns:
            Path to downloaded video file
        """
        try:
            st.info(f"Downloading YouTube video: {url}")
            
            # Create YouTube object
            yt = YouTube(url)
            
            # Get the video stream
            video_stream = yt.streams.filter(progressive=True, file_extension='mp4', res=resolution).first()
            
            if not video_stream:
                # Try a different resolution if requested one isn't available
                video_stream = yt.streams.filter(progressive=True, file_extension='mp4').first()
                
            if not video_stream:
                st.error("No suitable video stream found.")
                return None
                
            # Download the video to a temporary directory
            video_path = video_stream.download(output_path=self.temp_dir)
            self.video_path = video_path
            
            st.success(f"Video downloaded successfully: {yt.title}")
            
            return video_path
            
        except Exception as e:
            st.error(f"Error downloading video: {str(e)}")
            return None
    
    def extract_frames(self, video_path=None, sample_rate=1, max_frames=5):
        """
        Extract frames from the video at the specified sample rate.
        
        Args:
            video_path: Path to the video file (uses self.video_path if None)
            sample_rate: Frame sample rate in seconds
            max_frames: Maximum number of frames to extract
            
        Returns:
            List of extracted frames
        """
        if video_path is None:
            video_path = self.video_path
            
        if not video_path or not os.path.exists(video_path):
            st.error("Video file not found.")
            return None
            
        try:
            # Open the video file
            cap = cv2.VideoCapture(video_path)
            
            if not cap.isOpened():
                st.error("Error opening video file.")
                return None
                
            # Get video properties
            fps = cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = total_frames / fps
            
            st.info(f"Video properties: {fps:.2f} fps, {duration:.2f} seconds, {total_frames} frames")
            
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
            
            self.frames = frames
            self.frame_timestamps = frame_timestamps
            
            st.success(f"Extracted {len(frames)} frames from the video.")
            
            return frames
            
        except Exception as e:
            st.error(f"Error extracting frames: {str(e)}")
            return None
    
    def analyze_static_frames(self, frames=None, time_steps=9, downsample_factor=2):
        """
        Analyze extracted frames for static patterns.
        
        Args:
            frames: List of frames to analyze (uses self.frames if None)
            time_steps: Number of time steps for pattern analysis
            downsample_factor: Factor to downsample the frames
            
        Returns:
            Dictionary of analysis results for each frame
        """
        if frames is None:
            frames = self.frames
            
        if not frames:
            st.error("No frames to analyze.")
            return None
            
        analysis_results = {}
        
        for i, frame in enumerate(frames):
            timestamp = self.frame_timestamps[i] if self.frame_timestamps else i
            
            # Create a PIL Image from the frame
            pil_image = Image.fromarray(frame)
            
            # Create a BytesIO object to hold the image data
            img_byte_arr = io.BytesIO()
            pil_image.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)
            
            # Analyze the frame
            st.info(f"Analyzing frame at timestamp {timestamp:.2f}s")
            
            analyzer = StaticPatternAnalyzer(time_steps=time_steps)
            analyzer.load_image_from_bytes(img_byte_arr.getvalue())
            
            # Run the analysis
            frame_results = analyzer.run_full_analysis(downsample_factor=downsample_factor)
            
            if frame_results:
                # Create visualizations
                visualizations = analyzer.create_interactive_visualizations()
                
                # Store the results
                analysis_results[timestamp] = {
                    'frame': frame,
                    'results': frame_results,
                    'visualizations': visualizations,
                    'analyzer': analyzer
                }
        
        self.analysis_results = analysis_results
        return analysis_results
    
    def compare_frame_metrics(self):
        """
        Compare metrics across all analyzed frames.
        
        Returns:
            DataFrame of metrics for each frame
        """
        if not self.analysis_results:
            st.error("No analysis results available.")
            return None
            
        # Collect metrics from each frame
        metrics_data = []
        
        for timestamp, analysis in self.analysis_results.items():
            metrics = analysis['results']['pattern_metrics']
            
            # Add timestamp to metrics
            metrics_row = {'timestamp': timestamp}
            metrics_row.update(metrics)
            
            metrics_data.append(metrics_row)
            
        # Create DataFrame
        metrics_df = pd.DataFrame(metrics_data)
        
        return metrics_df
    
    def create_metrics_visualization(self, metrics_df=None):
        """
        Create visualizations comparing metrics across frames.
        
        Args:
            metrics_df: DataFrame of metrics (uses compare_frame_metrics() if None)
            
        Returns:
            Plotly figure object
        """
        if metrics_df is None:
            metrics_df = self.compare_frame_metrics()
            
        if metrics_df is None or len(metrics_df) == 0:
            return None
            
        # Select key metrics to visualize
        key_metrics = [
            'tesla_dominance',
            'tesla_balance',
            'digital_root_entropy',
            'tesla_ratio_mean',
            'tesla_3_mean',
            'tesla_6_mean',
            'tesla_9_mean'
        ]
        
        # Filter metrics that exist in the DataFrame
        available_metrics = [m for m in key_metrics if m in metrics_df.columns]
        
        # Create figure with subplots
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        
        fig = make_subplots(rows=len(available_metrics), cols=1,
                           subplot_titles=available_metrics,
                           shared_xaxes=True)
        
        for i, metric in enumerate(available_metrics):
            fig.add_trace(
                go.Scatter(
                    x=metrics_df['timestamp'],
                    y=metrics_df[metric],
                    mode='lines+markers',
                    name=metric
                ),
                row=i+1,
                col=1
            )
            
        fig.update_layout(
            title='Static Pattern Metrics Across Video Frames',
            height=200 * len(available_metrics),
            width=800,
            showlegend=False
        )
        
        return fig
    
    def analyze_energy_oscillation_patterns(self):
        """
        Analyze energy oscillation patterns across frames.
        
        Returns:
            Dictionary of oscillation analysis results
        """
        if not self.analysis_results:
            st.error("No analysis results available.")
            return None
            
        # Get Tesla node ratios across frames
        timestamps = []
        tesla_3_ratios = []
        tesla_6_ratios = []
        tesla_9_ratios = []
        
        for timestamp, analysis in sorted(self.analysis_results.items()):
            metrics = analysis['results']['pattern_metrics']
            
            timestamps.append(timestamp)
            tesla_3_ratios.append(metrics['tesla_3_mean'])
            tesla_6_ratios.append(metrics['tesla_6_mean'])
            tesla_9_ratios.append(metrics['tesla_9_mean'])
            
        # Calculate change rates and oscillation patterns
        def calculate_changes(values):
            return [values[i+1] - values[i] for i in range(len(values)-1)]
            
        def calculate_oscillations(changes):
            oscillations = []
            for i in range(len(changes)-1):
                # If the sign changes, it's an oscillation
                if changes[i] * changes[i+1] < 0:
                    oscillations.append(i+1)  # Index where oscillation occurs
            return oscillations
            
        changes_3 = calculate_changes(tesla_3_ratios)
        changes_6 = calculate_changes(tesla_6_ratios)
        changes_9 = calculate_changes(tesla_9_ratios)
        
        oscillations_3 = calculate_oscillations(changes_3)
        oscillations_6 = calculate_oscillations(changes_6)
        oscillations_9 = calculate_oscillations(changes_9)
        
        # Calculate oscillation frequencies
        if len(timestamps) > 1:
            duration = timestamps[-1] - timestamps[0]
            
            osc_freq_3 = len(oscillations_3) / duration if duration > 0 else 0
            osc_freq_6 = len(oscillations_6) / duration if duration > 0 else 0
            osc_freq_9 = len(oscillations_9) / duration if duration > 0 else 0
            
            # Calculate if there's a pattern in oscillations
            # We look for repeating intervals
            def find_repeating_intervals(oscill_points, threshold=0.1):
                if len(oscill_points) < 3:
                    return None
                    
                intervals = [oscill_points[i+1] - oscill_points[i] for i in range(len(oscill_points)-1)]
                avg_interval = sum(intervals) / len(intervals)
                
                # Check if intervals are consistent (within threshold)
                consistent = all(abs(interval - avg_interval) / avg_interval < threshold for interval in intervals)
                
                return {
                    'intervals': intervals,
                    'avg_interval': avg_interval,
                    'consistent': consistent
                }
            
            pattern_3 = find_repeating_intervals(oscillations_3)
            pattern_6 = find_repeating_intervals(oscillations_6)
            pattern_9 = find_repeating_intervals(oscillations_9)
            
            return {
                'timestamps': timestamps,
                'tesla_3_ratios': tesla_3_ratios,
                'tesla_6_ratios': tesla_6_ratios,
                'tesla_9_ratios': tesla_9_ratios,
                'changes_3': changes_3,
                'changes_6': changes_6,
                'changes_9': changes_9,
                'oscillations_3': oscillations_3,
                'oscillations_6': oscillations_6,
                'oscillations_9': oscillations_9,
                'oscillation_freq_3': osc_freq_3,
                'oscillation_freq_6': osc_freq_6,
                'oscillation_freq_9': osc_freq_9,
                'pattern_3': pattern_3,
                'pattern_6': pattern_6,
                'pattern_9': pattern_9
            }
        else:
            return None
    
    def visualize_oscillation_patterns(self, oscillation_analysis=None):
        """
        Create visualizations of oscillation patterns.
        
        Args:
            oscillation_analysis: Results from analyze_energy_oscillation_patterns()
            
        Returns:
            Plotly figure object
        """
        if oscillation_analysis is None:
            oscillation_analysis = self.analyze_energy_oscillation_patterns()
            
        if oscillation_analysis is None:
            return None
            
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        
        # Create figure
        fig = make_subplots(rows=3, cols=1,
                           subplot_titles=['Tesla 3 Oscillations', 'Tesla 6 Oscillations', 'Tesla 9 Oscillations'],
                           shared_xaxes=True)
        
        # Plot Tesla 3 ratios and oscillation points
        fig.add_trace(
            go.Scatter(
                x=oscillation_analysis['timestamps'],
                y=oscillation_analysis['tesla_3_ratios'],
                mode='lines+markers',
                name='Tesla 3 Ratio',
                line=dict(color='red')
            ),
            row=1, col=1
        )
        
        # Add oscillation points for Tesla 3
        for osc_idx in oscillation_analysis['oscillations_3']:
            timestamp = oscillation_analysis['timestamps'][osc_idx]
            ratio = oscillation_analysis['tesla_3_ratios'][osc_idx]
            
            fig.add_trace(
                go.Scatter(
                    x=[timestamp],
                    y=[ratio],
                    mode='markers',
                    marker=dict(size=12, color='red', symbol='star'),
                    name='Oscillation',
                    showlegend=False
                ),
                row=1, col=1
            )
        
        # Plot Tesla 6 ratios and oscillation points
        fig.add_trace(
            go.Scatter(
                x=oscillation_analysis['timestamps'],
                y=oscillation_analysis['tesla_6_ratios'],
                mode='lines+markers',
                name='Tesla 6 Ratio',
                line=dict(color='green')
            ),
            row=2, col=1
        )
        
        # Add oscillation points for Tesla 6
        for osc_idx in oscillation_analysis['oscillations_6']:
            timestamp = oscillation_analysis['timestamps'][osc_idx]
            ratio = oscillation_analysis['tesla_6_ratios'][osc_idx]
            
            fig.add_trace(
                go.Scatter(
                    x=[timestamp],
                    y=[ratio],
                    mode='markers',
                    marker=dict(size=12, color='green', symbol='star'),
                    name='Oscillation',
                    showlegend=False
                ),
                row=2, col=1
            )
        
        # Plot Tesla 9 ratios and oscillation points
        fig.add_trace(
            go.Scatter(
                x=oscillation_analysis['timestamps'],
                y=oscillation_analysis['tesla_9_ratios'],
                mode='lines+markers',
                name='Tesla 9 Ratio',
                line=dict(color='blue')
            ),
            row=3, col=1
        )
        
        # Add oscillation points for Tesla 9
        for osc_idx in oscillation_analysis['oscillations_9']:
            timestamp = oscillation_analysis['timestamps'][osc_idx]
            ratio = oscillation_analysis['tesla_9_ratios'][osc_idx]
            
            fig.add_trace(
                go.Scatter(
                    x=[timestamp],
                    y=[ratio],
                    mode='markers',
                    marker=dict(size=12, color='blue', symbol='star'),
                    name='Oscillation',
                    showlegend=False
                ),
                row=3, col=1
            )
        
        fig.update_layout(
            title='Energy Oscillation Patterns Across Video Frames',
            height=800,
            width=1000
        )
        
        return fig


def render_video_analyzer_tab():
    """Render the video analyzer tab in Streamlit."""
    st.title("Static Video Pattern Analyzer")
    
    st.markdown("""
    ## Energy Oscillation Pathways in Static Video Patterns
    
    This analyzer examines static patterns in videos for potential energy oscillation pathways
    and cycles using our Digital Root 9 mathematical framework.
    
    Upload a video or enter a YouTube URL to analyze static patterns across video frames.
    """)
    
    # Input method selection
    input_method = st.radio("Select input method:", ["YouTube URL", "Upload Video"])
    
    # Analysis parameters
    with st.expander("Analysis Settings"):
        sample_rate = st.slider("Frame Sample Rate (seconds)", 
                              min_value=0.5, max_value=5.0, value=1.0, step=0.5)
        max_frames = st.slider("Maximum Frames to Analyze", 
                              min_value=2, max_value=10, value=5)
        time_steps = st.slider("Time Steps for Pattern Analysis", 
                              min_value=3, max_value=12, value=9)
        downsample = st.slider("Downsample Factor", 
                              min_value=1, max_value=8, value=2)
        st.info("Higher values analyze more frames but take longer.")
    
    video_processor = VideoProcessor()
    video_path = None
    
    # YouTube URL input
    if input_method == "YouTube URL":
        youtube_url = st.text_input("Enter YouTube URL:")
        if youtube_url and st.button("Download and Analyze"):
            video_path = video_processor.download_youtube_video(youtube_url)
    
    # Video upload
    else:
        uploaded_file = st.file_uploader("Upload a video file", type=['mp4', 'avi', 'mov'])
        if uploaded_file is not None:
            # Save the uploaded file to a temporary location
            temp_file = os.path.join(video_processor.temp_dir, "uploaded_video.mp4")
            with open(temp_file, "wb") as f:
                f.write(uploaded_file.getbuffer())
            video_path = temp_file
            
            st.video(video_path, format="video/mp4")
    
    # Process the video if a path is available
    if video_path and os.path.exists(video_path):
        # Extract frames
        if st.button("Extract and Analyze Frames"):
            with st.spinner("Extracting frames from video..."):
                frames = video_processor.extract_frames(
                    video_path=video_path,
                    sample_rate=sample_rate,
                    max_frames=max_frames
                )
                
                if frames:
                    # Display extracted frames
                    st.subheader("Extracted Frames")
                    cols = st.columns(len(frames))
                    for i, (col, frame) in enumerate(zip(cols, frames)):
                        timestamp = video_processor.frame_timestamps[i]
                        col.image(frame, caption=f"Frame at {timestamp:.2f}s", use_container_width=True)
                    
                    # Analyze the frames
                    with st.spinner("Analyzing static patterns in frames..."):
                        analysis_results = video_processor.analyze_static_frames(
                            frames=frames,
                            time_steps=time_steps,
                            downsample_factor=downsample
                        )
                    
                    if analysis_results:
                        # Compare metrics across frames
                        st.subheader("Metric Comparison Across Frames")
                        metrics_df = video_processor.compare_frame_metrics()
                        st.dataframe(metrics_df)
                        
                        # Visualize metrics comparison
                        metrics_viz = video_processor.create_metrics_visualization(metrics_df)
                        if metrics_viz:
                            st.plotly_chart(metrics_viz, use_container_width=True)
                        
                        # Analyze energy oscillation patterns
                        st.subheader("Energy Oscillation Pattern Analysis")
                        oscillation_analysis = video_processor.analyze_energy_oscillation_patterns()
                        
                        if oscillation_analysis:
                            # Display oscillation frequencies
                            osc_freq_3 = oscillation_analysis['oscillation_freq_3']
                            osc_freq_6 = oscillation_analysis['oscillation_freq_6']
                            osc_freq_9 = oscillation_analysis['oscillation_freq_9']
                            
                            st.write(f"Tesla 3 Oscillation Frequency: {osc_freq_3:.2f} Hz")
                            st.write(f"Tesla 6 Oscillation Frequency: {osc_freq_6:.2f} Hz")
                            st.write(f"Tesla 9 Oscillation Frequency: {osc_freq_9:.2f} Hz")
                            
                            # Visualize oscillation patterns
                            osc_viz = video_processor.visualize_oscillation_patterns(oscillation_analysis)
                            if osc_viz:
                                st.plotly_chart(osc_viz, use_container_width=True)
                            
                            # Check for consistent patterns
                            pattern_3 = oscillation_analysis['pattern_3']
                            pattern_6 = oscillation_analysis['pattern_6']
                            pattern_9 = oscillation_analysis['pattern_9']
                            
                            st.subheader("Oscillation Pattern Analysis")
                            
                            if pattern_3 and pattern_3['consistent']:
                                st.success(f"**Consistent Tesla 3 Oscillation Pattern Detected**")
                                st.write(f"Average interval: {pattern_3['avg_interval']:.2f} frames")
                            
                            if pattern_6 and pattern_6['consistent']:
                                st.success(f"**Consistent Tesla 6 Oscillation Pattern Detected**")
                                st.write(f"Average interval: {pattern_6['avg_interval']:.2f} frames")
                            
                            if pattern_9 and pattern_9['consistent']:
                                st.success(f"**Consistent Tesla 9 Oscillation Pattern Detected**")
                                st.write(f"Average interval: {pattern_9['avg_interval']:.2f} frames")
                            
                            # No consistent patterns
                            if ((not pattern_3 or not pattern_3['consistent']) and
                                (not pattern_6 or not pattern_6['consistent']) and
                                (not pattern_9 or not pattern_9['consistent'])):
                                st.info("No consistent oscillation patterns detected in the static video.")
                        
                        # Display detailed analysis for each frame
                        st.subheader("Detailed Frame Analysis")
                        
                        for timestamp, analysis in sorted(analysis_results.items()):
                            with st.expander(f"Frame at {timestamp:.2f}s"):
                                results = analysis['results']
                                visualizations = analysis['visualizations']
                                
                                # Display Tesla node visualization
                                st.plotly_chart(visualizations['tesla_nodes'], use_container_width=True)
                                
                                # Basic metrics
                                st.write(f"Tesla Node Ratio: {results['tesla_node_ratio']:.3f}")
                                
                                # Pattern metrics
                                metrics = results['pattern_metrics']
                                st.write(f"Tesla Dominance: {metrics['tesla_dominance']:.3f}")
                                st.write(f"Tesla Balance: {metrics['tesla_balance']:.3f}")
                                st.write(f"Digital Root Entropy: {metrics['digital_root_entropy']:.3f}")
                                
                                # Show Tesla ratio visualization
                                st.plotly_chart(visualizations['time_step_ratios'], use_container_width=True)
                        
                        # Overall conclusion
                        st.subheader("Analysis Conclusion")
                        
                        # Calculate average metrics across frames
                        avg_tesla_dominance = metrics_df['tesla_dominance'].mean()
                        avg_tesla_balance = metrics_df['tesla_balance'].mean()
                        avg_dr_entropy = metrics_df['digital_root_entropy'].mean()
                        
                        # Check for oscillation consistency
                        has_consistent_pattern = (
                            (pattern_3 and pattern_3['consistent']) or
                            (pattern_6 and pattern_6['consistent']) or
                            (pattern_9 and pattern_9['consistent'])
                        )
                        
                        # Generate conclusion
                        if avg_tesla_dominance > 0.4 and has_consistent_pattern:
                            st.success("""
                            **High-Quality Energy Oscillation Pattern Detected**
                            
                            This static video pattern shows consistent energy oscillation with high Tesla number alignment.
                            It displays coherent temporal patterns that would be excellent for our DR9 mathematical framework.
                            """)
                        elif avg_tesla_dominance > 0.3 or has_consistent_pattern:
                            st.success("""
                            **Moderate Energy Oscillation Pattern Detected**
                            
                            This static video pattern shows some consistent energy oscillation properties.
                            It has moderate Tesla number alignment and could be suitable for our framework.
                            """)
                        else:
                            st.info("""
                            **Limited Energy Oscillation Pattern**
                            
                            This static video pattern shows limited energy oscillation properties.
                            While it contains some Tesla nodes, the temporal patterns are not strongly consistent.
                            """)
                        
                        # Additional notes
                        st.info("""
                        **Note**: This analysis examines the pattern's potential for forming energy oscillation pathways
                        using our Digital Root 9 mathematical framework across video frames. High scores and consistent
                        oscillation patterns indicate that the static could serve as an effective medium for energy
                        transfer or information encoding in our toroidal logic system.
                        """)


if __name__ == "__main__":
    # This code will run if you run this file directly
    st.set_page_config(page_title="Static Video Pattern Analyzer", layout="wide")
    render_video_analyzer_tab()