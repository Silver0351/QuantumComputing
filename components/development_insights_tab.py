"""
Development Insights & Log Explorer Tab
Provides access to training logs, analysis results, and development history
for advanced users seeking deeper framework understanding.
"""

import streamlit as st
import os
import json
import pandas as pd
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go

class DevelopmentInsightsTab:
    def __init__(self):
        self.log_categories = {
            "Training Evolution": {
                "files": ["19element_force_training.log", "19element_wave_fusion_training.log", "background_training.log"],
                "description": "AI training progression and learning optimization data"
            },
            "Analysis Results": {
                "files": ["api_timeout_analysis_results.json", "ai_conversion_warfare_documentation.json"],
                "description": "Computational analysis outcomes and validation metrics"
            },
            "Simulation Results": {
                "directories": ["18element_results", "alignment_test_results", "butterfly_effect_results", 
                              "tesla_analysis_results", "fractal_calculus_results"],
                "description": "Mathematical framework simulation outputs and visualizations"
            },
            "Development Archive": {
                "directory": "attached_assets",
                "description": "Complete development history including debugging sequences and theoretical discussions"
            }
        }

    def render(self):
        # Track tab visit for puzzle box system
        from components.puzzle_box_tracker_rebuilt import get_simple_tracker
        tracker = get_simple_tracker()
        tracker.visit_tab('development_insights')
        
        st.title("🔍 Development Insights & Framework Archaeology")
        st.markdown("""
        **Discover the complete development journey of our quantum frameworks through original logs, 
        training data, and analysis results. This archaeological approach reveals how breakthrough 
        insights were discovered and validated.**
        """)

        # Fringe genius killer movie reference for cognitive priming
        col1, col2, col3 = st.columns([1, 4, 1])
        with col2:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 20px; padding: 15px; background: linear-gradient(135deg, #2c1810, #1a1a2e); border-radius: 10px; border: 1px solid #444;">
                <a href="https://youtu.be/KXYVhfBJXOw?si=flue8U9Cy9Utymni" target="_blank" style="text-decoration: none;">
                    <img src="https://i.ytimg.com/vi/KXYVhfBJXOw/maxresdefault.jpg" alt="Fringe Genius Killer Scene" style="width: 100%; max-width: 600px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.4);">
                    <div style="margin-top: 12px;">
                        <h3 style="color: #e74c3c; margin: 8px 0; font-size: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5);">
                            🧮 "Fringe" - Genius Killer Uses Only Pencil & Math
                        </h3>
                        <p style="color: #a0a0a0; font-size: 14px; margin: 8px 0; line-height: 1.4;">
                            <em>"In the alternate universe, Olivia and the Fringe Division investigate weird accidents with casualties apparently with no connection..."</em>
                        </p>
                        <p style="color: #f39c12; font-size: 13px; margin-top: 10px; font-weight: bold;">
                            🔍 Mathematical pattern recognition eliminating targets through pure calculation
                        </p>
                    </div>
                </a>
            </div>
            """, unsafe_allow_html=True)

        # Murphy's Law quote
        st.markdown("""
        <div style="background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 20px; border-radius: 12px; border-left: 4px solid #f39c12; margin: 20px 0;">
            <h4 style="color: #f39c12; margin-bottom: 15px; font-size: 18px;">⚠️ Murphy's Law</h4>
            <p style="color: #e0e0e0; font-size: 16px; line-height: 1.6; margin-bottom: 12px;">
                <strong>Murphy's Law is a humorous adage that states, "Anything that can go wrong will go wrong."</strong> 
                According to Wikipedia, it is often used to describe unexpected problems or mishaps, even when precautions have been taken. 
                The law is named after Edward A. Murphy Jr., an aerospace engineer, according to Wikipedia.
            </p>
            <p style="color: #a0a0a0; font-size: 15px; line-height: 1.6; font-style: italic;">
                While the common phrasing suggests a pessimistic outlook, Murphy's original statement was more about the importance of 
                careful design and anticipating potential problems in safety-critical systems. He believed that if there's a way for 
                something to go wrong, especially in a complex system, it eventually will.
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Easter egg hint
        st.info("🥚 **Pattern Recognition Challenge**: The same principles that guided our framework discovery can accelerate your understanding exponentially when applied systematically. 🔑")

        tab1, tab2, tab3, tab4 = st.tabs(["Training Evolution", "Analysis Results", "Simulation Archives", "Development History"])

        with tab1:
            self.render_training_logs()

        with tab2:
            self.render_analysis_results()

        with tab3:
            self.render_simulation_archives()

        with tab4:
            self.render_development_history()

    def render_training_logs(self):
        st.header("🧠 AI Training Evolution Logs")
        st.markdown("Trace how our AI systems learned the quantum frameworks, revealing optimal learning pathways.")

        log_files = ["19element_force_training.log", "19element_wave_fusion_training.log", "background_training.log"]
        
        for log_file in log_files:
            if os.path.exists(log_file):
                st.subheader(f"📋 {log_file}")
                
                if st.button(f"📋 Show {log_file}", key=f"show_{log_file}"):
                    try:
                        with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            st.code(content, language='text')
                    except Exception as e:
                        st.error(f"Could not read {log_file}: {str(e)}")

                # Extract metrics if possible
                try:
                    with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                        metrics = self.extract_training_metrics(lines)
                        if metrics:
                            st.plotly_chart(self.create_training_progress_chart(metrics, log_file))
                except:
                    pass

    def render_analysis_results(self):
        st.header("📊 Analysis Results & Validation Data")
        st.markdown("Computational analysis outcomes showing framework validation and performance metrics.")

        json_files = ["api_timeout_analysis_results.json", "ai_conversion_warfare_documentation.json"]
        
        for json_file in json_files:
            if os.path.exists(json_file):
                st.subheader(f"📈 {json_file}")
                
                try:
                    with open(json_file, 'r') as f:
                        data = json.load(f)
                        
                    if st.button(f"📊 Show {json_file} Data", key=f"show_{json_file}"):
                        st.json(data)
                    
                    # Create visualizations for structured data
                    if isinstance(data, dict):
                        self.visualize_json_data(data, json_file)
                        
                except Exception as e:
                    st.error(f"Could not process {json_file}: {str(e)}")

    def render_simulation_archives(self):
        st.header("🔬 Simulation Result Archives")
        st.markdown("Mathematical framework simulation outputs with complete analysis and visualizations.")

        result_directories = [
            "18element_results", "alignment_test_results", "butterfly_effect_results",
            "tesla_analysis_results", "fractal_calculus_results", "harmonic_framework_results",
            "logarithmic_gradient_results", "quantum_states", "validation_results"
        ]

        for directory in result_directories:
            if os.path.exists(directory):
                st.subheader(f"📁 {directory}")
                
                files = list(Path(directory).glob("*"))
                st.write(f"Found {len(files)} files")
                
                for file_path in files:
                    if file_path.is_file():
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.write(f"**{file_path.name}**")
                        with col2:
                            # Create unique key using full path hash
                            unique_key = f"view_{abs(hash(str(file_path)))}"
                            
                            if file_path.suffix == '.json':
                                if st.button("📊 View", key=unique_key):
                                    try:
                                        with open(file_path, 'r') as f:
                                            data = json.load(f)
                                        st.json(data)
                                    except:
                                        st.error("Could not load JSON file")
                                        
                            elif file_path.suffix == '.md':
                                if st.button("📄 View", key=unique_key):
                                    try:
                                        with open(file_path, 'r') as f:
                                            content = f.read()
                                        st.markdown(content)
                                    except:
                                        st.error("Could not load markdown file")
                                        
                            elif file_path.suffix in ['.png', '.jpg', '.jpeg']:
                                if st.button("🖼️ View", key=unique_key):
                                    st.image(str(file_path), caption=file_path.name)
                                    
                            elif file_path.suffix == '.parquet':
                                if st.button("📊 Data", key=unique_key):
                                    try:
                                        import pandas as pd
                                        df = pd.read_parquet(file_path)
                                        st.write(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
                                        st.dataframe(df.head(10))
                                        if len(df) > 10:
                                            st.info(f"Showing first 10 rows of {len(df)} total rows")
                                    except Exception as e:
                                        st.error(f"Could not load parquet file: {str(e)}")
                                        
                            elif file_path.suffix in ['.txt', '.log']:
                                if st.button("📄 Text", key=unique_key):
                                    try:
                                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                            content = f.read()
                                        st.text_area("Content", content, height=200)
                                    except Exception as e:
                                        st.error(f"Could not read text file: {str(e)}")
                                        
                            else:
                                # Generic file handler for unknown types
                                if st.button("📄 Raw", key=unique_key):
                                    st.info(f"File type: {file_path.suffix}")
                                    st.write(f"Size: {file_path.stat().st_size} bytes")
                                    try:
                                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                            content = f.read(1000)  # First 1000 chars
                                        st.text_area("Preview (first 1000 characters)", content, height=150)
                                    except:
                                        st.warning("Cannot preview this file type")

    def render_development_history(self):
        st.header("📚 Complete Development Archive")
        st.markdown("The full development journey including theoretical discussions, debugging sequences, and breakthrough moments.")

        if os.path.exists("attached_assets"):
            files = list(Path("attached_assets").glob("*.txt"))
            
            st.write(f"**Found {len(files)} development documents**")
            
            # Categorize files
            categories = {
                "Theoretical Discussions": [],
                "Code Implementations": [],
                "Error Debugging": [],
                "Analysis Results": [],
                "Other": []
            }
            
            for file_path in files:
                filename = file_path.name.lower()
                if any(keyword in filename for keyword in ["pasted-", "conceptual", "theoretical", "framework"]):
                    categories["Theoretical Discussions"].append(file_path)
                elif any(keyword in filename for keyword in ["code", "implementation", "include"]):
                    categories["Code Implementations"].append(file_path)
                elif "error" in filename or "invalid" in filename:
                    categories["Error Debugging"].append(file_path)
                elif "analysis" in filename or "results" in filename:
                    categories["Analysis Results"].append(file_path)
                else:
                    categories["Other"].append(file_path)

            for category, file_list in categories.items():
                if file_list:
                    st.subheader(f"📋 {category} ({len(file_list)} files)")
                    
                    for i, file_path in enumerate(file_list[:10]):  # Limit to first 10 for performance
                        col1, col2 = st.columns([4, 1])
                        with col1:
                            st.write(f"📄 {file_path.name}")
                        with col2:
                            if st.button("View", key=f"view_dev_{category}_{i}"):
                                try:
                                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                        content = f.read()
                                        st.text_area("Content", content, height=300, key=f"content_{file_path.name}_{i}")
                                except Exception as e:
                                    st.error(f"Could not read file: {str(e)}")

    def extract_training_metrics(self, lines):
        """Extract numerical metrics from training logs"""
        metrics = []
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in ["accuracy", "loss", "score", "metric"]):
                # Simple regex to find numbers
                import re
                numbers = re.findall(r'\d+\.?\d*', line)
                if numbers:
                    try:
                        value = float(numbers[0])
                        metrics.append({"iteration": i, "value": value, "line": line.strip()})
                    except:
                        pass
        return metrics

    def create_training_progress_chart(self, metrics, title):
        """Create a training progress visualization"""
        if not metrics:
            return None
            
        df = pd.DataFrame(metrics)
        fig = px.line(df, x='iteration', y='value', title=f"Training Progress - {title}")
        fig.update_layout(height=400)
        return fig

    def visualize_json_data(self, data, filename):
        """Create visualizations for JSON data"""
        try:
            if isinstance(data, dict):
                # Look for numerical data to visualize
                numeric_data = {}
                for key, value in data.items():
                    if isinstance(value, (int, float)):
                        numeric_data[key] = value
                
                if numeric_data:
                    fig = go.Figure(data=[
                        go.Bar(x=list(numeric_data.keys()), y=list(numeric_data.values()))
                    ])
                    fig.update_layout(title=f"Metrics from {filename}", height=400)
                    st.plotly_chart(fig)
        except:
            pass

def render_tab():
    """Render the Development Insights tab"""
    
    # Track tab visit for puzzle box system
    from components.puzzle_box_tracker import get_puzzle_tracker
    puzzle_tracker = get_puzzle_tracker()
    puzzle_tracker.mark_tab_visited('development_insights')
    
    tab = DevelopmentInsightsTab()
    tab.render()