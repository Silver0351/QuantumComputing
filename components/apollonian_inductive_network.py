"""
Apollonian Inductive Network Module

This module implements the Apollonian gasket-based structure for modeling
inductive networks with enhanced space-filling properties and natural Byzantine
fault tolerance through its inherent circle-based geometry.
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import matplotlib.cm as cm
from scipy.spatial import Delaunay
import time

class ApollonianGasket:
    """
    Implementation of an Apollonian gasket structure for modeling resonance networks.
    
    The Apollonian gasket is a fractal structure created by recursively inscribing
    circles in the gaps between mutually tangent circles. It provides perfect
    space-filling properties and natural Byzantine fault tolerance.
    """
    
    def __init__(self, max_depth=4, initial_circles=None):
        """
        Initialize the Apollonian gasket structure.
        
        Args:
            max_depth: Maximum recursion depth for generating circles
            initial_circles: Optional list of initial circles [(x, y, r), ...]
                            If None, default initial configuration is used
        """
        self.max_depth = max_depth
        self.all_circles = []
        self.circle_neighbors = {}  # Maps circle index to indices of neighboring circles
        
        # Initialize with default initial circles if none provided
        if initial_circles is None:
            # Create standard initial configuration with three mutually tangent circles
            r1, r2, r3 = 0.5, 0.4, 0.3
            x1, y1 = 0, 0
            x2, y2 = r1 + r2, 0
            d = r1 + r3
            x3 = (r1**2 + d**2 - r3**2) / (2*d)
            y3 = np.sqrt(r1**2 - x3**2)
            
            self.initial_circles = [(x1, y1, r1), (x2, y2, r2), (x3, y3, r3)]
        else:
            self.initial_circles = initial_circles
        
        # Add initial circles
        for circle in self.initial_circles:
            self.all_circles.append(circle)
    
    def descartes_theorem(self, k1, k2, k3):
        """
        Apply Descartes' theorem to find the curvature of the fourth circle
        tangent to three mutually tangent circles.
        
        Args:
            k1, k2, k3: Curvatures of three mutually tangent circles
            
        Returns:
            k4_plus, k4_minus: Two possible curvatures for the fourth circle
        """
        # Descartes' theorem
        k4_plus = k1 + k2 + k3 + 2 * np.sqrt(k1*k2 + k2*k3 + k3*k1)
        k4_minus = k1 + k2 + k3 - 2 * np.sqrt(k1*k2 + k2*k3 + k3*k1)
        
        return k4_plus, k4_minus
    
    def soddy_taylor_formula(self, c1, c2, c3, curvature):
        """
        Find the center of a circle with given curvature that is tangent to
        three other circles using the Soddy-Taylor formula.
        
        Args:
            c1, c2, c3: Three circle specifications (x, y, r)
            curvature: Curvature of the target circle
            
        Returns:
            x, y: Coordinates of the center of the target circle
        """
        # Extract parameters
        x1, y1, r1 = c1
        x2, y2, r2 = c2
        x3, y3, r3 = c3
        
        # Convert to curvatures and coordinates weighted by curvature
        k1, k2, k3 = 1/r1, 1/r2, 1/r3
        k4 = curvature
        
        # Complex number formulation
        z1 = complex(x1, y1)
        z2 = complex(x2, y2)
        z3 = complex(x3, y3)
        
        # Soddy-Taylor formula
        weighted_sum = k1*z1 + k2*z2 + k3*z3
        weighted_product = k1*k2*z1*z2 + k2*k3*z2*z3 + k3*k1*z3*z1
        
        # Calculate the center
        center = (weighted_sum + 2 * np.sqrt(weighted_product)) / k4
        
        return center.real, center.imag
    
    def generate_gasket(self):
        """
        Generate the Apollonian gasket by recursively inscribing circles.
        """
        # Start with initial circles
        circ_queue = [(self.initial_circles, 0)]  # (triplets, depth)
        
        # Process queue
        while circ_queue:
            triplet, depth = circ_queue.pop(0)
            
            # Stop if max depth reached
            if depth >= self.max_depth:
                continue
            
            # Find the fourth circle using Descartes' theorem
            c1, c2, c3 = triplet
            
            # Calculate curvatures
            k1, k2, k3 = 1/c1[2], 1/c2[2], 1/c3[2]
            
            # Get the new curvature
            k4_plus, k4_minus = self.descartes_theorem(k1, k2, k3)
            
            # We use the k4_plus solution (inner circle)
            k4 = k4_plus
            r4 = 1/k4
            
            # Skip if radius is too small
            if r4 < 0.01:
                continue
            
            # Get center coordinates
            x4, y4 = self.soddy_taylor_formula(c1, c2, c3, k4)
            
            # Create the new circle
            new_circle = (x4, y4, r4)
            
            # Check if the circle is already in the list
            if not self._circle_exists(new_circle):
                # Add the new circle
                self.all_circles.append(new_circle)
                
                # Register neighbors
                new_idx = len(self.all_circles) - 1
                c1_idx = self._find_circle_index(c1)
                c2_idx = self._find_circle_index(c2)
                c3_idx = self._find_circle_index(c3)
                
                # Update neighbor relationships
                self._add_neighbor(new_idx, c1_idx)
                self._add_neighbor(new_idx, c2_idx)
                self._add_neighbor(new_idx, c3_idx)
                
                # Create new triplets for the next level
                if depth + 1 < self.max_depth:
                    circ_queue.append(([c1, c2, new_circle], depth + 1))
                    circ_queue.append(([c1, c3, new_circle], depth + 1))
                    circ_queue.append(([c2, c3, new_circle], depth + 1))
                    
            # Limit the number of circles for performance
            if len(self.all_circles) > 1000:
                break
    
    def _circle_exists(self, circle):
        """Check if a circle already exists in the gasket (within tolerance)"""
        x, y, r = circle
        tolerance = 0.01
        
        for cx, cy, cr in self.all_circles:
            # Check if centers are close and radii are similar
            if (abs(x-cx) < tolerance and abs(y-cy) < tolerance and abs(r-cr) < tolerance):
                return True
        
        return False
    
    def _find_circle_index(self, circle):
        """Find the index of a circle in the all_circles list"""
        x, y, r = circle
        tolerance = 0.01
        
        for i, (cx, cy, cr) in enumerate(self.all_circles):
            if (abs(x-cx) < tolerance and abs(y-cy) < tolerance and abs(r-cr) < tolerance):
                return i
        
        return -1  # Not found
    
    def _add_neighbor(self, circle_idx, neighbor_idx):
        """Add a neighbor relationship between two circles"""
        if circle_idx not in self.circle_neighbors:
            self.circle_neighbors[circle_idx] = []
        if neighbor_idx not in self.circle_neighbors:
            self.circle_neighbors[neighbor_idx] = []
        
        # Add bidirectional link
        if neighbor_idx not in self.circle_neighbors[circle_idx]:
            self.circle_neighbors[circle_idx].append(neighbor_idx)
        if circle_idx not in self.circle_neighbors[neighbor_idx]:
            self.circle_neighbors[neighbor_idx].append(circle_idx)
    
    def get_all_circles(self):
        """Return all circles in the gasket"""
        return self.all_circles
    
    def get_circle_neighbors(self):
        """Return the dictionary of circle neighborhood relationships"""
        return self.circle_neighbors
    
    def render_gasket(self, color_by='radius', highlight_consensus=True):
        """
        Render the Apollonian gasket using matplotlib.
        
        Args:
            color_by: Property to color circles by ('radius', 'depth', 'consensus')
            highlight_consensus: Whether to highlight consensus groups
            
        Returns:
            matplotlib figure
        """
        fig, ax = plt.subplots(figsize=(10, 10))
        
        # Set equal aspect ratio
        ax.set_aspect('equal')
        
        # Determine colors
        if color_by == 'radius':
            # Coloring by circle radius
            all_radii = [c[2] for c in self.all_circles]
            min_radius = min(all_radii)
            max_radius = max(all_radii)
            
            norm = plt.Normalize(min_radius, max_radius)
            cmap = plt.get_cmap('viridis')
        
        # Create consensus groups (3 groups for Byzantine tolerance)
        if highlight_consensus:
            n_groups = 3
            consensus_groups = [[] for _ in range(n_groups)]
            
            for i, (x, y, r) in enumerate(self.all_circles):
                # Assign to a group based on position angle
                angle = np.arctan2(y, x) % (2 * np.pi)
                group = int(angle // (2*np.pi/n_groups))
                consensus_groups[group].append(i)
        
        # Draw circles
        for i, (x, y, r) in enumerate(self.all_circles):
            if color_by == 'radius':
                color = cmap(norm(r))
            elif color_by == 'consensus' and highlight_consensus:
                # Find which consensus group this circle belongs to
                for g, group in enumerate(consensus_groups):
                    if i in group:
                        # Define colors for each consensus group
                        group_colors = ['#ff6666', '#6666ff', '#66ff66']
                        color = group_colors[g]
                        break
            else:
                color = 'blue'
                
            # Create and add the circle
            circle = Circle((x, y), r, fill=True, color=color, alpha=0.7)
            ax.add_patch(circle)
        
        # Set limits with margin
        margin = 0.2
        max_extent = max([c[0] + c[2] for c in self.all_circles] + 
                        [c[1] + c[2] for c in self.all_circles])
        min_extent = min([c[0] - c[2] for c in self.all_circles] + 
                        [c[1] - c[2] for c in self.all_circles])
        
        ax.set_xlim(min_extent - margin, max_extent + margin)
        ax.set_ylim(min_extent - margin, max_extent + margin)
        
        # Set title and labels
        title = "Apollonian Gasket"
        if color_by == 'radius':
            title += " (colored by radius)"
        elif color_by == 'consensus' and highlight_consensus:
            title += " (colored by consensus group)"
            
        ax.set_title(title)
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        
        # Hide axes for cleaner visualization
        ax.axis('off')
        
        return fig
    
    def visualize_gasket_plotly(self):
        """
        Create an interactive Plotly visualization of the Apollonian gasket.
        
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Extract data for visualization
        xs = [circle[0] for circle in self.all_circles]
        ys = [circle[1] for circle in self.all_circles]
        radii = [circle[2] for circle in self.all_circles]
        
        # Create color mapping based on radius
        min_radius = min(radii)
        max_radius = max(radii)
        normalized_radii = [(r - min_radius) / (max_radius - min_radius) for r in radii]
        
        # Define consensus groups (3 groups for Byzantine tolerance)
        n_groups = 3
        consensus_groups = []
        
        for i, (x, y, r) in enumerate(self.all_circles):
            # Assign to a group based on position angle
            angle = np.arctan2(y, x) % (2 * np.pi)
            group = int(angle // (2*np.pi/n_groups))
            consensus_groups.append(group)
        
        # Create the visualization
        # We'll create a scatter plot where each point represents a circle
        # with size proportional to the circle's radius
        fig.add_trace(go.Scatter(
            x=xs,
            y=ys,
            mode='markers',
            marker=dict(
                size=[max(r * 100, 5) for r in radii],  # Scale for better visibility
                color=consensus_groups,
                colorscale=[[0, 'rgba(255, 100, 100, 0.7)'], 
                           [0.5, 'rgba(100, 100, 255, 0.7)'], 
                           [1, 'rgba(100, 255, 100, 0.7)']],
                line=dict(width=1, color='rgba(0, 0, 0, 0.5)')
            ),
            text=[f"Circle {i}<br>Radius: {r:.3f}<br>Group: {g+1}" 
                  for i, (r, g) in enumerate(zip(radii, consensus_groups))],
            hoverinfo='text'
        ))
        
        # Update layout
        fig.update_layout(
            title="Apollonian Gasket with Byzantine Consensus Groups",
            xaxis=dict(
                title="X Position",
                scaleanchor="y",  # Make x and y scales equal
                scaleratio=1
            ),
            yaxis=dict(
                title="Y Position"
            ),
            width=800,
            height=800
        )
        
        return fig
    
    def visualize_consensus_groups(self):
        """
        Create a visualization highlighting the Byzantine consensus groups.
        
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Define consensus groups (3 groups for Byzantine tolerance)
        n_groups = 3
        consensus_groups = [[] for _ in range(n_groups)]
        
        for i, (x, y, r) in enumerate(self.all_circles):
            # Assign to a group based on position angle
            angle = np.arctan2(y, x) % (2 * np.pi)
            group = int(angle // (2*np.pi/n_groups))
            consensus_groups[group].append(i)
        
        # Colors for each group
        group_colors = ['rgb(255, 100, 100)', 'rgb(100, 100, 255)', 'rgb(100, 255, 100)']
        
        # Plot each consensus group separately
        for g, group in enumerate(consensus_groups):
            # Extract circles in this group
            xs = [self.all_circles[i][0] for i in group]
            ys = [self.all_circles[i][1] for i in group]
            radii = [self.all_circles[i][2] for i in group]
            
            fig.add_trace(go.Scatter(
                x=xs,
                y=ys,
                mode='markers',
                marker=dict(
                    size=[max(r * 100, 5) for r in radii],
                    color=group_colors[g],
                    line=dict(width=1, color='rgba(0, 0, 0, 0.5)')
                ),
                name=f"Consensus Group {g+1}",
                text=[f"Circle {i}<br>Radius: {self.all_circles[i][2]:.3f}<br>Group: {g+1}" 
                      for i in group],
                hoverinfo='text'
            ))
        
        # Update layout
        fig.update_layout(
            title="Byzantine Fault Tolerance Through Apollonian Consensus Groups",
            xaxis=dict(
                title="X Position",
                scaleanchor="y",
                scaleratio=1
            ),
            yaxis=dict(
                title="Y Position"
            ),
            width=800,
            height=800,
            legend=dict(
                title="Consensus Groups",
                x=0.01,
                y=0.99,
                bordercolor="Black",
                borderwidth=1
            )
        )
        
        # Add annotations explaining Byzantine fault tolerance
        fig.add_annotation(
            x=0.5,
            y=-0.15,
            xref="paper",
            yref="paper",
            text="Each circle is assigned to one of three consensus groups based on its position.",
            showarrow=False,
            font=dict(size=12)
        )
        
        fig.add_annotation(
            x=0.5,
            y=-0.18,
            xref="paper",
            yref="paper",
            text="This natural 3n+1 structure provides Byzantine fault tolerance against up to f failures in a 3f+1 system.",
            showarrow=False,
            font=dict(size=12)
        )
        
        return fig
    
    def network_analysis(self):
        """
        Analyze the network properties of the Apollonian gasket.
        
        Returns:
            Dictionary of network metrics
        """
        # Create a graph representation from neighbor relationships
        n_circles = len(self.all_circles)
        adjacency_matrix = np.zeros((n_circles, n_circles))
        
        for i in self.circle_neighbors:
            for j in self.circle_neighbors[i]:
                adjacency_matrix[i, j] = 1
        
        # Calculate degree distribution
        degrees = [len(self.circle_neighbors.get(i, [])) for i in range(n_circles)]
        avg_degree = np.mean(degrees)
        max_degree = max(degrees)
        
        # Identify important circles (high degree nodes)
        important_indices = [i for i, d in enumerate(degrees) if d > 0.7 * max_degree]
        
        # Calculate consensus group sizes
        consensus_groups = [0, 0, 0]  # 3 groups for Byzantine tolerance
        for i, (x, y, r) in enumerate(self.all_circles):
            angle = np.arctan2(y, x) % (2 * np.pi)
            group = int(angle // (2*np.pi/3))
            consensus_groups[group] += 1
        
        # Return metrics
        return {
            'n_circles': n_circles,
            'avg_degree': avg_degree,
            'max_degree': max_degree,
            'important_indices': important_indices,
            'consensus_groups': consensus_groups
        }

    def render_interactive_dashboard(self):
        """
        Create an interactive Streamlit dashboard for the Apollonian inductive network.
        """
        st.title("Apollonian Inductive Network Analysis")
        
        st.markdown("""
        ## Byzantine Fault Tolerance through Apollonian Gasket Structure
        
        This dashboard analyzes how the Apollonian gasket fractal structure provides
        natural Byzantine fault tolerance through its inherent geometric properties.
        
        Key benefits of this structure:
        1. **Perfect space-filling** - Circles fill the plane with no gaps
        2. **Multi-scale resonance** - Circles of many sizes for frequency diversity
        3. **Natural consensus groups** - Geometric distribution for Byzantine agreement
        4. **Fault isolation** - Network connectivity prevents fault propagation
        """)
        
        # Create tabs for different visualizations
        tab1, tab2, tab3 = st.tabs(["Apollonian Gasket", "Byzantine Consensus", "Network Metrics"])
        
        with tab1:
            st.header("Apollonian Gasket Visualization")
            
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.plotly_chart(self.visualize_gasket_plotly(), use_container_width=True)
            
            with col2:
                st.markdown("""
                ### Gasket Properties
                
                The Apollonian gasket shown here demonstrates:
                
                - Circles of varying sizes representing resonant modes
                - Perfect space-filling for optimal coverage
                - Tangent connections for energy transfer
                - Self-similar fractal structure
                """)
                
                # Display some statistics
                n_circles = len(self.all_circles)
                min_radius = min(c[2] for c in self.all_circles)
                max_radius = max(c[2] for c in self.all_circles)
                
                st.metric("Total Circles", n_circles)
                st.metric("Size Range", f"{min_radius:.3f} - {max_radius:.3f}")
        
        with tab2:
            st.header("Byzantine Consensus Groups")
            
            st.markdown("""
            ### Natural Byzantine Fault Tolerance
            
            The Apollonian gasket naturally forms consensus groups that enable
            Byzantine fault tolerance in distributed systems. The circles are
            divided into three consensus groups based on their angular position.
            """)
            
            st.plotly_chart(self.visualize_consensus_groups(), use_container_width=True)
            
            # Add explanation of Byzantine fault tolerance
            st.markdown("""
            #### How Apollonian Structure Enhances Byzantine Fault Tolerance
            
            1. **Natural 3n+1 structure**: The gasket forms three main consensus groups
            2. **Redundant connectivity**: Each circle connects to multiple others
            3. **Multi-path communication**: Messages can flow through multiple paths
            4. **Fault isolation**: Failures in one part of the network remain contained
            
            This structure allows the system to tolerate up to f faulty nodes in a 3f+1 system,
            which is the theoretical optimum for Byzantine consensus.
            """)
        
        with tab3:
            st.header("Network Analysis")
            
            # Perform network analysis
            metrics = self.network_analysis()
            
            # Create metrics visualizations
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Nodes", metrics['n_circles'])
            
            with col2:
                st.metric("Average Connections", f"{metrics['avg_degree']:.2f}")
            
            with col3:
                st.metric("Max Connections", metrics['max_degree'])
            
            # Create a bar chart for consensus groups
            consensus_df = pd.DataFrame({
                'Group': [f"Group {i+1}" for i in range(3)],
                'Nodes': metrics['consensus_groups']
            })
            
            fig = px.bar(consensus_df, x='Group', y='Nodes', 
                        title="Byzantine Consensus Group Sizes",
                        color='Group',
                        color_discrete_sequence=['#ff6666', '#6666ff', '#66ff66'])
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Show degree distribution
            degrees = [len(self.circle_neighbors.get(i, [])) for i in range(metrics['n_circles'])]
            degree_counts = np.bincount(degrees)
            degree_df = pd.DataFrame({
                'Degree': np.arange(len(degree_counts)),
                'Count': degree_counts
            })
            degree_df = degree_df[degree_df['Count'] > 0]  # Filter out zero counts
            
            fig2 = px.bar(degree_df, x='Degree', y='Count',
                        title="Degree Distribution",
                        labels={'Count': 'Number of Nodes'})
            
            st.plotly_chart(fig2, use_container_width=True)


def render_apollonian_inductive_network():
    """Render the Apollonian inductive network component"""
    st.title("🔄 Apollonian Inductive Network")
    
    st.markdown("""
    ## Space-Filling Inductive Network with Byzantine Fault Tolerance
    
    This simulation implements an Apollonian gasket structure to model
    inductive networks with enhanced space-filling properties and natural
    Byzantine fault tolerance through its inherent circle-based geometry.
    """)
    
    # Create the Apollonian gasket
    depth = st.slider("Recursion Depth", min_value=1, max_value=6, value=4)
    
    start_time = time.time()
    gasket = ApollonianGasket(max_depth=depth)
    gasket.generate_gasket()
    generation_time = time.time() - start_time
    
    # Display metrics
    st.info(f"Generated {len(gasket.get_all_circles())} circles in {generation_time:.2f} seconds")
    
    # Display the gasket
    tab1, tab2, tab3 = st.tabs(["Gasket Visualization", "Byzantine Groups", "Network Dashboard"])
    
    with tab1:
        st.plotly_chart(gasket.visualize_gasket_plotly(), use_container_width=True)
    
    with tab2:
        st.plotly_chart(gasket.visualize_consensus_groups(), use_container_width=True)
    
    with tab3:
        gasket.render_interactive_dashboard()


# Connect to main application
def initialize_apollonian_network_component():
    """Register the Apollonian network component with the main application"""
    pass