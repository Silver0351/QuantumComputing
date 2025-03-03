import streamlit as st
import streamlit.components.v1 as components
import numpy as np
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)

class IsomorphicNodeNetwork:
    """Manages isomorphic node string networks in temporal flux space with tensor support"""

    def __init__(self):
        self.node_strings: Dict[str, np.ndarray] = {}
        self.temporal_mappings: Dict[str, float] = {}
        self.interpolation_cache: Dict[str, np.ndarray] = {}
        self.tensor_flux_environment: Dict[str, np.ndarray] = {}
        self.flux_patterns: Dict[str, List[float]] = {}
        self.rank1_decompositions: Dict[str, Tuple[np.ndarray, np.ndarray]] = {}

    def generate_node_string(self, temporal_coords: Tuple[float, float, float]) -> str:
        """Generate an isomorphic node string from temporal coordinates"""
        try:
            # Create unique identifier for the node string
            node_id = f"node_{hash(temporal_coords)}"

            # Generate isomorphic mapping vector with tensor components
            vector = np.array([
                np.sin(temporal_coords[0]) * np.cos(temporal_coords[1]),
                np.sin(temporal_coords[0]) * np.sin(temporal_coords[1]),
                np.cos(temporal_coords[0]) * np.exp(temporal_coords[2])
            ])

            # Calculate tensor flux components with rank-1 decomposition
            flux_tensor = self._calculate_flux_tensor(vector, temporal_coords)
            u, v = self._compute_rank1_decomposition(flux_tensor)

            self.node_strings[node_id] = vector
            self.temporal_mappings[node_id] = sum(temporal_coords)
            self.tensor_flux_environment[node_id] = flux_tensor
            self.rank1_decompositions[node_id] = (u, v)

            # Store flux pattern for visualization
            self.flux_patterns[node_id] = self._extract_flux_pattern(flux_tensor)

            return node_id
        except Exception as e:
            logger.error(f"Error generating node string: {e}")
            return ""

    def _calculate_flux_tensor(self, vector: np.ndarray, coords: Tuple[float, float, float]) -> np.ndarray:
        """Calculate the flux tensor with transpose operations"""
        try:
            # Create base tensor from vector outer product
            tensor = np.outer(vector, vector)

            # Add temporal coupling with transpose operations
            temporal_coupling = np.exp(-np.abs(np.subtract.outer(coords, coords)))
            tensor = tensor + tensor.T * temporal_coupling

            # Ensure Hermitian property for quantum consistency
            tensor = (tensor + tensor.T) / 2

            # Apply normalization
            tensor /= np.linalg.norm(tensor, 'fro')

            return tensor
        except Exception as e:
            logger.error(f"Error calculating flux tensor: {e}")
            return np.zeros((3, 3))

    def _compute_rank1_decomposition(self, tensor: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Compute rank-1 decomposition for optimization"""
        try:
            # Use SVD to get principal components
            u, s, vh = np.linalg.svd(tensor)
            # Return dominant left and right singular vectors
            return u[:, 0] * np.sqrt(s[0]), vh[0, :] * np.sqrt(s[0])
        except Exception as e:
            logger.error(f"Error computing rank-1 decomposition: {e}")
            return np.zeros(3), np.zeros(3)

    def _extract_flux_pattern(self, tensor: np.ndarray) -> List[float]:
        """Extract visualization pattern from flux tensor"""
        try:
            # Calculate eigenvalues of the symmetrized tensor
            eigenvals = np.linalg.eigvals((tensor + tensor.T) / 2)
            # Take real parts and normalize
            pattern = [float(abs(val.real)) for val in eigenvals]
            return pattern
        except Exception as e:
            logger.error(f"Error extracting flux pattern: {e}")
            return [0.0, 0.0, 0.0]

    def interpolate_network(self, node_ids: List[str]) -> Optional[np.ndarray]:
        """Perform holographic interpolation with tensor flux and rank-1 optimization"""
        try:
            if not all(nid in self.node_strings for nid in node_ids):
                return None

            # Create interpolation key
            cache_key = "_".join(sorted(node_ids))

            if cache_key in self.interpolation_cache:
                return self.interpolation_cache[cache_key]

            # Gather vectors and rank-1 components
            vectors = [self.node_strings[nid] for nid in node_ids]
            u_vectors = [self.rank1_decompositions[nid][0] for nid in node_ids]
            v_vectors = [self.rank1_decompositions[nid][1] for nid in node_ids]
            temporal_weights = [self.temporal_mappings[nid] for nid in node_ids]

            # Weighted average in holographic space
            interpolated_vector = np.average(vectors, weights=temporal_weights, axis=0)

            # Apply optimized tensor flux correction using rank-1 components
            flux_factor = np.exp(-sum(temporal_weights))
            for u, v in zip(u_vectors, v_vectors):
                # Efficient rank-1 update
                interpolated_vector += flux_factor * np.dot(u, interpolated_vector) * v

            # Normalize result
            interpolated_vector /= np.linalg.norm(interpolated_vector)

            self.interpolation_cache[cache_key] = interpolated_vector
            return interpolated_vector

        except Exception as e:
            logger.error(f"Error interpolating network: {e}")
            return None

    def get_flux_patterns(self) -> Dict[str, List[float]]:
        """Get current flux patterns for visualization"""
        return self.flux_patterns

# Global instance
node_network = IsomorphicNodeNetwork()

def render_holographic_calc():
    """Render the holographic calculus visualization with isomorphic node support"""
    # Load the HTML file with enhanced visualization
    with open('assets/holographic_calc.html', 'r') as f:
        html_content = f.read()

    # Embed the visualization with appropriate height
    components.html(html_content, height=600)

def show_holographic_controls():
    """Show controls for the holographic visualization"""
    st.sidebar.markdown("### 🎯 Holographic Controls")

    # Add control explanations with node string information
    st.sidebar.markdown("""
    **Interactive Features:**
    - Drag points to manipulate quantum states
    - Observe isomorphic node string formation
    - Monitor temporal flux patterns in tensor space
    - View neural network interpolation with tensor corrections
    - Analyze eigenvalue patterns in the flux environment
    - Track rank-1 decomposition optimization
    """)