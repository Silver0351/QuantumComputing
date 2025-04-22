"""
Citation Network Visualizer - Visualization tool for the citation neural network

This module provides visualization capabilities for exploring the citation network,
including pattern-based visualization of binary/morse patterns and Tesla relationships.
"""

import os
import json
import streamlit as st
import networkx as nx
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

from components.citation_network import get_citation_network
from components.binary_morse_indexer import get_binary_morse_index

class CitationNetworkVisualizer:
    """
    Visualization tool for exploring and understanding the citation neural network
    
    This class provides methods for generating interactive visual representations
    of the citation network, binary/morse patterns, and relationships between components.
    """
    
    def __init__(self):
        """Initialize a new citation network visualizer"""
        self.network = get_citation_network()
        self.binary_morse_index = get_binary_morse_index()
        
        # Cache for visualizations
        self.visualization_cache = {}
        
    def render_network_graph(self, highlight_components=None, layout="force", width=800, height=600):
        """
        Render an interactive network graph of the citation network
        
        Args:
            highlight_components: Optional list of components to highlight
            layout: Layout algorithm ('force', 'circular', 'random', etc.)
            width: Graph width
            height: Graph height
            
        Returns:
            fig: Plotly figure object
        """
        # Create graph from citation network
        G = nx.DiGraph()
        
        # Add nodes (components)
        for component in self.network.components:
            G.add_node(component)
            
        # Add edges (citations)
        citations = self.network.get_all_citations()
        for citation in citations:
            G.add_edge(
                citation.source, 
                citation.target, 
                weight=citation.strength,
                type=citation.citation_type
            )
            
        # Create position layout
        if layout == "force":
            pos = nx.spring_layout(G, seed=42)
        elif layout == "circular":
            pos = nx.circular_layout(G)
        elif layout == "random":
            pos = nx.random_layout(G)
        else:
            pos = nx.spring_layout(G, seed=42)
            
        # Create node and edge traces
        node_x = []
        node_y = []
        node_text = []
        node_size = []
        node_color = []
        
        # Default node colors based on Tesla patterns
        tesla_colors = {
            3: "#FF5733",  # Tesla 3 - Orange-red
            6: "#33A1FF",  # Tesla 6 - Blue
            9: "#B133FF"   # Tesla 9 - Purple
        }
        
        # Calculate Tesla patterns
        tesla_components = {}
        for component in self.network.components:
            dr = self._digital_root(len(component))
            tesla_components[component] = dr
            
        for node in G.nodes():
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(node)
            
            # Node size based on degree centrality
            size = 10 + (G.degree(node) * 2)
            node_size.append(size)
            
            # Node color based on Tesla pattern
            dr = tesla_components[node]
            if dr in tesla_colors:
                color = tesla_colors[dr]
            else:
                color = "#CCCCCC"  # Default gray
                
            # Highlight specified components
            if highlight_components and node in highlight_components:
                color = "#FFFF00"  # Highlight in yellow
                
            node_color.append(color)
            
        # Create edges
        edge_x = []
        edge_y = []
        edge_color = []
        edge_width = []
        edge_text = []
        
        # Edge colors based on citation type
        edge_type_colors = {
            "mathematical": "#FF0000",
            "theoretical": "#00FF00",
            "notational": "#0000FF",
            "conceptual": "#FF00FF"
        }
        
        for edge in G.edges(data=True):
            source, target, data = edge
            x0, y0 = pos[source]
            x1, y1 = pos[target]
            
            # Add curved edge
            edge_x.append(x0)
            edge_x.append(x1)
            edge_x.append(None)
            edge_y.append(y0)
            edge_y.append(y1)
            edge_y.append(None)
            
            # Edge color based on citation type
            edge_color.extend([edge_type_colors.get(data.get("type", "conceptual"), "#AAAAAA")] * 3)
            
            # Edge width based on citation strength
            width = 1 + (data.get("weight", 0.5) * 5)
            edge_width.extend([width] * 3)
            
            # Edge text
            text = f"{source} → {target} ({data.get('type', 'conceptual')})"
            edge_text.extend([text] * 3)
            
        # Create figure
        fig = go.Figure()
        
        # Add edges
        fig.add_trace(go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=1, color=edge_color),
            hoverinfo='text',
            text=edge_text,
            mode='lines',
            name='Citations'
        ))
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x, y=node_y,
            mode='markers',
            marker=dict(
                size=node_size,
                color=node_color,
                line=dict(width=1, color='#000000')
            ),
            text=node_text,
            hoverinfo='text',
            name='Components'
        ))
        
        # Update layout
        fig.update_layout(
            title="Citation Neural Network",
            showlegend=False,
            hovermode='closest',
            margin=dict(b=0, l=0, r=0, t=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            width=width,
            height=height
        )
        
        return fig
        
    def render_binary_morse_patterns(self, components, width=800, height=400):
        """
        Render visual representation of binary and morse patterns
        
        Args:
            components: List of components to visualize
            width: Graph width
            height: Graph height
            
        Returns:
            fig: Plotly figure object
        """
        # Check cache
        cache_key = f"binary_morse:{'-'.join(sorted(components))}"
        if cache_key in self.visualization_cache:
            return self.visualization_cache[cache_key]
            
        # Get binary and morse patterns
        binary_patterns = {}
        morse_patterns = {}
        
        for component in components:
            binary_patterns[component] = self.binary_morse_index.binary_patterns.get(component, "")
            morse_patterns[component] = self.binary_morse_index.morse_patterns.get(component, "")
            
        # Create binary pattern visualization
        binary_fig = go.Figure()
        
        for i, (component, pattern) in enumerate(binary_patterns.items()):
            y_pos = i + 1
            x_positions = list(range(len(pattern)))
            colors = ['#FF0000' if bit == '1' else '#0000FF' for bit in pattern]
            
            binary_fig.add_trace(go.Scatter(
                x=x_positions,
                y=[y_pos] * len(pattern),
                mode='markers',
                marker=dict(
                    size=10,
                    color=colors
                ),
                name=component,
                text=[f"{component}[{i}]={bit}" for i, bit in enumerate(pattern)],
                hoverinfo='text'
            ))
            
        binary_fig.update_layout(
            title="Binary Patterns",
            xaxis=dict(title="Pattern Position"),
            yaxis=dict(
                title="Component",
                tickmode='array',
                tickvals=list(range(1, len(binary_patterns) + 1)),
                ticktext=list(binary_patterns.keys())
            ),
            width=width,
            height=height
        )
        
        # Create morse pattern visualization
        morse_fig = go.Figure()
        
        for i, (component, pattern) in enumerate(morse_patterns.items()):
            elements = pattern.split()
            
            for j, element in enumerate(elements):
                color = "#00FF00" if ".." in element else "#FF00FF" if "--" in element else "#0000FF"
                
                morse_fig.add_trace(go.Scatter(
                    x=[j],
                    y=[i + 1],
                    mode='markers+text',
                    marker=dict(
                        size=15,
                        color=color
                    ),
                    text=[element],
                    name=f"{component} - {element}",
                    hoverinfo='text'
                ))
                
        morse_fig.update_layout(
            title="Morse Patterns",
            xaxis=dict(title="Pattern Position"),
            yaxis=dict(
                title="Component",
                tickmode='array',
                tickvals=list(range(1, len(morse_patterns) + 1)),
                ticktext=list(morse_patterns.keys())
            ),
            width=width,
            height=height
        )
        
        # Combine figures
        combined_fig = {
            "binary": binary_fig,
            "morse": morse_fig
        }
        
        # Cache result
        self.visualization_cache[cache_key] = combined_fig
        
        return combined_fig
        
    def render_tesla_pattern_view(self, width=800, height=600):
        """
        Render visualization of Tesla patterns in the citation network
        
        Args:
            width: Graph width
            height: Graph height
            
        Returns:
            fig: Plotly figure object
        """
        # Check cache
        cache_key = f"tesla_pattern_view:{width}x{height}"
        if cache_key in self.visualization_cache:
            return self.visualization_cache[cache_key]
            
        # Group components by digital root
        dr_groups = {}
        for component in self.network.components:
            dr = self._digital_root(len(component))
            
            if dr not in dr_groups:
                dr_groups[dr] = []
                
            dr_groups[dr].append(component)
            
        # Count components in each group
        dr_counts = {dr: len(components) for dr, components in dr_groups.items()}
        
        # Create circular layout based on digital root
        theta = np.linspace(0, 2*np.pi, 10)[:-1]  # 9 roots (1-9)
        radius = 1.0
        
        # Plot tesla pattern on polar coordinates
        fig = go.Figure()
        
        # Add nodes at each digital root position
        for dr, components in dr_groups.items():
            if dr == 0:
                # Skip zero (no components)
                continue
                
            # Tesla nodes are highlighted
            is_tesla = dr in [3, 6, 9]
            node_color = "#FF9900" if is_tesla else "#AAAAAA"
            node_size = 30 if is_tesla else 20
            
            # Position on circle
            angle = theta[dr - 1]
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            
            # Add node for this digital root
            fig.add_trace(go.Scatter(
                x=[x],
                y=[y],
                mode='markers+text',
                marker=dict(
                    size=node_size,
                    color=node_color,
                    line=dict(width=2, color='#000000')
                ),
                text=[f"DR{dr}"],
                hovertext=[f"Digital Root {dr}: {len(components)} components"],
                hoverinfo='text',
                name=f"Digital Root {dr}"
            ))
            
            # Add smaller nodes for each component in this group
            if len(components) > 0:
                # Calculate positions in a ring around the main node
                component_radius = 0.1
                component_angles = np.linspace(0, 2*np.pi, len(components) + 1)[:-1]
                
                component_x = x + component_radius * np.cos(component_angles)
                component_y = y + component_radius * np.sin(component_angles)
                
                fig.add_trace(go.Scatter(
                    x=component_x,
                    y=component_y,
                    mode='markers',
                    marker=dict(
                        size=10,
                        color=node_color,
                        opacity=0.7
                    ),
                    text=components,
                    hoverinfo='text',
                    name=f"Components with DR{dr}"
                ))
                
        # Add Tesla triangle (3-6-9)
        tesla_x = [radius * np.cos(theta[2]), radius * np.cos(theta[5]), radius * np.cos(theta[8]), radius * np.cos(theta[2])]
        tesla_y = [radius * np.sin(theta[2]), radius * np.sin(theta[5]), radius * np.sin(theta[8]), radius * np.sin(theta[2])]
        
        fig.add_trace(go.Scatter(
            x=tesla_x,
            y=tesla_y,
            mode='lines',
            line=dict(
                color='#FF9900',
                width=3,
                dash='dash'
            ),
            name="Tesla Triangle (3-6-9)"
        ))
        
        # Add count labels
        for dr, count in dr_counts.items():
            if dr == 0:
                continue
                
            angle = theta[dr - 1]
            x = 1.2 * radius * np.cos(angle)
            y = 1.2 * radius * np.sin(angle)
            
            fig.add_annotation(
                x=x,
                y=y,
                text=f"{count}",
                showarrow=False,
                font=dict(
                    size=14,
                    color="#000000"
                )
            )
            
        # Update layout
        fig.update_layout(
            title="Tesla Pattern Distribution",
            showlegend=True,
            width=width,
            height=height,
            xaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            )
        )
        
        # Cache result
        self.visualization_cache[cache_key] = fig
        
        return fig
        
    def render_pattern_similarity_matrix(self, components, width=800, height=600):
        """
        Render similarity matrix between components based on binary/morse patterns
        
        Args:
            components: List of components to include in matrix
            width: Graph width
            height: Graph height
            
        Returns:
            fig: Plotly figure object
        """
        # Check cache
        cache_key = f"similarity_matrix:{'-'.join(sorted(components))}"
        if cache_key in self.visualization_cache:
            return self.visualization_cache[cache_key]
            
        # Calculate similarity matrix
        similarity_matrix = np.zeros((len(components), len(components)))
        
        for i, comp1 in enumerate(components):
            for j, comp2 in enumerate(components):
                if i == j:
                    # Same component
                    similarity_matrix[i][j] = 1.0
                else:
                    # Get patterns
                    binary1 = self.binary_morse_index.binary_patterns.get(comp1, "")
                    binary2 = self.binary_morse_index.binary_patterns.get(comp2, "")
                    morse1 = self.binary_morse_index.morse_patterns.get(comp1, "")
                    morse2 = self.binary_morse_index.morse_patterns.get(comp2, "")
                    
                    # Calculate similarity
                    binary_similarity = self._calculate_binary_similarity(binary1, binary2)
                    morse_similarity = self._calculate_morse_similarity(morse1, morse2)
                    
                    # Combined similarity (weighted)
                    combined_similarity = (binary_similarity * 0.7) + (morse_similarity * 0.3)
                    similarity_matrix[i][j] = combined_similarity
                    
        # Create heatmap
        fig = go.Figure(data=go.Heatmap(
            z=similarity_matrix,
            x=components,
            y=components,
            colorscale='Viridis',
            zmin=0,
            zmax=1,
            hoverongaps=False,
            text=[[f"{comp1} ↔ {comp2}<br>Similarity: {similarity_matrix[i][j]:.2f}" 
                   for j, comp2 in enumerate(components)] 
                  for i, comp1 in enumerate(components)],
            hoverinfo='text'
        ))
        
        # Update layout
        fig.update_layout(
            title="Pattern Similarity Matrix",
            width=width,
            height=height
        )
        
        # Cache result
        self.visualization_cache[cache_key] = fig
        
        return fig
        
    def render_citation_distribution(self, width=800, height=600):
        """
        Render distribution of citations by type and frequency
        
        Args:
            width: Graph width
            height: Graph height
            
        Returns:
            fig: Plotly figure object
        """
        # Check cache
        cache_key = f"citation_distribution:{width}x{height}"
        if cache_key in self.visualization_cache:
            return self.visualization_cache[cache_key]
            
        # Count citations by type
        citations = self.network.get_all_citations()
        
        citation_types = {}
        components_with_citations = set()
        
        for citation in citations:
            if citation.citation_type not in citation_types:
                citation_types[citation.citation_type] = 0
                
            citation_types[citation.citation_type] += 1
            components_with_citations.add(citation.source)
            components_with_citations.add(citation.target)
            
        # Count components by connectivity
        component_citation_counts = {}
        for component in self.network.components:
            citations = self.network.get_citations_for_component(component)
            component_citation_counts[component] = len(citations)
            
        # Create distribution plots
        fig1 = go.Figure(data=[
            go.Bar(
                x=list(citation_types.keys()),
                y=list(citation_types.values()),
                marker_color=['#FF0000', '#00FF00', '#0000FF', '#FF00FF'],
                text=list(citation_types.values()),
                textposition='auto'
            )
        ])
        
        fig1.update_layout(
            title="Citation Distribution by Type",
            xaxis=dict(title="Citation Type"),
            yaxis=dict(title="Count")
        )
        
        # Component citation count distribution
        sorted_counts = sorted(component_citation_counts.items(), key=lambda x: x[1], reverse=True)
        top_components = sorted_counts[:15]  # Top 15 components
        
        fig2 = go.Figure(data=[
            go.Bar(
                x=[comp for comp, _ in top_components],
                y=[count for _, count in top_components],
                marker_color='#00CCFF',
                text=[count for _, count in top_components],
                textposition='auto'
            )
        ])
        
        fig2.update_layout(
            title="Top Components by Citation Count",
            xaxis=dict(title="Component"),
            yaxis=dict(title="Citations")
        )
        
        # Citation network statistics
        total_citations = len(citations)
        total_components = len(self.network.components)
        connected_components = len(components_with_citations)
        avg_citations_per_component = total_citations / total_components if total_components > 0 else 0
        
        stats = {
            "Total Citations": total_citations,
            "Total Components": total_components,
            "Connected Components": connected_components,
            "Average Citations per Component": round(avg_citations_per_component, 2)
        }
        
        # Return combined figures
        combined_fig = {
            "citation_types": fig1,
            "top_components": fig2,
            "stats": stats
        }
        
        # Cache result
        self.visualization_cache[cache_key] = combined_fig
        
        return combined_fig
        
    def _digital_root(self, n):
        """Calculate digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
        
    def _calculate_binary_similarity(self, pattern1, pattern2):
        """Calculate similarity between binary patterns"""
        # Ensure patterns are same length
        min_len = min(len(pattern1), len(pattern2))
        if min_len == 0:
            return 0
            
        p1 = pattern1[:min_len]
        p2 = pattern2[:min_len]
        
        # Count matching characters
        matches = sum(c1 == c2 for c1, c2 in zip(p1, p2))
        
        # Return similarity score
        return matches / min_len
        
    def _calculate_morse_similarity(self, pattern1, pattern2):
        """Calculate similarity between morse patterns"""
        # If patterns are identical, return 1.0
        if pattern1 == pattern2:
            return 1.0
            
        # Split into elements
        elements1 = pattern1.split() if pattern1 else []
        elements2 = pattern2.split() if pattern2 else []
        
        if not elements1 and not elements2:
            return 1.0  # Both empty
            
        if not elements1 or not elements2:
            return 0.0  # One empty
            
        # Calculate Jaccard similarity
        intersection = len(set(elements1).intersection(set(elements2)))
        union = len(set(elements1).union(set(elements2)))
        
        return intersection / union

def get_network_visualizer():
    """
    Get the citation network visualizer instance
    
    Returns:
        visualizer: CitationNetworkVisualizer instance
    """
    # Use Streamlit session state to maintain singleton instance
    if 'network_visualizer' not in st.session_state:
        st.session_state.network_visualizer = CitationNetworkVisualizer()
        
    return st.session_state.network_visualizer

def render_network_visualization_tab():
    """Render the citation network visualization tab in the UI"""
    st.title("Citation Neural Network Visualization")
    
    # Get visualizer
    visualizer = get_network_visualizer()
    
    # Create tabs for different visualizations
    viz_tabs = st.tabs([
        "Network Graph", 
        "Tesla Patterns", 
        "Binary/Morse Patterns",
        "Similarity Matrix",
        "Citation Distribution"
    ])
    
    # Network Graph Tab
    with viz_tabs[0]:
        st.subheader("Citation Neural Network Graph")
        
        # Layout options
        layout_col, highlight_col = st.columns(2)
        
        with layout_col:
            layout = st.selectbox(
                "Layout Algorithm",
                options=["force", "circular", "random"],
                index=0
            )
            
        with highlight_col:
            # Get components for highlighting
            components = list(visualizer.network.components)
            highlight_components = st.multiselect(
                "Highlight Components",
                options=components
            )
            
        # Render network graph
        network_fig = visualizer.render_network_graph(
            highlight_components=highlight_components,
            layout=layout
        )
        
        st.plotly_chart(network_fig, use_container_width=True)
        
        # Show legend for edge colors
        st.markdown("### Legend")
        st.markdown("#### Edge Colors:")
        col1, col2, col3, col4 = st.columns(4)
        col1.markdown("<div style='background-color:#FF0000;height:20px;width:50px;display:inline-block;'></div> Mathematical", unsafe_allow_html=True)
        col2.markdown("<div style='background-color:#00FF00;height:20px;width:50px;display:inline-block;'></div> Theoretical", unsafe_allow_html=True)
        col3.markdown("<div style='background-color:#0000FF;height:20px;width:50px;display:inline-block;'></div> Notational", unsafe_allow_html=True)
        col4.markdown("<div style='background-color:#FF00FF;height:20px;width:50px;display:inline-block;'></div> Conceptual", unsafe_allow_html=True)
        
        st.markdown("#### Node Colors:")
        col1, col2, col3, col4 = st.columns(4)
        col1.markdown("<div style='background-color:#FF5733;height:20px;width:50px;display:inline-block;'></div> Tesla 3", unsafe_allow_html=True)
        col2.markdown("<div style='background-color:#33A1FF;height:20px;width:50px;display:inline-block;'></div> Tesla 6", unsafe_allow_html=True)
        col3.markdown("<div style='background-color:#B133FF;height:20px;width:50px;display:inline-block;'></div> Tesla 9", unsafe_allow_html=True)
        col4.markdown("<div style='background-color:#CCCCCC;height:20px;width:50px;display:inline-block;'></div> Other", unsafe_allow_html=True)
        
    # Tesla Patterns Tab
    with viz_tabs[1]:
        st.subheader("Tesla Pattern Distribution")
        
        # Render Tesla pattern view
        tesla_fig = visualizer.render_tesla_pattern_view()
        
        st.plotly_chart(tesla_fig, use_container_width=True)
        
        # Explanation
        st.markdown("""
        ### Tesla Pattern Analysis
        
        This visualization shows the distribution of components based on their digital root values.
        The Tesla node positions (3, 6, 9) are highlighted, showing the special significance of these
        digital roots in the pattern matching system.
        
        **Key Insights:**
        * Components with digital roots 3, 6, and 9 form the Tesla Triangle
        * These components receive a weight boost in pattern matching
        * The numbers around each node show how many components have that digital root
        """)
        
    # Binary/Morse Patterns Tab
    with viz_tabs[2]:
        st.subheader("Binary and Morse Pattern Visualization")
        
        # Component selection
        components = list(visualizer.network.components)
        selected_components = st.multiselect(
            "Select Components to Visualize",
            options=components,
            default=components[:5] if len(components) >= 5 else components
        )
        
        if selected_components:
            # Render binary/morse patterns
            pattern_figs = visualizer.render_binary_morse_patterns(selected_components)
            
            # Display binary pattern
            st.subheader("Binary Patterns")
            st.plotly_chart(pattern_figs["binary"], use_container_width=True)
            
            # Display morse pattern
            st.subheader("Morse Patterns")
            st.plotly_chart(pattern_figs["morse"], use_container_width=True)
            
            # Explanation
            st.markdown("""
            ### Pattern Interpretation
            
            **Binary Patterns:**
            * Red dots (1) and blue dots (0) represent the binary encoding
            * Patterns are derived from component names and citation structure
            * Similar patterns indicate similar citation relationships
            
            **Morse Patterns:**
            * Green dots (..) represent mathematical citations
            * Purple dots (--) represent conceptual citations
            * Blue dots (.-) or (-.) represent theoretical/notational citations
            * More similar patterns indicate related components
            """)
        else:
            st.warning("Please select at least one component to visualize")
            
    # Similarity Matrix Tab
    with viz_tabs[3]:
        st.subheader("Pattern Similarity Matrix")
        
        # Component selection
        components = list(visualizer.network.components)
        selected_components = st.multiselect(
            "Select Components for Similarity Matrix",
            options=components,
            default=components[:10] if len(components) >= 10 else components,
            key="similarity_matrix_selection"
        )
        
        if selected_components:
            # Render similarity matrix
            matrix_fig = visualizer.render_pattern_similarity_matrix(selected_components)
            
            st.plotly_chart(matrix_fig, use_container_width=True)
            
            # Explanation
            st.markdown("""
            ### Similarity Matrix Interpretation
            
            This heatmap shows the similarity between components based on their binary and morse patterns:
            
            * Darker colors indicate higher similarity
            * The diagonal represents self-comparison (always 1.0)
            * Components with similar citation structures will show higher similarity
            * This matrix helps identify clusters of related components
            """)
        else:
            st.warning("Please select at least one component for the similarity matrix")
            
    # Citation Distribution Tab
    with viz_tabs[4]:
        st.subheader("Citation Distribution Analysis")
        
        # Render citation distribution
        dist_figs = visualizer.render_citation_distribution()
        
        # Display citation type distribution
        st.plotly_chart(dist_figs["citation_types"], use_container_width=True)
        
        # Display top components
        st.plotly_chart(dist_figs["top_components"], use_container_width=True)
        
        # Display statistics
        st.subheader("Citation Network Statistics")
        
        stat_cols = st.columns(2)
        
        for i, (stat, value) in enumerate(dist_figs["stats"].items()):
            col_idx = i % 2
            stat_cols[col_idx].metric(label=stat, value=value)
            
        # Explanation
        st.markdown("""
        ### Citation Distribution Analysis
        
        These visualizations show the distribution of citations across the network:
        
        * The top chart shows citations by type (mathematical, theoretical, etc.)
        * The bottom chart shows the most connected components
        * The statistics provide an overview of the network's structure
        
        This analysis helps identify the most central components and predominant citation types.
        """)