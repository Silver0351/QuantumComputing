"""
Citation Network - System for creating and analyzing cross-references between components

This module provides a citation network system that tracks relationships between
different components of the system, creating a knowledge graph that can be used
for simulation permutations and facilitating AI understanding of component
relationships.
"""

import os
import json
import time
import datetime
import random
import hashlib
import math
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

class Citation:
    """
    Represents a citation between components, capturing the relationship between
    them and the nature of the reference.
    """
    
    def __init__(self, source, target, citation_type, context=None, page_number=None):
        """
        Initialize a new citation
        
        Args:
            source: Source component making the citation
            target: Target component being cited
            citation_type: Type of citation (e.g., mathematical, theoretical, notational, conceptual)
            context: Optional context or quote showing why the citation exists
            page_number: Optional page or section number in the target
        """
        self.id = hashlib.md5(f"{source}:{target}:{citation_type}:{time.time()}".encode()).hexdigest()[:12]
        self.source = source
        self.target = target
        self.citation_type = citation_type
        self.context = context
        self.page_number = page_number
        self.timestamp = time.time()
        self.creation_date = datetime.datetime.fromtimestamp(self.timestamp).strftime("%Y-%m-%d %H:%M:%S")
        self.strength = 1.0  # Initial strength (can be reinforced)
    
    def to_dict(self):
        """Convert the citation to a dictionary for storage/visualization"""
        return {
            "id": self.id,
            "source": self.source,
            "target": self.target,
            "citation_type": self.citation_type,
            "context": self.context,
            "page_number": self.page_number,
            "timestamp": self.timestamp,
            "creation_date": self.creation_date,
            "strength": self.strength
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Citation from a dictionary"""
        citation = cls(
            source=data["source"],
            target=data["target"],
            citation_type=data["citation_type"],
            context=data.get("context"),
            page_number=data.get("page_number")
        )
        citation.id = data["id"]
        citation.timestamp = data["timestamp"]
        citation.creation_date = data["creation_date"]
        citation.strength = data["strength"]
        return citation

class CitationNetwork:
    """
    Represents a network of citations between components, forming a knowledge graph
    that can be analyzed for component relationships and simulation structures.
    """
    
    def __init__(self):
        """Initialize a new citation network"""
        self.citations = []
        self.components = set()
        self.citation_types = {
            "mathematical": {"color": "#FF9900", "weight": 3},  # Orange
            "theoretical": {"color": "#3366FF", "weight": 2},   # Blue
            "notational": {"color": "#33CC33", "weight": 2},    # Green
            "conceptual": {"color": "#CC66FF", "weight": 1}     # Purple
        }
        self.load_network()
    
    def add_citation(self, source, target, citation_type, context=None, page_number=None):
        """
        Add a citation to the network
        
        Args:
            source: Source component making the citation
            target: Target component being cited
            citation_type: Type of citation (must be one of the predefined types)
            context: Optional context or quote showing why the citation exists
            page_number: Optional page or section number in the target
            
        Returns:
            citation_id: ID of the created citation
        """
        # Validate citation type
        if citation_type not in self.citation_types:
            raise ValueError(f"Citation type must be one of: {', '.join(self.citation_types.keys())}")
        
        # Create citation
        citation = Citation(source, target, citation_type, context, page_number)
        
        # Add to network
        self.citations.append(citation)
        self.components.add(source)
        self.components.add(target)
        
        # Save network
        self.save_network()
        
        return citation.id
    
    def remove_citation(self, citation_id):
        """
        Remove a citation from the network
        
        Args:
            citation_id: ID of the citation to remove
            
        Returns:
            success: Whether the removal was successful
        """
        initial_count = len(self.citations)
        self.citations = [c for c in self.citations if c.id != citation_id]
        
        # Check if a citation was removed
        success = len(self.citations) < initial_count
        
        if success:
            # Recalculate components
            self.components = set()
            for citation in self.citations:
                self.components.add(citation.source)
                self.components.add(citation.target)
            
            # Save network
            self.save_network()
        
        return success
    
    def reinforce_citation(self, citation_id, increment=0.1):
        """
        Reinforce a citation by increasing its strength
        
        Args:
            citation_id: ID of the citation to reinforce
            increment: Amount to increase the strength by
            
        Returns:
            new_strength: New strength value, or None if citation not found
        """
        for citation in self.citations:
            if citation.id == citation_id:
                citation.strength = min(2.0, citation.strength + increment)
                self.save_network()
                return citation.strength
        
        return None
    
    def get_citations_for_component(self, component_name, as_source=True, as_target=True):
        """
        Get citations for a specific component
        
        Args:
            component_name: Name of the component
            as_source: Include citations where the component is the source
            as_target: Include citations where the component is the target
            
        Returns:
            citations: List of citations involving the component
        """
        results = []
        
        for citation in self.citations:
            if (as_source and citation.source == component_name) or (as_target and citation.target == component_name):
                results.append(citation)
        
        return results
    
    def get_related_components(self, component_name, max_distance=1):
        """
        Get components related to a specific component
        
        Args:
            component_name: Name of the component
            max_distance: Maximum distance in the citation network
            
        Returns:
            related: Dictionary of related components and their relationships
        """
        # Create a directed graph
        G = self._create_graph()
        
        if component_name not in G:
            return {}
        
        # Get components within max_distance
        related = {}
        for target in G.nodes():
            if target == component_name:
                continue
            
            # Check if there's a path from component to target within max_distance
            paths_to = []
            paths_from = []
            
            # Find paths from component to target
            try:
                for path in nx.all_simple_paths(G, component_name, target, cutoff=max_distance):
                    citation_types = []
                    for i in range(len(path) - 1):
                        edge_data = G.get_edge_data(path[i], path[i+1])
                        citation_types.extend([c["citation_type"] for c in edge_data.values()])
                    
                    paths_to.append({
                        "path": path,
                        "length": len(path) - 1,
                        "citation_types": list(set(citation_types))
                    })
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                pass
            
            # Find paths from target to component
            try:
                for path in nx.all_simple_paths(G, target, component_name, cutoff=max_distance):
                    citation_types = []
                    for i in range(len(path) - 1):
                        edge_data = G.get_edge_data(path[i], path[i+1])
                        citation_types.extend([c["citation_type"] for c in edge_data.values()])
                    
                    paths_from.append({
                        "path": path,
                        "length": len(path) - 1,
                        "citation_types": list(set(citation_types))
                    })
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                pass
            
            if paths_to or paths_from:
                related[target] = {
                    "paths_to": paths_to,
                    "paths_from": paths_from
                }
        
        return related
    
    def get_citation_chains(self, min_length=2, max_length=5):
        """
        Get chains of citations that form meaningful sequences
        
        Args:
            min_length: Minimum length of chains to find
            max_length: Maximum length of chains to find
            
        Returns:
            chains: List of citation chains
        """
        # Create a directed graph
        G = self._create_graph()
        
        # Find all simple paths of desired lengths
        chains = []
        
        for source in G.nodes():
            for target in G.nodes():
                if source == target:
                    continue
                
                try:
                    for path in nx.all_simple_paths(G, source, target, cutoff=max_length):
                        if len(path) >= min_length + 1:  # +1 because path includes nodes, not edges
                            # Extract citation types along the path
                            citation_types = []
                            citations = []
                            
                            for i in range(len(path) - 1):
                                edge_data = G.get_edge_data(path[i], path[i+1])
                                for key, data in edge_data.items():
                                    citation_types.append(data["citation_type"])
                                    citations.append(data["id"])
                            
                            chains.append({
                                "path": path,
                                "length": len(path) - 1,
                                "citation_types": citation_types,
                                "citation_ids": citations
                            })
                except (nx.NetworkXNoPath, nx.NodeNotFound):
                    pass
        
        return chains
    
    def get_most_cited_components(self, limit=10):
        """
        Get the most frequently cited components
        
        Args:
            limit: Maximum number of components to return
            
        Returns:
            components: List of components and their citation counts
        """
        # Count citations for each component
        citation_counts = {}
        
        for citation in self.citations:
            citation_counts[citation.target] = citation_counts.get(citation.target, 0) + 1
        
        # Sort by count
        sorted_components = sorted(citation_counts.items(), key=lambda x: x[1], reverse=True)
        
        # Return top N
        return sorted_components[:limit]
    
    def get_citation_type_distribution(self):
        """
        Get the distribution of citation types
        
        Returns:
            distribution: Dictionary of citation type counts
        """
        distribution = {citation_type: 0 for citation_type in self.citation_types}
        
        for citation in self.citations:
            distribution[citation.citation_type] = distribution.get(citation.citation_type, 0) + 1
        
        return distribution
    
    def generate_learning_recommendations(self, component_name=None, count=5):
        """
        Generate learning recommendations based on the citation network
        
        Args:
            component_name: Optional component context for recommendations
            count: Number of recommendations to generate
            
        Returns:
            recommendations: List of learning recommendations
        """
        recommendations = []
        
        if component_name:
            # Get related components
            related = self.get_related_components(component_name, max_distance=2)
            
            # Create recommendations based on related components
            for target, paths in related.items():
                total_paths = len(paths["paths_to"]) + len(paths["paths_from"])
                citation_types = set()
                
                for path_list in [paths["paths_to"], paths["paths_from"]]:
                    for path in path_list:
                        citation_types.update(path["citation_types"])
                
                recommendations.append({
                    "type": "component_relationship",
                    "source": component_name,
                    "target": target,
                    "strength": total_paths,
                    "citation_types": list(citation_types),
                    "suggestion": f"Study the relationship between {component_name} and {target}, particularly focusing on {', '.join(citation_types)} aspects."
                })
        else:
            # Get most active citation chains
            chains = self.get_citation_chains(min_length=2, max_length=3)
            
            # Sort by unique citation types (more diverse = higher ranking)
            chains.sort(key=lambda x: len(set(x["citation_types"])), reverse=True)
            
            # Create recommendations based on chains
            for chain in chains[:count]:
                path_str = " → ".join(chain["path"])
                types_str = ", ".join(set(chain["citation_types"]))
                recommendations.append({
                    "type": "citation_chain",
                    "path": chain["path"],
                    "citation_types": list(set(chain["citation_types"])),
                    "suggestion": f"Study the concept flow: {path_str}, focusing on {types_str} relationships."
                })
        
        # Sort recommendations by strength/diversity and return top N
        if component_name:
            recommendations.sort(key=lambda x: x["strength"], reverse=True)
        else:
            recommendations.sort(key=lambda x: len(x["citation_types"]), reverse=True)
        
        return recommendations[:count]
    
    def generate_permutation_seeds(self, count=5):
        """
        Generate permutation seeds for simulations based on citation patterns
        
        Args:
            count: Number of permutation seeds to generate
            
        Returns:
            seeds: List of permutation seeds
        """
        seeds = []
        
        # Get citation chains as the basis for permutations
        chains = self.get_citation_chains(min_length=2, max_length=4)
        
        if not chains:
            return seeds
        
        # Shuffle chains to introduce randomness
        random.shuffle(chains)
        
        # Create seeds from different permutation strategies
        strategies = [
            # Strategy 1: Direct path
            lambda chain: {
                "components": chain["path"],
                "citation_types": chain["citation_types"],
                "strategy": "direct_path",
                "description": f"Sequential progression through {' → '.join(chain['path'])}",
                "permutation_string": "->".join(chain["path"]) + ":" + "|".join(chain["citation_types"])
            },
            
            # Strategy 2: Reverse path
            lambda chain: {
                "components": list(reversed(chain["path"])),
                "citation_types": list(reversed(chain["citation_types"])),
                "strategy": "reverse_path",
                "description": f"Reverse progression through {' → '.join(reversed(chain['path']))}",
                "permutation_string": "->".join(reversed(chain["path"])) + ":" + "|".join(reversed(chain["citation_types"]))
            },
            
            # Strategy 3: Focus on core component
            lambda chain: {
                "components": [chain["path"][len(chain["path"])//2]] * 3,
                "citation_types": list(set(chain["citation_types"])),
                "strategy": "core_focus",
                "description": f"Deep focus on {chain['path'][len(chain['path'])//2]}",
                "permutation_string": chain["path"][len(chain["path"])//2] + "*3:" + "|".join(set(chain["citation_types"]))
            },
            
            # Strategy 4: Cross-reference
            lambda chain: {
                "components": [chain["path"][0], chain["path"][-1], chain["path"][0]],
                "citation_types": list(set(chain["citation_types"])),
                "strategy": "cross_reference",
                "description": f"Cross-reference between {chain['path'][0]} and {chain['path'][-1]}",
                "permutation_string": f"{chain['path'][0]}->{chain['path'][-1]}->{chain['path'][0]}:" + "|".join(set(chain["citation_types"]))
            },
            
            # Strategy 5: Interleaved progression
            lambda chain: {
                "components": [c for pair in zip(chain["path"], reversed(chain["path"])) for c in pair][:len(chain["path"])],
                "citation_types": chain["citation_types"],
                "strategy": "interleaved",
                "description": f"Interleaved progression through {chain['path'][0]} and {chain['path'][-1]}",
                "permutation_string": "interleave(" + ",".join(chain["path"]) + "):" + "|".join(chain["citation_types"])
            }
        ]
        
        # Generate seeds using different strategies
        for i, chain in enumerate(chains):
            if len(seeds) >= count:
                break
            
            # Choose a strategy based on chain characteristics
            strategy_index = i % len(strategies)
            strategy = strategies[strategy_index]
            
            try:
                seed = strategy(chain)
                seeds.append(seed)
            except Exception:
                # Skip if the strategy can't be applied to this chain
                continue
        
        return seeds
    
    def analyze_component_relationships(self, component_name):
        """
        Perform a deep analysis of a component's relationships in the network
        
        Args:
            component_name: Name of the component to analyze
            
        Returns:
            analysis: Dictionary of analysis results
        """
        # Get citations for this component
        citations_as_source = [c for c in self.citations if c.source == component_name]
        citations_as_target = [c for c in self.citations if c.target == component_name]
        
        # Count citation types
        outgoing_types = {}
        for citation in citations_as_source:
            outgoing_types[citation.citation_type] = outgoing_types.get(citation.citation_type, 0) + 1
        
        incoming_types = {}
        for citation in citations_as_target:
            incoming_types[citation.citation_type] = incoming_types.get(citation.citation_type, 0) + 1
        
        # Identify top citing and cited components
        citing_components = {}
        for citation in citations_as_target:
            citing_components[citation.source] = citing_components.get(citation.source, 0) + 1
        
        cited_components = {}
        for citation in citations_as_source:
            cited_components[citation.target] = cited_components.get(citation.target, 0) + 1
        
        # Create centrality analysis
        G = self._create_graph()
        centrality = {}
        
        if component_name in G:
            try:
                # Calculate various centrality measures
                degree_centrality = nx.degree_centrality(G)
                closeness_centrality = nx.closeness_centrality(G)
                betweenness_centrality = nx.betweenness_centrality(G)
                
                centrality = {
                    "degree": degree_centrality.get(component_name, 0),
                    "closeness": closeness_centrality.get(component_name, 0),
                    "betweenness": betweenness_centrality.get(component_name, 0)
                }
            except:
                # If any centrality measure fails, use empty centrality
                pass
        
        # Identify citation bridges (components that connect this one to others)
        bridges = set()
        for citation1 in citations_as_source:
            for citation2 in self.citations:
                if citation2.source == citation1.target and citation2.target != component_name:
                    bridges.add(citation1.target)
        
        # Return the analysis
        return {
            "component": component_name,
            "outgoing_citations": len(citations_as_source),
            "incoming_citations": len(citations_as_target),
            "outgoing_types": outgoing_types,
            "incoming_types": incoming_types,
            "top_citing_components": sorted(citing_components.items(), key=lambda x: x[1], reverse=True)[:5],
            "top_cited_components": sorted(cited_components.items(), key=lambda x: x[1], reverse=True)[:5],
            "centrality": centrality,
            "bridges": list(bridges)
        }
    
    def save_network(self):
        """Save the citation network to a file"""
        # Ensure data directory exists
        os.makedirs("./data/citations", exist_ok=True)
        
        # Save as JSON
        data = {
            "citations": [citation.to_dict() for citation in self.citations],
            "components": list(self.components),
            "citation_types": self.citation_types
        }
        
        with open("./data/citations/network.json", "w") as f:
            json.dump(data, f, indent=2)
    
    def load_network(self):
        """Load the citation network from a file"""
        try:
            # Ensure data directory exists
            os.makedirs("./data/citations", exist_ok=True)
            
            # Try to load existing network
            network_path = "./data/citations/network.json"
            if os.path.exists(network_path):
                with open(network_path, "r") as f:
                    data = json.load(f)
                
                # Load citations
                self.citations = [Citation.from_dict(c) for c in data.get("citations", [])]
                
                # Load components
                self.components = set(data.get("components", []))
                
                # Load citation types
                if "citation_types" in data:
                    self.citation_types = data["citation_types"]
            
            return True
        except Exception as e:
            print(f"Error loading citation network: {e}")
            return False
    
    def _create_graph(self):
        """Create a NetworkX graph from the citations"""
        G = nx.MultiDiGraph()
        
        # Add nodes
        for component in self.components:
            G.add_node(component)
        
        # Add edges
        for citation in self.citations:
            G.add_edge(
                citation.source, 
                citation.target, 
                key=citation.id,
                id=citation.id,
                citation_type=citation.citation_type,
                strength=citation.strength,
                color=self.citation_types[citation.citation_type]["color"],
                weight=self.citation_types[citation.citation_type]["weight"] * citation.strength
            )
        
        return G
    
    def visualize_network(self, fig_size=(12, 8)):
        """
        Visualize the citation network
        
        Args:
            fig_size: Size of the figure (width, height)
            
        Returns:
            fig: matplotlib figure object
        """
        G = self._create_graph()
        
        # Create figure
        fig, ax = plt.subplots(figsize=fig_size)
        
        # Set layout
        pos = nx.spring_layout(G, seed=42)
        
        # Draw nodes
        nx.draw_networkx_nodes(G, pos, node_size=500, node_color="skyblue", alpha=0.8, ax=ax)
        
        # Draw edges grouped by type
        for citation_type, style in self.citation_types.items():
            # Get edges of this type
            edges = [(u, v, k) for u, v, k, d in G.edges(data=True, keys=True) if d["citation_type"] == citation_type]
            
            if edges:
                nx.draw_networkx_edges(
                    G, pos, 
                    edgelist=edges, 
                    width=style["weight"],
                    edge_color=style["color"],
                    alpha=0.6,
                    ax=ax
                )
        
        # Draw labels
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold", ax=ax)
        
        # Set title and remove axis
        ax.set_title("Citation Network")
        ax.axis("off")
        
        return fig

# Singleton instance
_citation_network = None

def get_citation_network():
    """
    Get the citation network instance
    
    Returns:
        network: CitationNetwork instance
    """
    global _citation_network
    
    if _citation_network is None:
        _citation_network = CitationNetwork()
    
    return _citation_network

def render_citation_network():
    """Render the Citation Network interface"""
    st.title("🔗 Citation Network")
    
    # Get citation network
    network = get_citation_network()
    
    # Display tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Network Overview", 
        "Component Analysis", 
        "Simulation Permutations",
        "Citation Management"
    ])
    
    # Network Overview tab
    with tab1:
        render_network_overview(network)
    
    # Component Analysis tab
    with tab2:
        render_component_analysis(network)
    
    # Simulation Permutations tab
    with tab3:
        render_simulation_permutations(network)
    
    # Citation Management tab
    with tab4:
        render_citation_management(network)

def render_network_overview(network):
    """Render the Network Overview section"""
    st.header("Network Overview")
    
    # Display summary statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Components", len(network.components))
    
    with col2:
        st.metric("Citations", len(network.citations))
    
    with col3:
        citation_chains = network.get_citation_chains()
        st.metric("Citation Chains", len(citation_chains))
    
    with col4:
        # Calculate network density
        if len(network.components) > 1:
            max_citations = len(network.components) * (len(network.components) - 1)
            density = len(network.citations) / max_citations
            st.metric("Network Density", f"{density:.1%}")
        else:
            st.metric("Network Density", "N/A")
    
    # Network visualization
    st.subheader("Network Visualization")
    
    if not network.citations:
        st.info("No citations have been created yet. Add citations to see the network visualization.")
        return
    
    # Create network visualization
    fig = network.visualize_network()
    st.pyplot(fig)
    
    # Citation type distribution
    st.subheader("Citation Type Distribution")
    
    distribution = network.get_citation_type_distribution()
    
    # Create a horizontal bar chart
    distribution_df = pd.DataFrame([
        {"type": citation_type, "count": count, "color": network.citation_types[citation_type]["color"]}
        for citation_type, count in distribution.items()
    ])
    
    if not distribution_df.empty:
        fig, ax = plt.subplots(figsize=(10, 4))
        bars = ax.barh(distribution_df["type"], distribution_df["count"], color=distribution_df["color"])
        
        ax.set_xlabel("Count")
        ax.set_ylabel("Citation Type")
        ax.set_title("Citation Type Distribution")
        
        # Add count labels
        for bar in bars:
            width = bar.get_width()
            ax.text(
                width + 0.1, 
                bar.get_y() + bar.get_height()/2,
                str(int(width)),
                ha="left", 
                va="center"
            )
        
        st.pyplot(fig)
    else:
        st.info("No citation type distribution data available.")
    
    # Most cited components
    st.subheader("Most Cited Components")
    
    most_cited = network.get_most_cited_components()
    
    if most_cited:
        most_cited_df = pd.DataFrame(most_cited, columns=["Component", "Citations"])
        
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.barh(most_cited_df["Component"], most_cited_df["Citations"], color="skyblue")
        
        ax.set_xlabel("Citations")
        ax.set_ylabel("Component")
        ax.set_title("Most Cited Components")
        
        # Add count labels
        for bar in bars:
            width = bar.get_width()
            ax.text(
                width + 0.1, 
                bar.get_y() + bar.get_height()/2,
                str(int(width)),
                ha="left", 
                va="center"
            )
        
        st.pyplot(fig)
    else:
        st.info("No citation data available for components.")

def render_component_analysis(network):
    """Render the Component Analysis section"""
    st.header("Component Analysis")
    
    if not network.components:
        st.info("No components have been added to the citation network yet.")
        return
    
    # Component selection
    component_name = st.selectbox("Select Component", sorted(network.components))
    
    if component_name:
        # Get component analysis
        analysis = network.analyze_component_relationships(component_name)
        
        # Display analysis
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Citation Metrics")
            st.metric("Outgoing Citations", analysis["outgoing_citations"])
            st.metric("Incoming Citations", analysis["incoming_citations"])
            
            # Network centrality
            st.subheader("Network Centrality")
            for measure, value in analysis["centrality"].items():
                st.metric(f"{measure.capitalize()} Centrality", f"{value:.3f}")
        
        with col2:
            # Visualization of citation types
            st.subheader("Citation Types")
            
            outgoing_df = pd.DataFrame([
                {"type": t, "count": c, "direction": "Outgoing"}
                for t, c in analysis["outgoing_types"].items()
            ])
            
            incoming_df = pd.DataFrame([
                {"type": t, "count": c, "direction": "Incoming"}
                for t, c in analysis["incoming_types"].items()
            ])
            
            df = pd.concat([outgoing_df, incoming_df])
            
            if not df.empty:
                fig, ax = plt.subplots(figsize=(8, 6))
                
                # Group by citation type and direction
                grouped = df.groupby(["type", "direction"]).sum().reset_index()
                
                # Create the grouped bar chart
                bars = ax.bar(
                    [f"{row['type']} ({row['direction']})" for _, row in grouped.iterrows()],
                    grouped["count"],
                    color=[network.citation_types[row["type"]]["color"] for _, row in grouped.iterrows()]
                )
                
                ax.set_xlabel("Citation Type")
                ax.set_ylabel("Count")
                ax.set_title(f"Citation Types for {component_name}")
                
                # Rotate x-axis labels
                plt.xticks(rotation=45, ha="right")
                
                # Add count labels
                for bar in bars:
                    height = bar.get_height()
                    ax.text(
                        bar.get_x() + bar.get_width()/2, 
                        height + 0.1,
                        str(int(height)),
                        ha="center", 
                        va="bottom"
                    )
                
                fig.tight_layout()
                st.pyplot(fig)
            else:
                st.info("No citation type data available for this component.")
        
        # Top citing and cited components
        st.subheader("Related Components")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Top Components Citing This**")
            if analysis["top_citing_components"]:
                for comp, count in analysis["top_citing_components"]:
                    st.markdown(f"- {comp} ({count} citations)")
            else:
                st.info("No components cite this one.")
        
        with col2:
            st.markdown("**Top Components Cited by This**")
            if analysis["top_cited_components"]:
                for comp, count in analysis["top_cited_components"]:
                    st.markdown(f"- {comp} ({count} citations)")
            else:
                st.info("This component doesn't cite any others.")
        
        # Citation bridges
        st.subheader("Citation Bridges")
        if analysis["bridges"]:
            st.markdown("These components serve as bridges connecting this component to others:")
            for bridge in analysis["bridges"]:
                st.markdown(f"- {bridge}")
        else:
            st.info("No citation bridges found for this component.")
        
        # Related components
        st.subheader("Component Relationships")
        related = network.get_related_components(component_name, max_distance=2)
        
        if related:
            # Create a table of relationships
            relationship_data = []
            
            for target, paths in related.items():
                total_paths = len(paths["paths_to"]) + len(paths["paths_from"])
                citation_types = set()
                
                for path_list in [paths["paths_to"], paths["paths_from"]]:
                    for path in path_list:
                        citation_types.update(path["citation_types"])
                
                relationship_data.append({
                    "Target": target,
                    "Paths": total_paths,
                    "Citation Types": ", ".join(citation_types),
                    "Direction": "Bidirectional" if paths["paths_to"] and paths["paths_from"] else 
                                "Outgoing" if paths["paths_to"] else "Incoming"
                })
            
            # Convert to DataFrame and display
            relationship_df = pd.DataFrame(relationship_data)
            st.dataframe(relationship_df)
        else:
            st.info("No relationships found for this component.")
        
        # Learning recommendations
        st.subheader("Learning Recommendations")
        recommendations = network.generate_learning_recommendations(component_name)
        
        if recommendations:
            for i, rec in enumerate(recommendations):
                st.markdown(f"{i+1}. {rec['suggestion']}")
        else:
            st.info("No learning recommendations available for this component.")

def render_simulation_permutations(network):
    """Render the Simulation Permutations section"""
    st.header("Simulation Permutations")
    
    st.markdown("""
    This section generates permutation seeds based on citation patterns in the network.
    These seeds can be used to structure simulation permutations for AI training and
    response generation.
    """)
    
    # Generate permutation seeds
    st.subheader("Permutation Seeds")
    
    if not network.citations:
        st.info("No citations have been created yet. Add citations to generate permutation seeds.")
        return
    
    # Permutation count selection
    count = st.slider("Number of Permutation Seeds", min_value=3, max_value=10, value=5)
    
    # Generate seeds
    seeds = network.generate_permutation_seeds(count=count)
    
    if not seeds:
        st.warning("Unable to generate permutation seeds. Try adding more citations to the network.")
        return
    
    # Display seeds
    for i, seed in enumerate(seeds):
        with st.expander(f"Permutation Seed {i+1}: {seed['strategy'].replace('_', ' ').title()}"):
            st.markdown(f"**Description:** {seed['description']}")
            st.markdown(f"**Components:** {' → '.join(seed['components'])}")
            st.markdown(f"**Citation Types:** {', '.join(seed['citation_types'])}")
            st.markdown(f"**Permutation String:** `{seed['permutation_string']}`")
            
            # Add a button to copy the permutation string
            if st.button(f"Copy Permutation String {i+1}", key=f"copy_perm_{i}"):
                st.code(seed['permutation_string'])
                st.success("Permutation string copied to clipboard!")
    
    # Citation chains
    st.subheader("Citation Chains")
    
    chains = network.get_citation_chains()
    
    if chains:
        # Sort chains by length (descending)
        chains.sort(key=lambda x: x["length"], reverse=True)
        
        # Display top chains
        for i, chain in enumerate(chains[:5]):
            with st.expander(f"Citation Chain {i+1} (Length: {chain['length']})"):
                st.markdown(f"**Path:** {' → '.join(chain['path'])}")
                st.markdown(f"**Citation Types:** {', '.join(set(chain['citation_types']))}")
    else:
        st.info("No citation chains found in the network.")
    
    # General learning recommendations
    st.subheader("Learning Recommendations")
    
    recommendations = network.generate_learning_recommendations(count=5)
    
    if recommendations:
        for i, rec in enumerate(recommendations):
            st.markdown(f"{i+1}. {rec['suggestion']}")
    else:
        st.info("No learning recommendations available.")

def render_citation_management(network):
    """Render the Citation Management section"""
    st.header("Citation Management")
    
    # Create tabs for different management functions
    tab1, tab2, tab3 = st.tabs(["Add Citation", "View Citations", "Edit Citations"])
    
    # Add Citation tab
    with tab1:
        st.subheader("Add New Citation")
        
        # Create two columns for source/target selection
        col1, col2 = st.columns(2)
        
        with col1:
            # Component list with option to add new
            existing_components = sorted(list(network.components))
            source_type = st.radio("Source Component", ["Existing", "New"], horizontal=True)
            
            if source_type == "Existing" and existing_components:
                source = st.selectbox("Select Source Component", existing_components, key="source_existing")
            else:
                source = st.text_input("Enter Source Component Name", key="source_new")
        
        with col2:
            target_type = st.radio("Target Component", ["Existing", "New"], horizontal=True)
            
            if target_type == "Existing" and existing_components:
                target = st.selectbox("Select Target Component", existing_components, key="target_existing")
            else:
                target = st.text_input("Enter Target Component Name", key="target_new")
        
        # Citation type selection
        citation_type = st.selectbox("Citation Type", list(network.citation_types.keys()))
        
        # Additional fields
        context = st.text_area("Citation Context (optional)", placeholder="Enter additional context or direct quotes...")
        page_number = st.text_input("Page/Section Reference (optional)", placeholder="E.g., Section 3.2")
        
        # Add button
        if st.button("Add Citation"):
            if source and target:
                try:
                    citation_id = network.add_citation(source, target, citation_type, context, page_number)
                    st.success(f"Citation added successfully with ID: {citation_id}")
                except ValueError as e:
                    st.error(f"Error adding citation: {str(e)}")
            else:
                st.warning("Please provide both source and target components.")
    
    # View Citations tab
    with tab2:
        st.subheader("View Citations")
        
        if not network.citations:
            st.info("No citations have been created yet.")
            return
        
        # Filter options
        filter_options = st.multiselect(
            "Filter by Citation Type",
            options=list(network.citation_types.keys()),
            default=list(network.citation_types.keys())
        )
        
        # Component filter
        component_filter = st.selectbox(
            "Filter by Component",
            ["All Components"] + sorted(list(network.components))
        )
        
        # Direction filter (if component filter is active)
        direction_filter = "Both"
        if component_filter != "All Components":
            direction_filter = st.radio(
                "Citation Direction",
                ["Both", "Outgoing", "Incoming"],
                horizontal=True
            )
        
        # Filter citations
        filtered_citations = []
        for citation in network.citations:
            # Apply type filter
            if citation.citation_type not in filter_options:
                continue
            
            # Apply component filter
            if component_filter != "All Components":
                if direction_filter == "Outgoing" and citation.source != component_filter:
                    continue
                elif direction_filter == "Incoming" and citation.target != component_filter:
                    continue
                elif direction_filter == "Both" and citation.source != component_filter and citation.target != component_filter:
                    continue
            
            filtered_citations.append(citation)
        
        # Display filtered citations
        if filtered_citations:
            for citation in filtered_citations:
                with st.expander(f"{citation.source} → {citation.target} ({citation.citation_type})"):
                    st.markdown(f"**ID:** `{citation.id}`")
                    st.markdown(f"**Type:** {citation.citation_type}")
                    st.markdown(f"**Created:** {citation.creation_date}")
                    st.markdown(f"**Strength:** {citation.strength:.1f}")
                    
                    if citation.context:
                        st.markdown(f"**Context:** {citation.context}")
                    
                    if citation.page_number:
                        st.markdown(f"**Page/Section:** {citation.page_number}")
        else:
            st.info("No citations match the current filters.")
    
    # Edit Citations tab
    with tab3:
        st.subheader("Edit Citations")
        
        if not network.citations:
            st.info("No citations have been created yet.")
            return
        
        # Create a dictionary of citations for easy reference
        citation_dict = {c.id: c for c in network.citations}
        
        # Create a selection for editing
        citation_options = [f"{c.source} → {c.target} ({c.citation_type})" for c in network.citations]
        citation_map = {citation_options[i]: network.citations[i] for i in range(len(network.citations))}
        
        selected_citation_str = st.selectbox("Select Citation to Edit", citation_options)
        selected_citation = citation_map[selected_citation_str]
        
        # Display selected citation details
        st.markdown(f"**ID:** `{selected_citation.id}`")
        st.markdown(f"**Type:** {selected_citation.citation_type}")
        st.markdown(f"**Created:** {selected_citation.creation_date}")
        
        # Editing options
        edit_options = st.radio("Edit Options", ["Reinforce Citation", "Remove Citation"], horizontal=True)
        
        if edit_options == "Reinforce Citation":
            # Allow reinforcing the citation
            current_strength = selected_citation.strength
            st.metric("Current Strength", f"{current_strength:.1f}")
            
            if st.button("Reinforce Citation"):
                new_strength = network.reinforce_citation(selected_citation.id)
                if new_strength:
                    st.success(f"Citation reinforced. New strength: {new_strength:.1f}")
                else:
                    st.error("Failed to reinforce citation.")
        
        elif edit_options == "Remove Citation":
            # Allow removing the citation
            if st.button("Remove Citation", type="primary", help="This action cannot be undone"):
                success = network.remove_citation(selected_citation.id)
                if success:
                    st.success("Citation removed successfully.")
                    st.experimental_rerun()
                else:
                    st.error("Failed to remove citation.")