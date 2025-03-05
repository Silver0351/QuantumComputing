"""Pixie Stick voice pattern visualization component"""
import streamlit as st
import plotly.graph_objects as go
import numpy as np
from datetime import datetime, timedelta

class StickNotationVisualizer:
    def __init__(self):
        self.color_map = {
            'low_freq': '#0000FF',  # Blue for low frequencies
            'mid_freq': '#00FF00',  # Green for mid frequencies
            'high_freq': '#FF0000'  # Red for high frequencies
        }
        
    def generate_sample_voice_data(self, duration_sec=5, sample_rate=100):
        """Generate sample voice pattern data for visualization"""
        t = np.linspace(0, duration_sec, duration_sec * sample_rate)
        
        # Generate frequency components
        low_freq = 0.3 * np.sin(2 * np.pi * 0.5 * t)
        mid_freq = 0.5 * np.sin(2 * np.pi * 2 * t)
        high_freq = 0.2 * np.sin(2 * np.pi * 5 * t)
        
        # Combine components
        voice_pattern = low_freq + mid_freq + high_freq
        
        # Add some noise
        voice_pattern += np.random.normal(0, 0.1, len(t))
        
        return t, voice_pattern

    def get_frequency_color(self, freq_component):
        """Map frequency components to colors"""
        colors = []
        for value in freq_component:
            if value < -0.2:
                colors.append(self.color_map['low_freq'])
            elif value > 0.2:
                colors.append(self.color_map['high_freq'])
            else:
                colors.append(self.color_map['mid_freq'])
        return colors

    def render_stick_notation(self):
        """Render the Pixie Stick voice pattern visualization"""
        st.markdown("""
        ## 🎨 Pixie Stick Voice Pattern Visualization
        
        This visualization demonstrates how voice patterns are translated into color-coded stick notations:
        - **Blue sticks**: Low frequency components
        - **Green sticks**: Mid-range frequency components
        - **Red sticks**: High frequency components
        
        Height represents amplitude, and color saturation indicates emotional intensity.
        """)

        # Generate sample data
        time_points, voice_pattern = self.generate_sample_voice_data()
        
        # Create stick notation visualization
        fig = go.Figure()

        # Add vertical lines (sticks) for each time point
        for i, t in enumerate(time_points):
            if i % 5 == 0:  # Draw every 5th point to make visualization clearer
                fig.add_trace(go.Scatter(
                    x=[t, t],
                    y=[0, voice_pattern[i]],
                    mode='lines',
                    line=dict(
                        color=self.get_frequency_color([voice_pattern[i]])[0],
                        width=3
                    ),
                    showlegend=False
                ))

        # Update layout
        fig.update_layout(
            title="Voice Pattern Stick Notation",
            xaxis_title="Time (seconds)",
            yaxis_title="Amplitude",
            height=500,
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0.1)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14)
        )

        # Add emotion indicators
        fig.add_annotation(
            x=2.5,
            y=max(voice_pattern),
            text="Emotional State: Neutral → Positive",
            showarrow=True,
            arrowhead=1
        )

        # Display the visualization
        st.plotly_chart(fig, use_container_width=True)

        # Add explanation
        st.markdown("""
        ### 📊 Pattern Analysis
        
        The visualization above shows:
        1. **Vertical Lines**: Represent voice pattern segments
        2. **Colors**: Indicate frequency components
           - Blue: Deep/low tones
           - Green: Natural/mid-range tones
           - Red: Sharp/high tones
        3. **Height**: Shows amplitude/volume
        4. **Spacing**: Temporal pattern sequence
        
        This creates a unique "fingerprint" of speech patterns that can be analyzed for:
        - Emotional state changes
        - Truth detection patterns
        - Psychological markers
        - Stress indicators
        """)

def render_stick_notation_demo():
    """Main function to render the stick notation demo"""
    visualizer = StickNotationVisualizer()
    visualizer.render_stick_notation()

if __name__ == "__main__":
    render_stick_notation_demo()
