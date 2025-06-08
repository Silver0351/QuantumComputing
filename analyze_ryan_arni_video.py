"""
Video Analysis Script for Ryan Arni's Video
Analyzing visual effects and patterns for cymatic training framework integration
"""

import os
import tempfile
import cv2
import numpy as np
import matplotlib.pyplot as plt
from pytube import YouTube
import time

def analyze_video_for_cymatic_patterns(video_url):
    """
    Analyze Ryan Arni's video for visual patterns that could be relevant
    to cymatic training and 3D depth perception enhancement.
    """
    
    print(f"Analyzing video: {video_url}")
    
    # Create temporary directory for analysis
    temp_dir = tempfile.mkdtemp()
    print(f"Using temporary directory: {temp_dir}")
    
    try:
        # Download video for analysis
        print("Downloading video for analysis...")
        yt = YouTube(video_url)
        print(f"Video Title: {yt.title}")
        print(f"Video Length: {yt.length} seconds")
        print(f"Video Description: {yt.description[:200]}...")
        
        # Get video stream
        video_stream = yt.streams.filter(progressive=True, file_extension='mp4').first()
        if not video_stream:
            print("No suitable video stream found")
            return None
            
        # Download video
        video_path = video_stream.download(output_path=temp_dir)
        print(f"Video downloaded successfully")
        
        # Analyze video frames for visual patterns
        cap = cv2.VideoCapture(video_path)
        
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        print(f"Total frames: {frame_count}")
        print(f"FPS: {fps}")
        
        # Sample frames at regular intervals
        sample_interval = max(1, frame_count // 20)  # Sample 20 frames max
        sampled_frames = []
        frame_analysis = []
        
        for frame_idx in range(0, frame_count, sample_interval):
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            ret, frame = cap.read()
            
            if ret:
                # Convert to RGB for analysis
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                sampled_frames.append(frame_rgb)
                
                # Analyze frame for patterns
                analysis = analyze_frame_patterns(frame_rgb, frame_idx)
                frame_analysis.append(analysis)
                
                print(f"Analyzed frame {frame_idx}/{frame_count}")
        
        cap.release()
        
        # Generate comprehensive analysis
        video_analysis = {
            'title': yt.title,
            'duration': yt.length,
            'frame_count': frame_count,
            'fps': fps,
            'sampled_frames': len(sampled_frames),
            'frame_analysis': frame_analysis,
            'cymatic_relevance': assess_cymatic_relevance(frame_analysis),
            'visual_training_potential': assess_training_potential(frame_analysis)
        }
        
        return video_analysis
        
    except Exception as e:
        print(f"Error analyzing video: {str(e)}")
        return None
    
    finally:
        # Cleanup temporary files
        try:
            import shutil
            shutil.rmtree(temp_dir)
        except:
            pass

def analyze_frame_patterns(frame, frame_idx):
    """
    Analyze individual frame for visual patterns relevant to cymatic training.
    """
    
    # Convert to grayscale for pattern analysis
    gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    
    # Analyze various visual characteristics
    analysis = {
        'frame_index': frame_idx,
        'brightness': np.mean(gray),
        'contrast': np.std(gray),
        'edges': detect_edge_patterns(gray),
        'geometric_shapes': detect_geometric_patterns(gray),
        'color_distribution': analyze_color_distribution(frame),
        'motion_patterns': analyze_potential_motion(gray),
        'frequency_patterns': analyze_frequency_content(gray)
    }
    
    return analysis

def detect_edge_patterns(gray_frame):
    """Detect edge patterns that might be relevant for visual training."""
    
    # Apply edge detection
    edges = cv2.Canny(gray_frame, 50, 150)
    
    # Count edge pixels
    edge_density = np.sum(edges > 0) / (edges.shape[0] * edges.shape[1])
    
    # Detect lines using Hough transform
    lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=100)
    line_count = len(lines) if lines is not None else 0
    
    return {
        'edge_density': edge_density,
        'line_count': line_count,
        'complexity': edge_density * line_count
    }

def detect_geometric_patterns(gray_frame):
    """Detect geometric patterns relevant for 3D depth perception training."""
    
    # Detect circles
    circles = cv2.HoughCircles(gray_frame, cv2.HOUGH_GRADIENT, 1, 20,
                              param1=50, param2=30, minRadius=0, maxRadius=0)
    circle_count = len(circles[0]) if circles is not None else 0
    
    # Detect contours for shape analysis
    contours, _ = cv2.findContours(gray_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Analyze contour complexity
    contour_complexity = 0
    for contour in contours:
        if len(contour) > 5:
            contour_complexity += cv2.contourArea(contour)
    
    return {
        'circle_count': circle_count,
        'contour_count': len(contours),
        'geometric_complexity': contour_complexity,
        'shape_variety': circle_count + len(contours)
    }

def analyze_color_distribution(frame):
    """Analyze color distribution for visual training relevance."""
    
    # Calculate color histograms
    hist_r = cv2.calcHist([frame], [0], None, [256], [0, 256])
    hist_g = cv2.calcHist([frame], [1], None, [256], [0, 256])
    hist_b = cv2.calcHist([frame], [2], None, [256], [0, 256])
    
    # Calculate color diversity
    color_variance = np.var(hist_r) + np.var(hist_g) + np.var(hist_b)
    
    # Dominant colors
    dominant_r = np.argmax(hist_r)
    dominant_g = np.argmax(hist_g)
    dominant_b = np.argmax(hist_b)
    
    return {
        'color_variance': float(color_variance),
        'dominant_colors': [int(dominant_r), int(dominant_g), int(dominant_b)],
        'color_richness': float(np.sum(hist_r > 0) + np.sum(hist_g > 0) + np.sum(hist_b > 0))
    }

def analyze_potential_motion(gray_frame):
    """Analyze frame for motion patterns that could enhance training."""
    
    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray_frame, (5, 5), 0)
    
    # Calculate gradient magnitude
    grad_x = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=3)
    grad_y = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=3)
    magnitude = np.sqrt(grad_x**2 + grad_y**2)
    
    return {
        'gradient_magnitude': float(np.mean(magnitude)),
        'motion_complexity': float(np.std(magnitude)),
        'dynamic_potential': float(np.max(magnitude))
    }

def analyze_frequency_content(gray_frame):
    """Analyze frequency content for cymatic pattern relevance."""
    
    # Apply 2D FFT
    fft = np.fft.fft2(gray_frame)
    fft_shift = np.fft.fftshift(fft)
    magnitude_spectrum = np.log(np.abs(fft_shift) + 1)
    
    # Analyze frequency distribution
    center_y, center_x = np.array(magnitude_spectrum.shape) // 2
    
    # Calculate radial frequency distribution
    y, x = np.ogrid[:magnitude_spectrum.shape[0], :magnitude_spectrum.shape[1]]
    r = np.sqrt((x - center_x)**2 + (y - center_y)**2)
    
    # Binned radial profile
    r_max = min(center_x, center_y)
    freq_profile = []
    for i in range(int(r_max)):
        mask = (r >= i) & (r < i+1)
        freq_profile.append(np.mean(magnitude_spectrum[mask]))
    
    return {
        'frequency_complexity': float(np.std(freq_profile)),
        'dominant_frequencies': [float(f) for f in freq_profile[:10]],
        'spectral_energy': float(np.sum(magnitude_spectrum))
    }

def assess_cymatic_relevance(frame_analysis):
    """Assess how relevant the video content is for cymatic training."""
    
    total_scores = {
        'pattern_complexity': 0,
        'geometric_richness': 0,
        'frequency_content': 0,
        'visual_dynamics': 0
    }
    
    for analysis in frame_analysis:
        # Score pattern complexity
        edge_score = min(analysis['edges']['complexity'] * 100, 10)
        total_scores['pattern_complexity'] += edge_score
        
        # Score geometric richness
        geo_score = min(analysis['geometric_shapes']['shape_variety'], 10)
        total_scores['geometric_richness'] += geo_score
        
        # Score frequency content
        freq_score = min(analysis['frequency_patterns']['frequency_complexity'], 10)
        total_scores['frequency_content'] += freq_score
        
        # Score visual dynamics
        motion_score = min(analysis['motion_patterns']['dynamic_potential'] / 100, 10)
        total_scores['visual_dynamics'] += motion_score
    
    # Normalize scores
    frame_count = len(frame_analysis)
    if frame_count > 0:
        for key in total_scores:
            total_scores[key] /= frame_count
    
    # Overall cymatic relevance score
    overall_score = sum(total_scores.values()) / len(total_scores)
    
    return {
        'scores': total_scores,
        'overall_relevance': overall_score,
        'assessment': get_relevance_assessment(overall_score)
    }

def assess_training_potential(frame_analysis):
    """Assess the potential for 3D depth perception training."""
    
    training_metrics = {
        'depth_cues': 0,
        'pattern_variety': 0,
        'visual_complexity': 0,
        'cognitive_challenge': 0
    }
    
    for analysis in frame_analysis:
        # Assess depth cues
        color_variance = analysis['color_distribution']['color_variance']
        depth_score = min(color_variance / 1000000, 10)
        training_metrics['depth_cues'] += depth_score
        
        # Assess pattern variety
        shape_variety = analysis['geometric_shapes']['shape_variety']
        variety_score = min(shape_variety, 10)
        training_metrics['pattern_variety'] += variety_score
        
        # Assess visual complexity
        edge_density = analysis['edges']['edge_density']
        complexity_score = min(edge_density * 100, 10)
        training_metrics['visual_complexity'] += complexity_score
        
        # Assess cognitive challenge
        freq_complexity = analysis['frequency_patterns']['frequency_complexity']
        challenge_score = min(freq_complexity, 10)
        training_metrics['cognitive_challenge'] += challenge_score
    
    # Normalize metrics
    frame_count = len(frame_analysis)
    if frame_count > 0:
        for key in training_metrics:
            training_metrics[key] /= frame_count
    
    # Overall training potential
    overall_potential = sum(training_metrics.values()) / len(training_metrics)
    
    return {
        'metrics': training_metrics,
        'overall_potential': overall_potential,
        'recommendation': get_training_recommendation(overall_potential)
    }

def get_relevance_assessment(score):
    """Get text assessment of cymatic relevance."""
    if score >= 7:
        return "Highly relevant for cymatic training applications"
    elif score >= 5:
        return "Moderately relevant with some applicable visual patterns"
    elif score >= 3:
        return "Limited relevance but contains some useful elements"
    else:
        return "Low relevance for cymatic pattern training"

def get_training_recommendation(score):
    """Get training recommendation based on potential score."""
    if score >= 7:
        return "Excellent source material for advanced 3D depth perception training"
    elif score >= 5:
        return "Good training material with moderate cognitive enhancement potential"
    elif score >= 3:
        return "Basic training applications possible with supplementary materials"
    else:
        return "Not recommended as primary training material"

if __name__ == "__main__":
    # Analyze Ryan Arni's video
    video_url = "https://www.youtube.com/watch?v=M3yWuj2B0-g33"
    
    print("Starting comprehensive video analysis...")
    print("=" * 60)
    
    analysis_results = analyze_video_for_cymatic_patterns(video_url)
    
    if analysis_results:
        print("\n" + "=" * 60)
        print("ANALYSIS RESULTS")
        print("=" * 60)
        
        print(f"Video Title: {analysis_results['title']}")
        print(f"Duration: {analysis_results['duration']} seconds")
        print(f"Total Frames: {analysis_results['frame_count']}")
        print(f"FPS: {analysis_results['fps']}")
        print(f"Frames Analyzed: {analysis_results['sampled_frames']}")
        
        print("\nCymatic Relevance Assessment:")
        cymatic = analysis_results['cymatic_relevance']
        print(f"Overall Relevance Score: {cymatic['overall_relevance']:.2f}/10")
        print(f"Assessment: {cymatic['assessment']}")
        
        print("\nDetailed Scores:")
        for metric, score in cymatic['scores'].items():
            print(f"  {metric.replace('_', ' ').title()}: {score:.2f}/10")
        
        print("\nTraining Potential Assessment:")
        training = analysis_results['visual_training_potential']
        print(f"Overall Training Potential: {training['overall_potential']:.2f}/10")
        print(f"Recommendation: {training['recommendation']}")
        
        print("\nTraining Metrics:")
        for metric, score in training['metrics'].items():
            print(f"  {metric.replace('_', ' ').title()}: {score:.2f}/10")
        
        # Save detailed results
        import json
        with open('ryan_arni_video_analysis.json', 'w') as f:
            json.dump(analysis_results, f, indent=2, default=str)
        
        print("\nDetailed analysis saved to: ryan_arni_video_analysis.json")
        
    else:
        print("Analysis failed. Please check the video URL and try again.")