"""
Citation Neural Network - Dynamic neural network structure for simulation permutations

This module builds upon the Binary/Morse Indexer and Visual Citation Anchors to create
a neural network-like structure for efficient permutation simulations, enabling more effective
pattern recognition and reasoning across the system's knowledge domains.
"""

import os
import json
import time
import random
import hashlib
import numpy as np
import streamlit as st
from collections import defaultdict, deque

# Import related components
from components.binary_morse_indexer import get_binary_morse_index, get_pattern_traverser
from components.visual_citation_anchors import get_anchor_library, get_validation_comparer
from components.citation_network import get_citation_network

class NeuralNode:
    """
    Represents a node in the citation neural network
    
    Each neural node corresponds to a component or concept in the system, with
    weighted connections to other nodes based on citation relationships.
    """
    
    def __init__(self, node_id, node_type, content=None):
        """
        Initialize a new neural node
        
        Args:
            node_id: Unique identifier for the node
            node_type: Type of node (component, concept, anchor, etc.)
            content: Optional content associated with the node
        """
        self.id = node_id
        self.type = node_type
        self.content = content
        self.connections = {}  # node_id -> weight
        self.activation = 0.0  # Current activation level
        self.last_activation = 0.0  # Previous activation level
        self.creation_time = time.time()
        self.binary_signature = self._generate_binary_signature()
        self.activation_history = []  # Track activation changes for analysis
    
    def _generate_binary_signature(self):
        """Generate a binary signature for the node"""
        signature_seed = f"{self.id}:{self.type}"
        return hashlib.md5(signature_seed.encode()).hexdigest()[:16]
    
    def add_connection(self, target_node_id, weight=0.5, connection_type=None):
        """
        Add or update a connection to another node
        
        Args:
            target_node_id: ID of the target node
            weight: Connection weight (0-1)
            connection_type: Optional type of connection
            
        Returns:
            success: Whether the connection was added/updated
        """
        self.connections[target_node_id] = {
            "weight": weight,
            "type": connection_type,
            "last_usage": time.time()
        }
        return True
    
    def remove_connection(self, target_node_id):
        """
        Remove a connection to another node
        
        Args:
            target_node_id: ID of the target node
            
        Returns:
            success: Whether the connection was removed
        """
        if target_node_id in self.connections:
            del self.connections[target_node_id]
            return True
        return False
    
    def update_connection_weight(self, target_node_id, weight_delta):
        """
        Update the weight of a connection
        
        Args:
            target_node_id: ID of the target node
            weight_delta: Change in weight (positive or negative)
            
        Returns:
            new_weight: New connection weight, or None if connection not found
        """
        if target_node_id in self.connections:
            # Update weight, ensuring it stays in [0, 1] range
            current_weight = self.connections[target_node_id]["weight"]
            new_weight = max(0.0, min(1.0, current_weight + weight_delta))
            self.connections[target_node_id]["weight"] = new_weight
            self.connections[target_node_id]["last_usage"] = time.time()
            return new_weight
        return None
    
    def get_connection_weight(self, target_node_id):
        """
        Get the weight of a connection
        
        Args:
            target_node_id: ID of the target node
            
        Returns:
            weight: Connection weight, or 0 if connection not found
        """
        if target_node_id in self.connections:
            return self.connections[target_node_id]["weight"]
        return 0.0
    
    def set_activation(self, value):
        """
        Set the activation level of the node
        
        Args:
            value: New activation level (0-1)
            
        Returns:
            activation_delta: Change in activation
        """
        self.last_activation = self.activation
        self.activation = max(0.0, min(1.0, value))
        
        # Record activation in history
        self.activation_history.append((time.time(), self.activation))
        
        # Maintain a limited history
        if len(self.activation_history) > 100:
            self.activation_history = self.activation_history[-100:]
        
        return self.activation - self.last_activation
    
    def activate(self, amount=0.1):
        """
        Increase the activation level of the node
        
        Args:
            amount: Amount to increase activation by
            
        Returns:
            new_activation: New activation level
        """
        return self.set_activation(self.activation + amount)
    
    def deactivate(self, amount=0.1):
        """
        Decrease the activation level of the node
        
        Args:
            amount: Amount to decrease activation by
            
        Returns:
            new_activation: New activation level
        """
        return self.set_activation(self.activation - amount)
    
    def get_outgoing_connections(self, min_weight=0.0):
        """
        Get outgoing connections with weights above a threshold
        
        Args:
            min_weight: Minimum connection weight
            
        Returns:
            connections: Dictionary of connections {node_id: weight}
        """
        return {
            node_id: data["weight"]
            for node_id, data in self.connections.items()
            if data["weight"] >= min_weight
        }
    
    def get_activation_trend(self, window=10):
        """
        Calculate activation trend over recent history
        
        Args:
            window: Number of recent activations to consider
            
        Returns:
            trend: Activation trend (-1 to 1, where positive means increasing)
        """
        if len(self.activation_history) < 2:
            return 0.0
        
        # Get recent activation values
        recent = self.activation_history[-window:]
        
        if len(recent) < 2:
            return 0.0
        
        # Calculate linear regression slope
        x = np.array(range(len(recent)))
        y = np.array([a[1] for a in recent])
        
        # Simple linear regression
        slope = np.cov(x, y)[0, 1] / np.var(x)
        
        # Normalize to [-1, 1] range
        return max(-1.0, min(1.0, slope * 10))
    
    def to_dict(self):
        """Convert the node to a dictionary for storage/visualization"""
        return {
            "id": self.id,
            "type": self.type,
            "activation": self.activation,
            "binary_signature": self.binary_signature,
            "connection_count": len(self.connections),
            "activation_trend": self.get_activation_trend(),
            "creation_time": self.creation_time
        }


class CitationNeuralNetwork:
    """
    Neural network-like structure built from citation relationships
    
    This class creates a dynamic neural network from citation relationships,
    enabling efficient pattern recognition, knowledge traversal, and simulation.
    """
    
    def __init__(self):
        """Initialize a new citation neural network"""
        # Neural nodes
        self.nodes = {}
        
        # Activation thresholds
        self.activation_threshold = 0.2
        self.propagation_decay = 0.8
        
        # Cached simulation results
        self.simulation_cache = {}
        
        # Get related components
        self.citation_network = get_citation_network()
        self.binary_morse_index = get_binary_morse_index()
        self.pattern_traverser = get_pattern_traverser()
        self.anchor_library = get_anchor_library()
        
        # Build the initial network
        self.build_network()
    
    def build_network(self):
        """Build the neural network from citation relationships"""
        # Create nodes for components in the citation network
        for component in self.citation_network.components:
            node_id = f"component:{component}"
            if node_id not in self.nodes:
                self.nodes[node_id] = NeuralNode(
                    node_id=node_id,
                    node_type="component",
                    content=component
                )
        
        # Create connections based on citations
        for citation in self.citation_network.citations:
            source_node_id = f"component:{citation.source}"
            target_node_id = f"component:{citation.target}"
            
            # Ensure nodes exist
            if source_node_id not in self.nodes:
                self.nodes[source_node_id] = NeuralNode(
                    node_id=source_node_id,
                    node_type="component",
                    content=citation.source
                )
            
            if target_node_id not in self.nodes:
                self.nodes[target_node_id] = NeuralNode(
                    node_id=target_node_id,
                    node_type="component",
                    content=citation.target
                )
            
            # Calculate connection weight based on citation type
            weight = 0.5  # Default weight
            if citation.citation_type == "mathematical":
                weight = 0.8
            elif citation.citation_type == "theoretical":
                weight = 0.7
            elif citation.citation_type == "notational":
                weight = 0.6
            elif citation.citation_type == "conceptual":
                weight = 0.5
            
            # Add connection
            self.nodes[source_node_id].add_connection(
                target_node_id,
                weight=weight,
                connection_type=citation.citation_type
            )
        
        # Add visual anchors as nodes
        for anchor_id in self.anchor_library.get_all_anchor_ids():
            anchor = self.anchor_library.get_anchor(anchor_id)
            if anchor:
                node_id = f"anchor:{anchor_id}"
                if node_id not in self.nodes:
                    self.nodes[node_id] = NeuralNode(
                        node_id=node_id,
                        node_type="anchor",
                        content=anchor.title
                    )
                
                # Connect anchor to its source component if available
                if anchor.source_component:
                    component_node_id = f"component:{anchor.source_component}"
                    if component_node_id in self.nodes:
                        # Bidirectional connection
                        self.nodes[node_id].add_connection(
                            component_node_id,
                            weight=0.7,
                            connection_type="source"
                        )
                        self.nodes[component_node_id].add_connection(
                            node_id,
                            weight=0.6,
                            connection_type="visual"
                        )
        
        # Add binary/morse patterns as nodes
        for component, binary_pattern in self.binary_morse_index.binary_patterns.items():
            component_node_id = f"component:{component}"
            pattern_node_id = f"pattern:{binary_pattern[:8]}"
            
            if pattern_node_id not in self.nodes:
                self.nodes[pattern_node_id] = NeuralNode(
                    node_id=pattern_node_id,
                    node_type="pattern",
                    content=binary_pattern
                )
            
            if component_node_id in self.nodes:
                # Bidirectional connection
                self.nodes[component_node_id].add_connection(
                    pattern_node_id,
                    weight=0.9,
                    connection_type="signature"
                )
                self.nodes[pattern_node_id].add_connection(
                    component_node_id,
                    weight=0.9,
                    connection_type="component"
                )
    
    def get_node(self, node_id):
        """
        Get a node by ID
        
        Args:
            node_id: ID of the node
            
        Returns:
            node: NeuralNode instance, or None if not found
        """
        return self.nodes.get(node_id)
    
    def add_node(self, node_type, content=None):
        """
        Add a new node to the network
        
        Args:
            node_type: Type of node
            content: Optional content for the node
            
        Returns:
            node_id: ID of the created node
        """
        # Generate a unique ID
        timestamp = str(time.time())
        node_id = f"{node_type}:{hashlib.md5((timestamp + str(content)).encode()).hexdigest()[:12]}"
        
        # Create the node
        self.nodes[node_id] = NeuralNode(
            node_id=node_id,
            node_type=node_type,
            content=content
        )
        
        return node_id
    
    def add_connection(self, source_id, target_id, weight=0.5, connection_type=None):
        """
        Add a connection between nodes
        
        Args:
            source_id: ID of the source node
            target_id: ID of the target node
            weight: Connection weight
            connection_type: Optional type of connection
            
        Returns:
            success: Whether the connection was added
        """
        if source_id in self.nodes and target_id in self.nodes:
            return self.nodes[source_id].add_connection(
                target_id,
                weight=weight,
                connection_type=connection_type
            )
        return False
    
    def activate_node(self, node_id, activation=1.0):
        """
        Activate a node with the specified activation level
        
        Args:
            node_id: ID of the node to activate
            activation: Activation level (0-1)
            
        Returns:
            success: Whether the node was activated
        """
        if node_id in self.nodes:
            self.nodes[node_id].set_activation(activation)
            return True
        return False
    
    def propagate_activation(self, steps=3):
        """
        Propagate activation through the network
        
        Args:
            steps: Number of propagation steps
            
        Returns:
            activation_changes: Summary of activation changes
        """
        activation_changes = []
        
        for _ in range(steps):
            # Calculate new activations based on current state
            new_activations = {}
            
            for node_id, node in self.nodes.items():
                if node.activation <= self.activation_threshold:
                    continue
                
                # Propagate to connected nodes
                for target_id, connection in node.connections.items():
                    if target_id not in self.nodes:
                        continue
                    
                    # Calculate propagated activation
                    weight = connection["weight"]
                    propagated = node.activation * weight * self.propagation_decay
                    
                    # Accumulate activation for target
                    if target_id in new_activations:
                        new_activations[target_id] += propagated
                    else:
                        new_activations[target_id] = propagated
            
            # Apply new activations
            for node_id, activation in new_activations.items():
                if node_id in self.nodes:
                    old_activation = self.nodes[node_id].activation
                    self.nodes[node_id].set_activation(activation)
                    
                    # Record significant changes
                    if abs(activation - old_activation) > 0.1:
                        activation_changes.append({
                            "node_id": node_id,
                            "old_activation": old_activation,
                            "new_activation": activation
                        })
        
        return activation_changes
    
    def get_active_nodes(self, threshold=0.2):
        """
        Get currently active nodes
        
        Args:
            threshold: Activation threshold
            
        Returns:
            active_nodes: Dictionary of active nodes {node_id: activation}
        """
        return {
            node_id: node.activation
            for node_id, node in self.nodes.items()
            if node.activation >= threshold
        }
    
    def reset_activations(self):
        """
        Reset all node activations to zero
        
        Returns:
            affected: Number of nodes affected
        """
        affected = 0
        for node in self.nodes.values():
            if node.activation > 0:
                node.set_activation(0.0)
                affected += 1
        return affected
    
    def simulate_activation_pattern(self, seed_nodes, steps=5, reset=True):
        """
        Simulate activation pattern from seed nodes
        
        Args:
            seed_nodes: Dictionary of seed nodes {node_id: activation}
            steps: Number of propagation steps
            reset: Whether to reset activations before simulation
            
        Returns:
            simulation: Dictionary with simulation results
        """
        # Create a cache key
        cache_key = hashlib.md5(
            (str(sorted(seed_nodes.items())) + str(steps)).encode()
        ).hexdigest()
        
        # Check cache
        if cache_key in self.simulation_cache:
            return self.simulation_cache[cache_key]
        
        # Reset activations if requested
        if reset:
            self.reset_activations()
        
        # Set seed activations
        for node_id, activation in seed_nodes.items():
            if node_id in self.nodes:
                self.nodes[node_id].set_activation(activation)
        
        # Propagate activation
        propagation_history = []
        for step in range(steps):
            # Record active nodes before propagation
            active_before = self.get_active_nodes()
            
            # Propagate activation
            changes = self.propagate_activation(steps=1)
            
            # Record active nodes after propagation
            active_after = self.get_active_nodes()
            
            # Record step results
            propagation_history.append({
                "step": step,
                "active_before": len(active_before),
                "active_after": len(active_after),
                "changes": len(changes)
            })
        
        # Get final active nodes
        active_nodes = self.get_active_nodes()
        
        # Create simulation result
        simulation = {
            "seed_nodes": seed_nodes,
            "steps": steps,
            "active_nodes": {
                node_id: self.nodes[node_id].to_dict()
                for node_id in active_nodes
            },
            "propagation_history": propagation_history,
            "total_active": len(active_nodes),
            "timestamp": time.time()
        }
        
        # Cache the result
        self.simulation_cache[cache_key] = simulation
        
        return simulation
    
    def find_activation_path(self, start_node_id, target_node_id, max_depth=5):
        """
        Find an activation path between two nodes
        
        Args:
            start_node_id: ID of the starting node
            target_node_id: ID of the target node
            max_depth: Maximum path depth
            
        Returns:
            path: List of node IDs forming a path, or None if no path found
        """
        if start_node_id not in self.nodes or target_node_id not in self.nodes:
            return None
        
        # BFS to find path
        visited = set([start_node_id])
        queue = [(start_node_id, [start_node_id])]
        
        while queue and len(queue[0][1]) <= max_depth:
            current_id, path = queue.pop(0)
            current_node = self.nodes[current_id]
            
            # Check each connection
            for next_id in current_node.connections:
                if next_id == target_node_id:
                    # Found target
                    return path + [next_id]
                
                if next_id not in visited and next_id in self.nodes:
                    visited.add(next_id)
                    queue.append((next_id, path + [next_id]))
        
        # No path found
        return None
    
    def find_shortest_paths(self, start_node_id, max_depth=3, min_weight=0.3):
        """
        Find shortest paths from a starting node to all reachable nodes
        
        Args:
            start_node_id: ID of the starting node
            max_depth: Maximum path depth
            min_weight: Minimum connection weight
            
        Returns:
            paths: Dictionary of paths {node_id: path}
        """
        if start_node_id not in self.nodes:
            return {}
        
        # Dijkstra's algorithm to find shortest paths
        paths = {start_node_id: [start_node_id]}
        distances = {start_node_id: 0.0}
        priority_queue = [(0.0, start_node_id)]
        
        while priority_queue:
            # Get node with smallest distance
            current_distance, current_id = min(priority_queue)
            priority_queue.remove((current_distance, current_id))
            
            # Stop if maximum depth reached
            if distances[current_id] >= max_depth:
                continue
            
            # Skip if node not in network
            if current_id not in self.nodes:
                continue
            
            current_node = self.nodes[current_id]
            
            # Check each connection
            for next_id, connection in current_node.connections.items():
                # Skip connections below minimum weight
                if connection["weight"] < min_weight:
                    continue
                
                # Calculate distance to neighbor
                weight = connection["weight"]
                distance = current_distance + (1.0 - weight)  # Higher weight = shorter distance
                
                # Skip if node not in network
                if next_id not in self.nodes:
                    continue
                
                # Update distance if shorter path found
                if next_id not in distances or distance < distances[next_id]:
                    distances[next_id] = distance
                    paths[next_id] = paths[current_id] + [next_id]
                    priority_queue.append((distance, next_id))
        
        return paths
    
    def get_component_nodes(self):
        """
        Get all nodes of type 'component'
        
        Returns:
            component_nodes: Dictionary of component nodes {node_id: node}
        """
        return {
            node_id: node
            for node_id, node in self.nodes.items()
            if node.type == "component"
        }
    
    def get_pattern_nodes(self):
        """
        Get all nodes of type 'pattern'
        
        Returns:
            pattern_nodes: Dictionary of pattern nodes {node_id: node}
        """
        return {
            node_id: node
            for node_id, node in self.nodes.items()
            if node.type == "pattern"
        }
    
    def get_anchor_nodes(self):
        """
        Get all nodes of type 'anchor'
        
        Returns:
            anchor_nodes: Dictionary of anchor nodes {node_id: node}
        """
        return {
            node_id: node
            for node_id, node in self.nodes.items()
            if node.type == "anchor"
        }
    
    def to_dict(self):
        """Convert the neural network to a dictionary for storage/visualization"""
        return {
            "node_count": len(self.nodes),
            "component_nodes": len(self.get_component_nodes()),
            "pattern_nodes": len(self.get_pattern_nodes()),
            "anchor_nodes": len(self.get_anchor_nodes()),
            "active_nodes": len(self.get_active_nodes()),
            "cache_size": len(self.simulation_cache)
        }


class SimulationEngine:
    """
    Advanced simulation engine for citation neural network
    
    This class provides methods for running complex simulations on the
    citation neural network, generating permutations, and analyzing results.
    """
    
    def __init__(self, neural_network):
        """
        Initialize a new simulation engine
        
        Args:
            neural_network: CitationNeuralNetwork instance
        """
        self.network = neural_network
        self.simulation_results = {}
        self.permutation_cache = {}
    
    def run_concept_simulation(self, concept, depth=3, context=None):
        """
        Run a simulation based on a concept
        
        Args:
            concept: Concept to simulate
            depth: Simulation depth
            context: Optional context to constrain the simulation
            
        Returns:
            result: Simulation result
        """
        # Create a cache key
        cache_key = hashlib.md5(f"{concept}:{depth}:{context}".encode()).hexdigest()
        
        # Check cache
        if cache_key in self.simulation_results:
            return self.simulation_results[cache_key]
        
        # Find relevant seed nodes
        seed_nodes = {}
        
        # Look for component nodes related to the concept
        for node_id, node in self.network.get_component_nodes().items():
            if isinstance(node.content, str) and concept.lower() in node.content.lower():
                seed_nodes[node_id] = 0.8
        
        # Look for anchor nodes related to the concept
        for node_id, node in self.network.get_anchor_nodes().items():
            if isinstance(node.content, str) and concept.lower() in node.content.lower():
                seed_nodes[node_id] = 0.7
        
        # Look for pattern nodes through binary morse indexer
        binary_query = hashlib.md5(concept.encode()).hexdigest()[:8]
        pattern_matches = self.network.binary_morse_index.search_by_binary_pattern(binary_query)
        
        for component in pattern_matches:
            pattern_node_id = f"pattern:{self.network.binary_morse_index.binary_patterns[component][:8]}"
            if pattern_node_id in self.network.nodes:
                seed_nodes[pattern_node_id] = 0.6
        
        # If context provided, filter or adjust seed nodes
        if context and isinstance(context, str):
            context_lower = context.lower()
            for node_id in list(seed_nodes.keys()):
                node = self.network.get_node(node_id)
                if node and isinstance(node.content, str):
                    if context_lower in node.content.lower():
                        # Boost activation for nodes matching context
                        seed_nodes[node_id] *= 1.5
                        seed_nodes[node_id] = min(1.0, seed_nodes[node_id])
        
        # Run the simulation
        simulation = self.network.simulate_activation_pattern(
            seed_nodes=seed_nodes,
            steps=depth,
            reset=True
        )
        
        # Analyze results
        active_nodes = simulation["active_nodes"]
        component_count = len([n for n in active_nodes if n.startswith("component:")])
        pattern_count = len([n for n in active_nodes if n.startswith("pattern:")])
        anchor_count = len([n for n in active_nodes if n.startswith("anchor:")])
        
        # Create result
        result = {
            "concept": concept,
            "context": context,
            "depth": depth,
            "seed_count": len(seed_nodes),
            "active_count": len(active_nodes),
            "component_count": component_count,
            "pattern_count": pattern_count,
            "anchor_count": anchor_count,
            "simulation": simulation,
            "timestamp": time.time()
        }
        
        # Cache the result
        self.simulation_results[cache_key] = result
        
        return result
    
    def generate_permutations(self, base_nodes, variation_count=3, mutation_rate=0.2):
        """
        Generate permutations of a base node set
        
        Args:
            base_nodes: Dictionary of base nodes {node_id: activation}
            variation_count: Number of variations to generate
            mutation_rate: Rate of mutation (0-1)
            
        Returns:
            permutations: List of permutation dictionaries
        """
        # Create a cache key
        cache_key = hashlib.md5(
            (str(sorted(base_nodes.items())) + str(variation_count) + str(mutation_rate)).encode()
        ).hexdigest()
        
        # Check cache
        if cache_key in self.permutation_cache:
            return self.permutation_cache[cache_key]
        
        permutations = []
        
        # Generate variations
        for i in range(variation_count):
            # Start with base nodes
            variation = dict(base_nodes)
            
            # Apply mutations
            for node_id in list(variation.keys()):
                # Randomly adjust activation
                if random.random() < mutation_rate:
                    # Adjust activation by up to ±30%
                    adjustment = (random.random() * 0.6) - 0.3
                    variation[node_id] = max(0.1, min(1.0, variation[node_id] + adjustment))
                
                # Randomly add connected nodes
                node = self.network.get_node(node_id)
                if node and random.random() < mutation_rate:
                    # Get connected nodes
                    connections = node.get_outgoing_connections(min_weight=0.4)
                    
                    # Randomly select one to add
                    if connections:
                        add_id = random.choice(list(connections.keys()))
                        if add_id not in variation:
                            variation[add_id] = connections[add_id] * 0.7
            
            # Randomly remove nodes
            for node_id in list(variation.keys()):
                if random.random() < mutation_rate / 2:  # Lower probability for removal
                    del variation[node_id]
            
            # Create permutation
            permutation = {
                "id": f"perm_{i}_{hashlib.md5(str(sorted(variation.items())).encode()).hexdigest()[:8]}",
                "nodes": variation,
                "mutation_rate": mutation_rate,
                "variation_index": i
            }
            
            permutations.append(permutation)
        
        # Cache permutations
        self.permutation_cache[cache_key] = permutations
        
        return permutations
    
    def run_permutation_simulations(self, permutations, steps=3):
        """
        Run simulations for a set of permutations
        
        Args:
            permutations: List of permutation dictionaries
            steps: Number of propagation steps
            
        Returns:
            results: Dictionary of simulation results {permutation_id: result}
        """
        results = {}
        
        for permutation in permutations:
            # Run simulation
            simulation = self.network.simulate_activation_pattern(
                seed_nodes=permutation["nodes"],
                steps=steps,
                reset=True
            )
            
            # Analyze results
            active_nodes = simulation["active_nodes"]
            component_count = len([n for n in active_nodes if n.startswith("component:")])
            pattern_count = len([n for n in active_nodes if n.startswith("pattern:")])
            anchor_count = len([n for n in active_nodes if n.startswith("anchor:")])
            
            # Calculate coverage metrics
            total_components = len(self.network.get_component_nodes())
            component_coverage = component_count / max(1, total_components)
            
            # Calculate activation density
            activation_values = [self.network.nodes[n].activation for n in active_nodes]
            avg_activation = sum(activation_values) / max(1, len(activation_values))
            
            # Create result
            result = {
                "permutation_id": permutation["id"],
                "active_count": len(active_nodes),
                "component_count": component_count,
                "pattern_count": pattern_count,
                "anchor_count": anchor_count,
                "component_coverage": component_coverage,
                "avg_activation": avg_activation,
                "simulation": simulation,
                "timestamp": time.time()
            }
            
            results[permutation["id"]] = result
        
        return results
    
    def find_optimal_permutation(self, base_nodes, objective="coverage", permutation_count=5):
        """
        Find the optimal permutation for a given objective
        
        Args:
            base_nodes: Dictionary of base nodes {node_id: activation}
            objective: Optimization objective ("coverage", "activation", "balance")
            permutation_count: Number of permutations to generate
            
        Returns:
            optimal: Optimal permutation details
        """
        # Generate permutations
        permutations = self.generate_permutations(
            base_nodes=base_nodes,
            variation_count=permutation_count,
            mutation_rate=0.3
        )
        
        # Run simulations
        results = self.run_permutation_simulations(permutations, steps=4)
        
        # Evaluate results based on objective
        if objective == "coverage":
            # Maximize component coverage
            optimal = max(results.values(), key=lambda r: r["component_coverage"])
        elif objective == "activation":
            # Maximize average activation
            optimal = max(results.values(), key=lambda r: r["avg_activation"])
        elif objective == "balance":
            # Balance coverage and activation
            optimal = max(
                results.values(),
                key=lambda r: r["component_coverage"] * 0.6 + r["avg_activation"] * 0.4
            )
        else:
            # Default to coverage
            optimal = max(results.values(), key=lambda r: r["component_coverage"])
        
        return {
            "objective": objective,
            "optimal_permutation": optimal,
            "all_results": results,
            "permutation_count": permutation_count
        }
    
    def generate_concept_map(self, central_concept, related_concepts=None, depth=2):
        """
        Generate a concept map centered on a specific concept
        
        Args:
            central_concept: Central concept for the map
            related_concepts: Optional list of related concepts
            depth: Map depth
            
        Returns:
            map: Concept map structure
        """
        # Run simulation for central concept
        central_result = self.run_concept_simulation(central_concept, depth=depth)
        
        # Get active components from central simulation
        central_components = [
            node_id.replace("component:", "")
            for node_id in central_result["simulation"]["active_nodes"]
            if node_id.startswith("component:")
        ]
        
        # Process related concepts
        related_results = {}
        if related_concepts:
            for concept in related_concepts:
                result = self.run_concept_simulation(concept, depth=depth-1)
                related_results[concept] = result
        
        # Find connections between concepts
        connections = []
        
        # Connect central to related
        if related_concepts:
            for concept in related_concepts:
                # Find common components
                concept_components = [
                    node_id.replace("component:", "")
                    for node_id in related_results[concept]["simulation"]["active_nodes"]
                    if node_id.startswith("component:")
                ]
                
                common = set(central_components).intersection(concept_components)
                
                # Add connection if common components found
                if common:
                    connections.append({
                        "source": central_concept,
                        "target": concept,
                        "strength": len(common) / max(1, min(len(central_components), len(concept_components))),
                        "common_components": list(common)
                    })
        
        # Connect related concepts to each other
        if related_concepts and len(related_concepts) > 1:
            for i, concept1 in enumerate(related_concepts):
                for concept2 in related_concepts[i+1:]:
                    # Find common components
                    concept1_components = [
                        node_id.replace("component:", "")
                        for node_id in related_results[concept1]["simulation"]["active_nodes"]
                        if node_id.startswith("component:")
                    ]
                    
                    concept2_components = [
                        node_id.replace("component:", "")
                        for node_id in related_results[concept2]["simulation"]["active_nodes"]
                        if node_id.startswith("component:")
                    ]
                    
                    common = set(concept1_components).intersection(concept2_components)
                    
                    # Add connection if common components found
                    if common:
                        connections.append({
                            "source": concept1,
                            "target": concept2,
                            "strength": len(common) / max(1, min(len(concept1_components), len(concept2_components))),
                            "common_components": list(common)
                        })
        
        # Create concept map
        concept_map = {
            "central": {
                "concept": central_concept,
                "components": central_components,
                "active_count": central_result["active_count"]
            },
            "related": {
                concept: {
                    "components": [
                        node_id.replace("component:", "")
                        for node_id in result["simulation"]["active_nodes"]
                        if node_id.startswith("component:")
                    ],
                    "active_count": result["active_count"]
                }
                for concept, result in related_results.items()
            },
            "connections": connections,
            "depth": depth,
            "timestamp": time.time()
        }
        
        return concept_map

# Singleton instance
_neural_network = None

def get_citation_neural_network():
    """
    Get the citation neural network instance
    
    Returns:
        network: CitationNeuralNetwork instance
    """
    global _neural_network
    
    if _neural_network is None:
        _neural_network = CitationNeuralNetwork()
    
    return _neural_network


def get_simulation_engine():
    """
    Get the simulation engine instance
    
    Returns:
        engine: SimulationEngine instance
    """
    return SimulationEngine(get_citation_neural_network())


def render_citation_neural_network():
    """Render the Citation Neural Network interface"""
    st.title("🧠 Citation Neural Network")
    
    # Get the citation neural network
    network = get_citation_neural_network()
    
    # Get the simulation engine
    engine = get_simulation_engine()
    
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Network Overview", 
        "Concept Simulation", 
        "Permutation Explorer",
        "Concept Mapping"
    ])
    
    # Network Overview tab
    with tab1:
        st.header("Network Overview")
        
        st.markdown("""
        The Citation Neural Network creates a dynamic neural network-like structure from the
        citation relationships between components, allowing efficient traversal, pattern recognition,
        and simulation of knowledge flow through the system.
        """)
        
        # Network statistics
        network_info = network.to_dict()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Nodes", network_info["node_count"])
        
        with col2:
            st.metric("Component Nodes", network_info["component_nodes"])
        
        with col3:
            st.metric("Pattern Nodes", network_info["pattern_nodes"])
        
        with col4:
            st.metric("Anchor Nodes", network_info["anchor_nodes"])
        
        # Node type breakdown
        st.subheader("Node Type Distribution")
        
        # Prepare data for pie chart
        labels = ['Component Nodes', 'Pattern Nodes', 'Anchor Nodes']
        values = [
            network_info["component_nodes"],
            network_info["pattern_nodes"],
            network_info["anchor_nodes"]
        ]
        
        # Create pie chart
        fig = {
            "data": [{
                "values": values,
                "labels": labels,
                "type": "pie",
                "hole": 0.4,
                "marker": {
                    "colors": ["#3366CC", "#DC3912", "#FF9900"]
                }
            }],
            "layout": {
                "title": "Node Type Distribution",
                "height": 400
            }
        }
        
        st.plotly_chart(fig)
        
        # Active nodes
        st.subheader("Active Nodes")
        
        active_nodes = network.get_active_nodes()
        
        if active_nodes:
            st.success(f"There are currently {len(active_nodes)} active nodes in the network")
            
            # Display active nodes
            for node_id, activation in sorted(active_nodes.items(), key=lambda x: x[1], reverse=True)[:10]:
                node = network.get_node(node_id)
                if node:
                    st.markdown(f"- **{node_id}** (Activation: {activation:.2f})")
        else:
            st.info("There are no active nodes in the network")
            
            # Activate random nodes
            if st.button("Activate Random Nodes"):
                # Select random component nodes
                component_nodes = list(network.get_component_nodes().keys())
                if component_nodes:
                    # Activate 3 random nodes
                    for _ in range(3):
                        node_id = random.choice(component_nodes)
                        network.activate_node(node_id, random.random() * 0.5 + 0.5)
                    
                    # Propagate activation
                    network.propagate_activation(steps=2)
                    
                    st.rerun()
        
        # Reset activations
        if active_nodes and st.button("Reset All Activations"):
            network.reset_activations()
            st.rerun()
    
    # Concept Simulation tab
    with tab2:
        st.header("Concept Simulation")
        
        st.markdown("""
        Simulate activation patterns through the neural network based on concepts.
        This allows you to see how knowledge about a specific concept flows through the system.
        """)
        
        # Concept input
        concept = st.text_input("Concept", placeholder="Enter a concept to simulate")
        
        # Context input
        context = st.text_input("Context (optional)", placeholder="Enter a context to constrain the simulation")
        
        # Simulation depth
        depth = st.slider("Simulation Depth", min_value=1, max_value=5, value=3)
        
        # Run simulation
        if concept and st.button("Run Simulation"):
            with st.spinner(f"Simulating concept: {concept}"):
                result = engine.run_concept_simulation(concept, depth=depth, context=context)
                
                if result:
                    # Display results
                    st.success(f"Simulation completed with {result['active_count']} active nodes")
                    
                    # Display statistics
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Active Nodes", result["active_count"])
                    
                    with col2:
                        st.metric("Component Nodes", result["component_count"])
                    
                    with col3:
                        st.metric("Pattern Nodes", result["pattern_count"])
                    
                    with col4:
                        st.metric("Anchor Nodes", result["anchor_count"])
                    
                    # Activation spread
                    st.subheader("Activation Spread")
                    
                    # Display propagation history
                    history = result["simulation"]["propagation_history"]
                    
                    # Prepare data for line chart
                    steps = [h["step"] for h in history]
                    active_counts = [h["active_after"] for h in history]
                    
                    # Create line chart
                    fig = {
                        "data": [{
                            "x": steps,
                            "y": active_counts,
                            "type": "scatter",
                            "mode": "lines+markers",
                            "name": "Active Nodes",
                            "line": {"color": "#3366CC", "width": 3}
                        }],
                        "layout": {
                            "title": "Activation Spread by Propagation Step",
                            "xaxis": {"title": "Propagation Step"},
                            "yaxis": {"title": "Active Node Count"},
                            "height": 400
                        }
                    }
                    
                    st.plotly_chart(fig)
                    
                    # Most active nodes
                    st.subheader("Most Active Nodes")
                    
                    # Get most active nodes
                    active_nodes = {
                        node_id: data["activation"]
                        for node_id, data in result["simulation"]["active_nodes"].items()
                    }
                    
                    # Display top 10 most active nodes
                    for node_id, activation in sorted(active_nodes.items(), key=lambda x: x[1], reverse=True)[:10]:
                        node_type = node_id.split(":")[0]
                        node_content = network.get_node(node_id).content
                        st.markdown(f"- **{node_content}** ({node_type}, Activation: {activation:.2f})")
                    
                    # Connected components
                    st.subheader("Connected Components")
                    
                    # Get component nodes
                    component_nodes = [
                        node_id for node_id in result["simulation"]["active_nodes"]
                        if node_id.startswith("component:")
                    ]
                    
                    if component_nodes:
                        # Display components
                        component_names = [node_id.replace("component:", "") for node_id in component_nodes]
                        
                        # Check for paths between components
                        if len(component_nodes) > 1:
                            st.markdown("**Component Connections:**")
                            
                            # Sample a few paths
                            for i in range(min(5, len(component_nodes) - 1)):
                                # Get two random components
                                source_id = random.choice(component_nodes)
                                target_id = random.choice([n for n in component_nodes if n != source_id])
                                
                                # Find path
                                path = network.find_activation_path(source_id, target_id, max_depth=3)
                                
                                if path:
                                    # Convert node IDs to content
                                    path_content = [
                                        network.get_node(node_id).content
                                        for node_id in path
                                    ]
                                    
                                    st.markdown(f"- **{path_content[0]}** → **{path_content[-1]}**: {' → '.join(path_content[1:-1])}")
                        else:
                            st.info("Only one component node is active")
                    else:
                        st.info("No component nodes are active")
    
    # Permutation Explorer tab
    with tab3:
        st.header("Permutation Explorer")
        
        st.markdown("""
        Explore different permutations of seed nodes to optimize for specific objectives.
        This allows you to find the most effective activation patterns for different purposes.
        """)
        
        # Base concept
        base_concept = st.text_input("Base Concept", placeholder="Enter a base concept")
        
        # Objective selection
        objective = st.selectbox(
            "Optimization Objective",
            options=["coverage", "activation", "balance"],
            format_func=lambda x: {
                "coverage": "Maximum Component Coverage",
                "activation": "Maximum Activation Intensity",
                "balance": "Balanced Coverage and Intensity"
            }.get(x, x)
        )
        
        # Permutation count
        permutation_count = st.slider("Permutation Count", min_value=3, max_value=10, value=5)
        
        # Find optimal permutation
        if base_concept and st.button("Find Optimal Permutation"):
            with st.spinner(f"Finding optimal permutation for concept: {base_concept}"):
                # First run a regular simulation to get base nodes
                base_result = engine.run_concept_simulation(base_concept, depth=2)
                
                if base_result and base_result["active_count"] > 0:
                    # Extract seed nodes
                    seed_nodes = {
                        node_id: network.get_node(node_id).activation
                        for node_id in base_result["simulation"]["active_nodes"]
                    }
                    
                    # Find optimal permutation
                    optimal = engine.find_optimal_permutation(
                        base_nodes=seed_nodes,
                        objective=objective,
                        permutation_count=permutation_count
                    )
                    
                    # Display results
                    st.success(f"Found optimal permutation with {optimal['optimal_permutation']['active_count']} active nodes")
                    
                    # Display optimal permutation
                    st.subheader("Optimal Permutation")
                    
                    # Display statistics
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Active Nodes", optimal["optimal_permutation"]["active_count"])
                    
                    with col2:
                        st.metric("Component Coverage", f"{optimal['optimal_permutation']['component_coverage']:.1%}")
                    
                    with col3:
                        st.metric("Average Activation", f"{optimal['optimal_permutation']['avg_activation']:.2f}")
                    
                    with col4:
                        st.metric("Permutations Tested", len(optimal["all_results"]))
                    
                    # Comparison chart
                    st.subheader("Permutation Comparison")
                    
                    # Prepare data for bar chart
                    permutation_ids = list(optimal["all_results"].keys())
                    
                    coverage_values = [
                        optimal["all_results"][p_id]["component_coverage"]
                        for p_id in permutation_ids
                    ]
                    
                    activation_values = [
                        optimal["all_results"][p_id]["avg_activation"]
                        for p_id in permutation_ids
                    ]
                    
                    # Highlight optimal permutation
                    optimal_id = optimal["optimal_permutation"]["permutation_id"]
                    optimal_index = permutation_ids.index(optimal_id)
                    
                    # Create color arrays with optimal highlighted
                    coverage_colors = ["#3366CC"] * len(permutation_ids)
                    coverage_colors[optimal_index] = "#FF9900"
                    
                    activation_colors = ["#DC3912"] * len(permutation_ids)
                    activation_colors[optimal_index] = "#FF9900"
                    
                    # Create bar chart
                    fig = {
                        "data": [
                            {
                                "x": permutation_ids,
                                "y": coverage_values,
                                "type": "bar",
                                "name": "Component Coverage",
                                "marker": {"color": coverage_colors}
                            },
                            {
                                "x": permutation_ids,
                                "y": activation_values,
                                "type": "bar",
                                "name": "Average Activation",
                                "marker": {"color": activation_colors}
                            }
                        ],
                        "layout": {
                            "title": "Permutation Performance Comparison",
                            "xaxis": {"title": "Permutation ID"},
                            "yaxis": {"title": "Value"},
                            "height": 400,
                            "barmode": "group"
                        }
                    }
                    
                    st.plotly_chart(fig)
                    
                    # Show active components in optimal permutation
                    st.subheader("Active Components in Optimal Permutation")
                    
                    # Get component nodes
                    component_nodes = [
                        node_id for node_id in optimal["optimal_permutation"]["simulation"]["active_nodes"]
                        if node_id.startswith("component:")
                    ]
                    
                    if component_nodes:
                        # Display components
                        for node_id in component_nodes:
                            node = network.get_node(node_id)
                            if node:
                                st.markdown(f"- **{node.content}** (Activation: {node.activation:.2f})")
                    else:
                        st.info("No component nodes are active in the optimal permutation")
                else:
                    st.error(f"Unable to create base simulation for concept: {base_concept}")
    
    # Concept Mapping tab
    with tab4:
        st.header("Concept Mapping")
        
        st.markdown("""
        Generate concept maps showing relationships between different concepts
        based on their activation patterns in the neural network.
        """)
        
        # Central concept
        central_concept = st.text_input("Central Concept", placeholder="Enter a central concept")
        
        # Related concepts
        related_concepts = st.text_input(
            "Related Concepts (comma-separated)",
            placeholder="Enter related concepts, separated by commas"
        )
        
        # Map depth
        map_depth = st.slider("Map Depth", min_value=1, max_value=3, value=2)
        
        # Generate concept map
        if central_concept and st.button("Generate Concept Map"):
            with st.spinner(f"Generating concept map for: {central_concept}"):
                # Parse related concepts
                related = [c.strip() for c in related_concepts.split(",")] if related_concepts else None
                
                # Generate concept map
                concept_map = engine.generate_concept_map(
                    central_concept=central_concept,
                    related_concepts=related,
                    depth=map_depth
                )
                
                if concept_map:
                    # Display results
                    st.success(f"Generated concept map with {len(concept_map['connections'])} connections")
                    
                    # Display central concept
                    st.subheader(f"Central Concept: {central_concept}")
                    st.markdown(f"**Active Components:** {len(concept_map['central']['components'])}")
                    
                    # Create network graph
                    nodes = [{"id": central_concept, "group": 1}]
                    
                    # Add related concepts as nodes
                    if related:
                        for concept in related:
                            nodes.append({"id": concept, "group": 2})
                    
                    # Add connections
                    edges = []
                    for connection in concept_map["connections"]:
                        edges.append({
                            "source": connection["source"],
                            "target": connection["target"],
                            "value": connection["strength"] * 10  # Scale for visualization
                        })
                    
                    # Create network visualization
                    graph_data = {"nodes": nodes, "links": edges}
                    
                    # Convert to JSON for visualization
                    graph_json = json.dumps(graph_data)
                    
                    # Create HTML for force-directed graph
                    html = f"""
                    <style>
                    .links line {{
                      stroke: #999;
                      stroke-opacity: 0.6;
                    }}
                    
                    .nodes circle {{
                      stroke: #fff;
                      stroke-width: 1.5px;
                    }}
                    
                    text {{
                      font-family: sans-serif;
                      font-size: 10px;
                    }}
                    </style>
                    
                    <svg width="700" height="500"></svg>
                    
                    <script src="https://d3js.org/d3.v4.min.js"></script>
                    <script>
                    var graph = {graph_json};
                    
                    var svg = d3.select("svg"),
                        width = +svg.attr("width"),
                        height = +svg.attr("height");
                    
                    var color = d3.scaleOrdinal(d3.schemeCategory20);
                    
                    var simulation = d3.forceSimulation()
                        .force("link", d3.forceLink().id(function(d) {{ return d.id; }}))
                        .force("charge", d3.forceManyBody().strength(-300))
                        .force("center", d3.forceCenter(width / 2, height / 2));
                    
                    var link = svg.append("g")
                        .attr("class", "links")
                      .selectAll("line")
                      .data(graph.links)
                      .enter().append("line")
                        .attr("stroke-width", function(d) {{ return Math.sqrt(d.value); }});
                    
                    var node = svg.append("g")
                        .attr("class", "nodes")
                      .selectAll("g")
                      .data(graph.nodes)
                      .enter().append("g")
                    
                    var circles = node.append("circle")
                        .attr("r", function(d) {{ return d.group === 1 ? 15 : 10; }})
                        .attr("fill", function(d) {{ return d.group === 1 ? "#ff9900" : "#3366cc"; }})
                        .call(d3.drag()
                            .on("start", dragstarted)
                            .on("drag", dragged)
                            .on("end", dragended));
                    
                    var labels = node.append("text")
                        .text(function(d) {{
                          return d.id;
                        }})
                        .attr('x', 12)
                        .attr('y', 3);
                    
                    node.append("title")
                        .text(function(d) {{ return d.id; }});
                    
                    simulation
                        .nodes(graph.nodes)
                        .on("tick", ticked);
                    
                    simulation.force("link")
                        .links(graph.links);
                    
                    function ticked() {{
                      link
                          .attr("x1", function(d) {{ return d.source.x; }})
                          .attr("y1", function(d) {{ return d.source.y; }})
                          .attr("x2", function(d) {{ return d.target.x; }})
                          .attr("y2", function(d) {{ return d.target.y; }});
                    
                      node
                          .attr("transform", function(d) {{
                            return "translate(" + d.x + "," + d.y + ")";
                          }})
                    }}
                    
                    function dragstarted(d) {{
                      if (!d3.event.active) simulation.alphaTarget(0.3).restart();
                      d.fx = d.x;
                      d.fy = d.y;
                    }}
                    
                    function dragged(d) {{
                      d.fx = d3.event.x;
                      d.fy = d3.event.y;
                    }}
                    
                    function dragended(d) {{
                      if (!d3.event.active) simulation.alphaTarget(0);
                      d.fx = null;
                      d.fy = null;
                    }}
                    </script>
                    """
                    
                    # Display the graph
                    st.components.v1.html(html, height=520)
                    
                    # Connection details
                    st.subheader("Connection Details")
                    
                    for connection in concept_map["connections"]:
                        with st.expander(f"{connection['source']} → {connection['target']} (Strength: {connection['strength']:.2f})"):
                            st.markdown("**Common Components:**")
                            for component in connection["common_components"]:
                                st.markdown(f"- {component}")
                else:
                    st.error(f"Unable to generate concept map for: {central_concept}")