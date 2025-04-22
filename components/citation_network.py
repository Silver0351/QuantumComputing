"""
Citation Network - System for tracking and visualizing citation relationships between components

This module implements a citation network that tracks relationships between system components,
enabling traversal, visualization, and analysis of knowledge flow through the system.
"""

import os
import json
import time
import random
import hashlib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from collections import defaultdict, deque

class Citation:
    """
    Represents a citation relationship between two components
    
    Citations track how components relate to each other, with different
    citation types (mathematical, theoretical, notational, conceptual).
    """
    
    def __init__(self, source, target, citation_type="conceptual", confidence=1.0, description=None):
        """
        Initialize a new citation
        
        Args:
            source: Source component name
            target: Target component name
            citation_type: Type of citation (mathematical, theoretical, notational, conceptual)
            confidence: Confidence level (0-1)
            description: Optional description of the citation relationship
        """
        self.source = source
        self.target = target
        self.citation_type = citation_type
        self.confidence = confidence
        self.description = description
        self.creation_time = time.time()
        self.id = self._generate_id()
    
    def _generate_id(self):
        """Generate a unique ID for the citation"""
        citation_str = f"{self.source}:{self.target}:{self.citation_type}:{self.creation_time}"
        return hashlib.md5(citation_str.encode()).hexdigest()
    
    def to_dict(self):
        """Convert the citation to a dictionary for storage"""
        return {
            "id": self.id,
            "source": self.source,
            "target": self.target,
            "citation_type": self.citation_type,
            "confidence": self.confidence,
            "description": self.description,
            "creation_time": self.creation_time
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a citation from a dictionary"""
        citation = cls(
            source=data["source"],
            target=data["target"],
            citation_type=data["citation_type"],
            confidence=data["confidence"],
            description=data["description"]
        )
        citation.creation_time = data["creation_time"]
        citation.id = data["id"]
        return citation


class CitationNetwork:
    """
    Network of citations between system components
    
    This class tracks and manages citation relationships between components,
    enabling traversal, visualization, and analysis of knowledge flow.
    """
    
    def __init__(self):
        """Initialize a new citation network"""
        self.citations = []
        self.components = set()
        self.type_indices = {
            "mathematical": [],
            "theoretical": [],
            "notational": [],
            "conceptual": []
        }
        self.component_indices = defaultdict(list)
    
    def add_citation(self, source, target, citation_type="conceptual", confidence=1.0, description=None):
        """
        Add a citation to the network
        
        Args:
            source: Source component name
            target: Target component name
            citation_type: Type of citation
            confidence: Confidence level (0-1)
            description: Optional description
            
        Returns:
            citation: Created Citation instance
        """
        # Create the citation
        citation = Citation(source, target, citation_type, confidence, description)
        
        # Add to citations list
        self.citations.append(citation)
        
        # Update components set
        self.components.add(source)
        self.components.add(target)
        
        # Update indices
        self.type_indices[citation_type].append(citation.id)
        self.component_indices[source].append(citation.id)
        self.component_indices[target].append(citation.id)
        
        return citation
    
    def remove_citation(self, citation_id):
        """
        Remove a citation from the network
        
        Args:
            citation_id: ID of the citation to remove
            
        Returns:
            success: Whether the removal was successful
        """
        # Find the citation
        citation = None
        for c in self.citations:
            if c.id == citation_id:
                citation = c
                break
        
        if not citation:
            return False
        
        # Remove from citations list
        self.citations.remove(citation)
        
        # Update indices
        self.type_indices[citation.citation_type].remove(citation.id)
        self.component_indices[citation.source].remove(citation.id)
        self.component_indices[citation.target].remove(citation.id)
        
        # Update components set if needed
        if not self.component_indices[citation.source]:
            self.component_indices.pop(citation.source)
            if not any(citation.source == c.source or citation.source == c.target for c in self.citations):
                self.components.remove(citation.source)
        
        if not self.component_indices[citation.target]:
            self.component_indices.pop(citation.target)
            if not any(citation.target == c.source or citation.target == c.target for c in self.citations):
                self.components.remove(citation.target)
        
        return True
    
    def get_citation(self, citation_id):
        """
        Get a citation by ID
        
        Args:
            citation_id: ID of the citation
            
        Returns:
            citation: Citation instance, or None if not found
        """
        for citation in self.citations:
            if citation.id == citation_id:
                return citation
        return None
    
    def get_citations_by_type(self, citation_type):
        """
        Get citations by type
        
        Args:
            citation_type: Type of citations to get
            
        Returns:
            citations: List of Citation instances
        """
        citation_ids = self.type_indices.get(citation_type, [])
        return [c for c in self.citations if c.id in citation_ids]
    
    def get_citations_by_component(self, component_name, direction="both"):
        """
        Get citations involving a component
        
        Args:
            component_name: Name of the component
            direction: 'incoming', 'outgoing', or 'both'
            
        Returns:
            citations: List of Citation instances
        """
        if direction == "incoming":
            return [c for c in self.citations if c.target == component_name]
        elif direction == "outgoing":
            return [c for c in self.citations if c.source == component_name]
        else:  # both
            return [c for c in self.citations if c.source == component_name or c.target == component_name]
    
    def get_citations_for_component(self, component):
        """
        Get all citations for a specific component formatted for binary/morse indexing
        
        Args:
            component: The component name to get citations for
            
        Returns:
            formatted_citations: List of citation data formatted for indexing
        """
        # Get all citations involving this component
        all_citations = self.get_citations_by_component(component)
        
        # Format for binary/morse indexing
        formatted_citations = []
        for citation in all_citations:
            # Determine if this is incoming or outgoing
            direction = "incoming" if citation.target == component else "outgoing"
            
            # Get the connected component
            connected_component = citation.source if direction == "incoming" else citation.target
            
            # Format the citation data
            formatted_citation = {
                "id": citation.id,
                "component": connected_component,
                "direction": direction,
                "type": citation.citation_type,
                "confidence": citation.confidence,
                "description": citation.description
            }
            
            formatted_citations.append(formatted_citation)
            
        return formatted_citations
    
    def get_citation_path(self, start_component, end_component, max_depth=5):
        """
        Find a citation path between two components
        
        Args:
            start_component: Starting component name
            end_component: Ending component name
            max_depth: Maximum path depth
            
        Returns:
            path: List of Citation instances forming a path, or None if no path found
        """
        if start_component not in self.components or end_component not in self.components:
            return None
        
        # BFS to find path
        visited = set([start_component])
        queue = [(start_component, [])]
        
        while queue and len(queue[0][1]) < max_depth:
            current, path = queue.pop(0)
            
            # Get outgoing citations
            outgoing_citations = [c for c in self.citations if c.source == current]
            
            for citation in outgoing_citations:
                if citation.target == end_component:
                    # Found target
                    return path + [citation]
                
                if citation.target not in visited:
                    visited.add(citation.target)
                    queue.append((citation.target, path + [citation]))
        
        # No path found
        return None
    
    def get_component_network(self, component_name, depth=2):
        """
        Get the network around a component
        
        Args:
            component_name: Name of the central component
            depth: Network depth
            
        Returns:
            network: Dictionary with component network data
        """
        if component_name not in self.components:
            return None
        
        # BFS to find components within depth
        visited = set([component_name])
        queue = [(component_name, 0)]
        
        network_components = {component_name: 0}  # component -> distance
        
        while queue:
            current, distance = queue.pop(0)
            
            if distance >= depth:
                continue
            
            # Get connected components
            connected_citations = self.get_citations_by_component(current)
            
            for citation in connected_citations:
                # Add target if outgoing
                if citation.source == current and citation.target not in visited:
                    visited.add(citation.target)
                    network_components[citation.target] = distance + 1
                    queue.append((citation.target, distance + 1))
                
                # Add source if incoming
                if citation.target == current and citation.source not in visited:
                    visited.add(citation.source)
                    network_components[citation.source] = distance + 1
                    queue.append((citation.source, distance + 1))
        
        # Get all citations within the network
        network_citations = []
        for citation in self.citations:
            if citation.source in network_components and citation.target in network_components:
                network_citations.append(citation)
        
        return {
            "central_component": component_name,
            "depth": depth,
            "components": network_components,
            "citations": [c.to_dict() for c in network_citations]
        }
    
    def save_network(self, filename="citation_network.json"):
        """
        Save the citation network to a file
        
        Args:
            filename: Output filename
            
        Returns:
            success: Whether the save was successful
        """
        data = {
            "citations": [c.to_dict() for c in self.citations],
            "components": list(self.components),
            "timestamp": time.time()
        }
        
        try:
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving citation network: {e}")
            return False
    
    def load_network(self, filename="citation_network.json"):
        """
        Load the citation network from a file
        
        Args:
            filename: Input filename
            
        Returns:
            success: Whether the load was successful
        """
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            
            # Reset current network
            self.citations = []
            self.components = set()
            self.type_indices = {
                "mathematical": [],
                "theoretical": [],
                "notational": [],
                "conceptual": []
            }
            self.component_indices = defaultdict(list)
            
            # Load components
            self.components = set(data["components"])
            
            # Load citations
            for citation_data in data["citations"]:
                citation = Citation.from_dict(citation_data)
                self.citations.append(citation)
                
                # Update indices
                self.type_indices[citation.citation_type].append(citation.id)
                self.component_indices[citation.source].append(citation.id)
                self.component_indices[citation.target].append(citation.id)
            
            return True
        except Exception as e:
            print(f"Error loading citation network: {e}")
            return False
    
    def to_dict(self):
        """Convert the citation network to a dictionary"""
        return {
            "citation_count": len(self.citations),
            "component_count": len(self.components),
            "citations_by_type": {
                type_name: len(citation_ids)
                for type_name, citation_ids in self.type_indices.items()
            },
            "components": list(self.components)
        }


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
        
        # Initialize with some sample citations if the network is empty
        if not _citation_network.citations:
            _initialize_sample_network(_citation_network)
    
    return _citation_network


def _initialize_sample_network(network):
    """Initialize the network with sample citations"""
    # Core components
    core_components = [
        "Musical Calculus Systems",
        "Logarithmic Fractal Gradient",
        "Tesla Pattern Benchmark",
        "Quantum Gravity",
        "Harmonic Gravitational Symphony",
        "Binary/Morse Indexer",
        "Visual Citation Anchors"
    ]
    
    # Add some mathematical citations
    network.add_citation(
        source="Logarithmic Fractal Gradient",
        target="Quantum Gravity",
        citation_type="mathematical",
        confidence=0.95,
        description="Mathematical foundation for logarithmic representation of quantum gravitational fields"
    )
    
    network.add_citation(
        source="Tesla Pattern Benchmark",
        target="Harmonic Gravitational Symphony",
        citation_type="mathematical",
        confidence=0.92,
        description="Tesla oscillation pattern sequence [30, 60, 90] provides mathematical basis for harmonic alignment"
    )
    
    # Add some theoretical citations
    network.add_citation(
        source="Musical Calculus Systems",
        target="Logarithmic Fractal Gradient",
        citation_type="theoretical",
        confidence=0.9,
        description="N·O·D·V quaternary system provides theoretical framework for logarithmic gradient representation"
    )
    
    network.add_citation(
        source="Quantum Gravity",
        target="Harmonic Gravitational Symphony",
        citation_type="theoretical",
        confidence=0.88,
        description="Quantum gravitational theory underpins harmonic gradient alignment in multidimensional space"
    )
    
    # Add some notational citations
    network.add_citation(
        source="Musical Calculus Systems",
        target="Harmonic Gravitational Symphony",
        citation_type="notational",
        confidence=0.85,
        description="N·O·D·V·A·R notation extension provides framework for representing harmonic gravitational fields"
    )
    
    # Add some conceptual citations
    network.add_citation(
        source="Binary/Morse Indexer",
        target="Visual Citation Anchors",
        citation_type="conceptual",
        confidence=0.95,
        description="Binary/Morse representation enables efficient indexing and pattern matching for visual citations"
    )
    
    network.add_citation(
        source="Visual Citation Anchors",
        target="Citation Neural Network",
        citation_type="conceptual",
        confidence=0.93,
        description="Visual anchors provide conceptual framework for neural network nodes and connections"
    )


def render_citation_network():
    """Render the Citation Network interface"""
    st.title("🔗 Citation Network")
    
    # Get the citation network
    network = get_citation_network()
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["Network Overview", "Component Explorer", "Path Finder"])
    
    # Network Overview tab
    with tab1:
        st.header("Network Overview")
        
        st.markdown("""
        The Citation Network tracks relationships between system components, enabling
        traversal, visualization, and analysis of knowledge flow through the system.
        """)
        
        # Network statistics
        network_info = network.to_dict()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Components", network_info["component_count"])
        
        with col2:
            st.metric("Citations", network_info["citation_count"])
        
        with col3:
            # Calculate network density
            max_citations = network_info["component_count"] * (network_info["component_count"] - 1)
            density = network_info["citation_count"] / max_citations if max_citations > 0 else 0
            st.metric("Network Density", f"{density:.1%}")
        
        # Citation type breakdown
        st.subheader("Citation Types")
        
        # Prepare data for pie chart
        citation_types = list(network_info["citations_by_type"].keys())
        citation_counts = list(network_info["citations_by_type"].values())
        
        # Create pie chart
        fig, ax = plt.figure(figsize=(10, 6)), plt.subplot()
        ax.pie(citation_counts, labels=citation_types, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')
        plt.title("Citations by Type")
        st.pyplot(fig)
        
        # Components table
        st.subheader("Components")
        
        # Prepare component data
        component_data = []
        for component in sorted(network.components):
            incoming = len(network.get_citations_by_component(component, direction="incoming"))
            outgoing = len(network.get_citations_by_component(component, direction="outgoing"))
            component_data.append({
                "Component": component,
                "Incoming Citations": incoming,
                "Outgoing Citations": outgoing,
                "Total Citations": incoming + outgoing
            })
        
        # Create DataFrame
        df = pd.DataFrame(component_data)
        
        # Display table
        st.dataframe(df.sort_values(by="Total Citations", ascending=False))
    
    # Component Explorer tab
    with tab2:
        st.header("Component Explorer")
        
        # Component selection
        component = st.selectbox("Select Component", sorted(network.components))
        
        # Network depth
        depth = st.slider("Network Depth", min_value=1, max_value=3, value=2)
        
        # Get component network
        if component and st.button("Explore Component"):
            with st.spinner(f"Analyzing network around {component}"):
                component_network = network.get_component_network(component, depth=depth)
                
                if component_network:
                    st.success(f"Found {len(component_network['components'])} connected components")
                    
                    # Display connected components
                    st.subheader("Connected Components")
                    
                    # Create DataFrame of components
                    components_df = pd.DataFrame([
                        {"Component": comp, "Distance": dist}
                        for comp, dist in component_network["components"].items()
                    ])
                    
                    # Sort by distance
                    components_df = components_df.sort_values(by=["Distance", "Component"])
                    
                    # Display table
                    st.dataframe(components_df)
                    
                    # Display citations
                    st.subheader("Network Citations")
                    
                    # Create DataFrame of citations
                    citations_df = pd.DataFrame(component_network["citations"])
                    
                    if not citations_df.empty:
                        # Select columns to display
                        display_columns = ["source", "target", "citation_type", "confidence", "description"]
                        
                        # Display table
                        st.dataframe(citations_df[display_columns])
                    else:
                        st.info("No citations found in the network")
                else:
                    st.error(f"Component '{component}' not found in the network")
    
    # Path Finder tab
    with tab3:
        st.header("Citation Path Finder")
        
        # Component selection
        col1, col2 = st.columns(2)
        
        with col1:
            start_component = st.selectbox("Start Component", sorted(network.components), key="start_component")
        
        with col2:
            end_component = st.selectbox("End Component", sorted(network.components), key="end_component")
        
        # Path depth
        max_depth = st.slider("Maximum Path Depth", min_value=1, max_value=5, value=3)
        
        # Find path
        if start_component and end_component and st.button("Find Path"):
            if start_component == end_component:
                st.warning("Start and end components are the same")
            else:
                with st.spinner(f"Finding path from {start_component} to {end_component}"):
                    path = network.get_citation_path(start_component, end_component, max_depth=max_depth)
                    
                    if path:
                        st.success(f"Found path with {len(path)} citations")
                        
                        # Display path
                        st.subheader("Citation Path")
                        
                        # Create path visualization
                        path_components = [start_component] + [citation.target for citation in path]
                        
                        # Display path
                        for i, (citation, component) in enumerate(zip(path, path_components[1:])):
                            st.markdown(f"""
                            {i+1}. **{path_components[i]}** → **{component}**
                               - Type: {citation.citation_type}
                               - Confidence: {citation.confidence:.0%}
                               - Description: {citation.description or "No description available"}
                            """)
                    else:
                        st.error(f"No path found from {start_component} to {end_component} within depth {max_depth}")
        
        # Tool to add new citations
        with st.expander("Add New Citation"):
            st.subheader("Add New Citation")
            
            # Citation details
            new_source = st.selectbox("Source Component", sorted(network.components), key="new_source")
            new_target = st.selectbox("Target Component", sorted(network.components), key="new_target")
            
            citation_type = st.selectbox(
                "Citation Type",
                ["mathematical", "theoretical", "notational", "conceptual"],
                index=3
            )
            
            confidence = st.slider("Confidence", min_value=0.0, max_value=1.0, value=0.9, step=0.05)
            
            description = st.text_area("Description", placeholder="Describe the citation relationship")
            
            # Add citation
            if st.button("Add Citation"):
                if new_source == new_target:
                    st.error("Source and target components cannot be the same")
                else:
                    # Check if citation already exists
                    exists = any(
                        c.source == new_source and c.target == new_target and c.citation_type == citation_type
                        for c in network.citations
                    )
                    
                    if exists:
                        st.error("A similar citation already exists")
                    else:
                        # Add citation
                        citation = network.add_citation(
                            source=new_source,
                            target=new_target,
                            citation_type=citation_type,
                            confidence=confidence,
                            description=description
                        )
                        
                        st.success(f"Citation added: {new_source} → {new_target} ({citation_type})")
        
        # Add new component
        with st.expander("Add New Component"):
            st.subheader("Add New Component")
            
            # Component name
            new_component = st.text_input("Component Name", placeholder="Enter component name")
            
            # Add component
            if new_component and st.button("Add Component"):
                if new_component in network.components:
                    st.error(f"Component '{new_component}' already exists")
                else:
                    # Add to components
                    network.components.add(new_component)
                    st.success(f"Component added: {new_component}")

if __name__ == "__main__":
    st.set_page_config(page_title="Citation Network", layout="wide")
    render_citation_network()