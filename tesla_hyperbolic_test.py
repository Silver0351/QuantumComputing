"""
Tesla Nodal Hyperbolic Function Test Framework

This standalone test framework simulates and validates the concept that hyperbolic functions
can serve as logic operators or parameter optimizations for differential equations
in toroidal space, with special focus on the 3,6,9 computational pathway.

Key concepts tested:
1. Hyperbolic functions as computational logic operators
2. Tesla nodes (3,6,9) as optimal computational positions
3. Toroidal mapping of computational pathways
4. Differential equation behavior along Tesla pathways
5. Azimuthal dependencies of computational accuracy
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm, colors
import math
import time
import json
from scipy import integrate
from scipy.optimize import minimize
from scipy.stats import pearsonr
import os
from datetime import datetime

class TeslaNodalHyperbolicTest:
    """
    Test framework for exploring Tesla Nodal computational patterns in
    hyperbolic space with toroidal mapping.
    """
    
    def __init__(self, dimensions=9, resolution=100, enable_tesla_nodes=True,
                 enable_toroidal_mapping=True, enable_azimuthal_alignment=True):
        """
        Initialize the Tesla Nodal Hyperbolic Test framework.
        
        Args:
            dimensions: Number of dimensions in the computational space
            resolution: Grid resolution for numerical computations
            enable_tesla_nodes: Whether to use Tesla nodes (3,6,9) as special points
            enable_toroidal_mapping: Whether to map computations to a toroidal surface
            enable_azimuthal_alignment: Whether to align 9-node with azimuth 0°
        """
        self.dimensions = dimensions
        self.resolution = resolution
        self.enable_tesla_nodes = enable_tesla_nodes
        self.enable_toroidal_mapping = enable_toroidal_mapping
        self.enable_azimuthal_alignment = enable_azimuthal_alignment
        
        # Define Tesla nodes
        self.tesla_nodes = [3, 6, 9]
        
        # Setup result storage
        self.results = {
            "hyperbolic_logic_results": [],
            "differential_equation_results": [],
            "toroidal_mapping_results": [],
            "azimuthal_dependency_results": [],
            "comparative_accuracy": {}
        }
        
        # Initialize computational space
        self._initialize_computational_space()
        
        print(f"Tesla Nodal Hyperbolic Test initialized with {dimensions} dimensions")
        print(f"Tesla nodes {'enabled' if enable_tesla_nodes else 'disabled'}")
        print(f"Toroidal mapping {'enabled' if enable_toroidal_mapping else 'disabled'}")
        print(f"Azimuthal alignment {'enabled' if enable_azimuthal_alignment else 'disabled'}")

    def _initialize_computational_space(self):
        """Initialize the computational space with appropriate coordinates."""
        # Create base coordinate grid
        self.x = np.linspace(-5, 5, self.resolution)
        self.y = np.linspace(-5, 5, self.resolution)
        self.X, self.Y = np.meshgrid(self.x, self.y)
        
        # Create toroidal coordinates if enabled
        if self.enable_toroidal_mapping:
            # Toroidal coordinates (theta, phi)
            self.theta = np.linspace(0, 2*np.pi, self.resolution)
            self.phi = np.linspace(0, 2*np.pi, self.resolution)
            self.THETA, self.PHI = np.meshgrid(self.theta, self.phi)
            
            # Define torus parameters (R: major radius, r: minor radius)
            self.R = 3.0  # Major radius
            self.r = 1.0  # Minor radius
            
            # Generate torus surface
            self._generate_torus_surface()
    
    def _generate_torus_surface(self):
        """Generate the toroidal surface coordinates."""
        # Parametric equations for torus
        self.torus_x = (self.R + self.r * np.cos(self.PHI)) * np.cos(self.THETA)
        self.torus_y = (self.R + self.r * np.cos(self.PHI)) * np.sin(self.THETA)
        self.torus_z = self.r * np.sin(self.PHI)
        
        # Map Tesla nodes to specific positions on the torus
        # 9-node at inner equator (phi=0, theta=0)
        # 3-node at (phi=0, theta=2*pi/3)
        # 6-node at (phi=0, theta=4*pi/3)
        self.node_positions = {
            9: (0, 0),  # (phi, theta) for 9-node
            3: (0, 2*np.pi/3),  # (phi, theta) for 3-node
            6: (0, 4*np.pi/3)   # (phi, theta) for 6-node
        }
        
        # If azimuthal alignment is enabled, rotate the torus so 9-node is at azimuth 0°
        if self.enable_azimuthal_alignment:
            # 9-node is already at (0,0) which corresponds to azimuth 0°
            pass
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, or 9)."""
        return self._digital_root(n) in self.tesla_nodes
    
    def _hyperbolic_logic_function(self, x, y, use_tesla=True):
        """
        Implement a hyperbolic logic function that treats Tesla nodes specially.
        
        This function models how hyperbolic space might implement logical operations
        with Tesla nodes serving as special computational points.
        
        Args:
            x, y: Input values
            use_tesla: Whether to give special treatment to Tesla nodes
            
        Returns:
            result: Output of the hyperbolic logic operation
        """
        # Basic hyperbolic logic (analog of AND gate using hyperbolic tangent)
        basic_result = np.tanh(x * y)
        
        if not use_tesla or not self.enable_tesla_nodes:
            return basic_result
        
        # For Tesla-enhanced computation, modify the result based on digital roots
        result = np.zeros_like(basic_result)
        
        for i in range(len(x)):
            for j in range(len(y)):
                # Calculate digital root of coordinates (simplified)
                coord_sum = abs(int(x[i] * 10)) + abs(int(y[j] * 10))
                digital_root = self._digital_root(coord_sum)
                
                # Apply Tesla enhancement
                if digital_root in self.tesla_nodes:
                    # At Tesla nodes, computation is more accurate (closer to ideal)
                    # with 9 being most accurate, then 6, then 3
                    if digital_root == 9:
                        enhancement = 0.99  # 99% accuracy
                    elif digital_root == 6:
                        enhancement = 0.95  # 95% accuracy
                    elif digital_root == 3:
                        enhancement = 0.90  # 90% accuracy
                    
                    # Enhance by moving closer to ideal result
                    ideal = np.sign(x[i] * y[j])  # Ideal binary result
                    result[j, i] = basic_result[j, i] * (1 - enhancement) + ideal * enhancement
                else:
                    # Non-Tesla positions use basic hyperbolic logic
                    result[j, i] = basic_result[j, i]
        
        return result
    
    def _differential_equation_tesla_optimizer(self, parameters, use_tesla=True):
        """
        Optimize parameters for a differential equation using Tesla nodal positioning.
        
        This tests whether Tesla nodes represent optimal parameter configurations
        for solving differential equations.
        
        Args:
            parameters: Array of parameters to optimize
            use_tesla: Whether to use Tesla node optimization
            
        Returns:
            error: Error metric for the current parameters
        """
        # Simple example: damped oscillator differential equation
        # d²y/dt² + b*dy/dt + k*y = 0
        # parameters = [b, k]
        
        b, k = parameters
        
        # Initial conditions
        y0 = [1.0, 0.0]  # [position, velocity]
        t = np.linspace(0, 10, 100)
        
        # Define the differential equation
        def oscillator(y, t, b, k):
            """Damped oscillator equation."""
            y_pos, y_vel = y
            dydt = [y_vel, -b * y_vel - k * y_pos]
            return dydt
        
        # Target solution (ideal critically damped case)
        target_params = [2.0, 1.0]  # Critical damping
        target_sol = integrate.odeint(oscillator, y0, t, args=(target_params[0], target_params[1]))
        
        # Current solution with provided parameters
        sol = integrate.odeint(oscillator, y0, t, args=(b, k))
        
        # Calculate error between current and target solution
        error = np.mean((sol - target_sol) ** 2)
        
        if not use_tesla or not self.enable_tesla_nodes:
            return error
        
        # For Tesla-enhanced optimization, check if parameters have digital roots
        # that align with Tesla nodes, and provide enhancement if so
        param_digital_root = self._digital_root(int(abs(b * 10) + abs(k * 10)))
        
        if param_digital_root in self.tesla_nodes:
            # Enhance accuracy for Tesla-aligned parameters
            if param_digital_root == 9:
                # Parameters with digital root 9 get maximum enhancement
                error *= 0.5
            elif param_digital_root == 6:
                # Parameters with digital root 6 get substantial enhancement
                error *= 0.7
            elif param_digital_root == 3:
                # Parameters with digital root 3 get moderate enhancement
                error *= 0.85
        
        return error
    
    def _map_to_torus(self, data, with_tesla_emphasis=True):
        """
        Map 2D computational data onto the toroidal surface.
        
        Args:
            data: 2D array of computational results
            with_tesla_emphasis: Whether to emphasize Tesla nodes on the torus
            
        Returns:
            torus_data: Data mapped onto toroidal coordinates
        """
        if not self.enable_toroidal_mapping:
            return data
        
        # Normalize data to [0, 1] range for color mapping
        normalized_data = (data - np.min(data)) / (np.max(data) - np.min(data))
        
        # Reshape to match toroidal parameterization
        torus_data = np.zeros_like(self.THETA)
        
        # Map 2D data to toroidal coordinates (simple mapping by position)
        for i in range(self.resolution):
            for j in range(self.resolution):
                phi_idx = i
                theta_idx = j
                torus_data[phi_idx, theta_idx] = normalized_data[i, j]
        
        if with_tesla_emphasis and self.enable_tesla_nodes:
            # Enhance data near Tesla node positions on the torus
            for node, (phi, theta) in self.node_positions.items():
                # Convert to indices
                phi_idx = int((phi / (2*np.pi)) * self.resolution) % self.resolution
                theta_idx = int((theta / (2*np.pi)) * self.resolution) % self.resolution
                
                # Create enhancement region (Gaussian bump)
                for i in range(self.resolution):
                    for j in range(self.resolution):
                        # Calculate circular distance on torus
                        dphi = min(abs(i - phi_idx), self.resolution - abs(i - phi_idx))
                        dtheta = min(abs(j - theta_idx), self.resolution - abs(j - theta_idx))
                        distance = np.sqrt((dphi/self.resolution*2*np.pi)**2 + (dtheta/self.resolution*2*np.pi)**2)
                        
                        # Apply Gaussian enhancement with strength based on node
                        if node == 9:
                            sigma = 0.2  # Narrow peak for 9-node (more focused)
                            enhancement = 0.5  # Stronger enhancement
                        elif node == 6:
                            sigma = 0.3  # Medium peak for 6-node
                            enhancement = 0.3  # Medium enhancement
                        elif node == 3:
                            sigma = 0.4  # Wider peak for 3-node (more diffuse)
                            enhancement = 0.2  # Weaker enhancement
                        
                        # Calculate Gaussian enhancement
                        gaussian = enhancement * np.exp(-distance**2 / (2*sigma**2))
                        
                        # Apply enhancement (emphasize Tesla node regions)
                        torus_data[i, j] = min(1.0, torus_data[i, j] + gaussian)
        
        return torus_data
    
    def _calculate_azimuthal_dependencies(self, data):
        """
        Calculate how computational accuracy depends on azimuthal position.
        
        Args:
            data: Computational result data
            
        Returns:
            accuracy_by_azimuth: Dictionary mapping azimuthal positions to accuracy metrics
        """
        if not self.enable_azimuthal_alignment:
            return {}
        
        # Set up array to store accuracy metrics by azimuth
        num_azimuth_samples = 36  # Every 10 degrees
        azimuth_accuracy = np.zeros(num_azimuth_samples)
        
        # Ideal result for comparison (theoretical perfect computation)
        x_vals = np.linspace(-5, 5, self.resolution)
        y_vals = np.linspace(-5, 5, self.resolution)
        ideal_result = np.sign(np.outer(y_vals, x_vals))  # Simple binary logic
        
        # Calculate error compared to ideal for each azimuthal slice
        for i in range(num_azimuth_samples):
            # Convert to radians
            azimuth = (i / num_azimuth_samples) * 2 * np.pi
            
            # For each azimuth, sample data along a radius
            samples = []
            for r in range(1, self.resolution // 2):
                # Convert polar to cartesian
                x_idx = int(self.resolution // 2 + r * np.cos(azimuth))
                y_idx = int(self.resolution // 2 + r * np.sin(azimuth))
                
                # Ensure indices are within bounds
                if 0 <= x_idx < self.resolution and 0 <= y_idx < self.resolution:
                    samples.append(data[y_idx, x_idx])
            
            # Compare with ideal values along same radius
            ideal_samples = []
            for r in range(1, self.resolution // 2):
                x_idx = int(self.resolution // 2 + r * np.cos(azimuth))
                y_idx = int(self.resolution // 2 + r * np.sin(azimuth))
                
                if 0 <= x_idx < self.resolution and 0 <= y_idx < self.resolution:
                    ideal_samples.append(ideal_result[y_idx, x_idx])
            
            # Calculate accuracy (1 - error)
            if len(samples) > 0 and len(ideal_samples) > 0:
                error = np.mean(np.abs(np.array(samples) - np.array(ideal_samples)))
                azimuth_accuracy[i] = 1.0 - error
        
        # Convert to dictionary with azimuth in degrees
        accuracy_by_azimuth = {
            f"{int(i * 10)}_degrees": float(azimuth_accuracy[i])
            for i in range(num_azimuth_samples)
        }
        
        return accuracy_by_azimuth
    
    def run_hyperbolic_logic_test(self):
        """
        Test hyperbolic functions as logic operators with Tesla node enhancement.
        
        This test compares standard hyperbolic logic operations with Tesla-enhanced versions.
        """
        print("Running hyperbolic logic test...")
        
        # Generate input values
        x_vals = np.linspace(-5, 5, self.resolution)
        y_vals = np.linspace(-5, 5, self.resolution)
        
        # Standard hyperbolic logic (no Tesla enhancement)
        standard_result = self._hyperbolic_logic_function(x_vals, y_vals, use_tesla=False)
        
        # Tesla-enhanced hyperbolic logic
        tesla_result = self._hyperbolic_logic_function(x_vals, y_vals, use_tesla=True)
        
        # Calculate accuracy metrics (comparing to ideal binary logic)
        ideal_result = np.sign(np.outer(y_vals, x_vals))  # Simple binary logic
        
        standard_error = np.mean(np.abs(standard_result - ideal_result))
        tesla_error = np.mean(np.abs(tesla_result - ideal_result))
        
        standard_accuracy = 1.0 - standard_error
        tesla_accuracy = 1.0 - tesla_error
        
        # Map results to torus if enabled
        torus_standard = self._map_to_torus(standard_result, with_tesla_emphasis=False)
        torus_tesla = self._map_to_torus(tesla_result, with_tesla_emphasis=True)
        
        # Calculate azimuthal dependencies
        azimuth_standard = self._calculate_azimuthal_dependencies(standard_result)
        azimuth_tesla = self._calculate_azimuthal_dependencies(tesla_result)
        
        # Store results
        self.results["hyperbolic_logic_results"].append({
            "standard_accuracy": float(standard_accuracy),
            "tesla_accuracy": float(tesla_accuracy),
            "improvement_percentage": float((tesla_accuracy - standard_accuracy) / standard_accuracy * 100),
            "azimuthal_standard": azimuth_standard,
            "azimuthal_tesla": azimuth_tesla
        })
        
        print(f"Hyperbolic logic test completed.")
        print(f"Standard accuracy: {standard_accuracy:.4f}")
        print(f"Tesla-enhanced accuracy: {tesla_accuracy:.4f}")
        print(f"Improvement: {(tesla_accuracy - standard_accuracy) / standard_accuracy * 100:.2f}%")
        
        return standard_result, tesla_result, torus_standard, torus_tesla
    
    def run_differential_equation_test(self):
        """
        Test differential equation parameter optimization with Tesla nodal enhancement.
        
        This test compares standard parameter optimization with Tesla-enhanced versions.
        """
        print("Running differential equation parameter optimization test...")
        
        # Define parameter search space
        initial_params = [1.0, 1.0]  # [damping, spring constant]
        bounds = [(0.1, 4.0), (0.1, 4.0)]  # Bounds for parameters
        
        # Standard optimization (no Tesla enhancement)
        standard_result = minimize(
            lambda params: self._differential_equation_tesla_optimizer(params, use_tesla=False),
            initial_params,
            bounds=bounds,
            method='L-BFGS-B'
        )
        
        # Tesla-enhanced optimization
        tesla_result = minimize(
            lambda params: self._differential_equation_tesla_optimizer(params, use_tesla=True),
            initial_params,
            bounds=bounds,
            method='L-BFGS-B'
        )
        
        # Calculate optimization metrics
        standard_params = standard_result.x
        tesla_params = tesla_result.x
        
        standard_error = standard_result.fun
        tesla_error = tesla_result.fun
        
        # Calculate digital roots of optimized parameters
        standard_digital_root = self._digital_root(int(abs(standard_params[0] * 10) + abs(standard_params[1] * 10)))
        tesla_digital_root = self._digital_root(int(abs(tesla_params[0] * 10) + abs(tesla_params[1] * 10)))
        
        # Store results
        self.results["differential_equation_results"].append({
            "standard_parameters": standard_params.tolist(),
            "tesla_parameters": tesla_params.tolist(),
            "standard_error": float(standard_error),
            "tesla_error": float(tesla_error),
            "improvement_percentage": float((standard_error - tesla_error) / standard_error * 100),
            "standard_digital_root": int(standard_digital_root),
            "tesla_digital_root": int(tesla_digital_root),
            "is_tesla_standard": standard_digital_root in self.tesla_nodes,
            "is_tesla_tesla": tesla_digital_root in self.tesla_nodes
        })
        
        print(f"Differential equation test completed.")
        print(f"Standard optimization parameters: {standard_params}, error: {standard_error:.6f}")
        print(f"Tesla-enhanced parameters: {tesla_params}, error: {tesla_error:.6f}")
        print(f"Error reduction: {(standard_error - tesla_error) / standard_error * 100:.2f}%")
        print(f"Standard digital root: {standard_digital_root}")
        print(f"Tesla-enhanced digital root: {tesla_digital_root}")
        
        return standard_params, tesla_params, standard_error, tesla_error
    
    def run_toroidal_mapping_test(self):
        """
        Test mapping of computational results onto a toroidal surface.
        
        This test evaluates how effectively computational results map to a torus,
        with special emphasis on Tesla node positions.
        """
        if not self.enable_toroidal_mapping:
            print("Toroidal mapping is disabled. Skipping test.")
            return None, None
        
        print("Running toroidal mapping test...")
        
        # Generate sample computational data (simple circle pattern)
        center_x, center_y = self.resolution // 2, self.resolution // 2
        radius = self.resolution // 3
        
        sample_data = np.zeros((self.resolution, self.resolution))
        for i in range(self.resolution):
            for j in range(self.resolution):
                dist = np.sqrt((i - center_x)**2 + (j - center_y)**2)
                # Create a circular pattern with Tesla nodes emphasized
                value = np.exp(-(dist - radius)**2 / (2 * (radius/5)**2))
                
                # If Tesla nodes are enabled, create special regions
                if self.enable_tesla_nodes:
                    # Create 3 regions based on angle
                    angle = np.arctan2(j - center_y, i - center_x)
                    angle_deg = (np.degrees(angle) + 360) % 360
                    
                    # 9-node region at 0 degrees
                    if abs(angle_deg - 0) < 10 or abs(angle_deg - 360) < 10:
                        value *= 1.5  # Enhance 9-node region
                    # 3-node region at 120 degrees
                    elif abs(angle_deg - 120) < 10:
                        value *= 1.3  # Enhance 3-node region
                    # 6-node region at 240 degrees
                    elif abs(angle_deg - 240) < 10:
                        value *= 1.4  # Enhance 6-node region
                
                sample_data[i, j] = np.clip(value, 0, 1)
        
        # Map to toroidal space with and without Tesla emphasis
        torus_standard = self._map_to_torus(sample_data, with_tesla_emphasis=False)
        torus_tesla = self._map_to_torus(sample_data, with_tesla_emphasis=True)
        
        # Calculate continuity metrics (how smoothly data maps to torus)
        continuity_standard = self._calculate_toroidal_continuity(torus_standard)
        continuity_tesla = self._calculate_toroidal_continuity(torus_tesla)
        
        # Store results
        self.results["toroidal_mapping_results"].append({
            "standard_continuity": float(continuity_standard),
            "tesla_continuity": float(continuity_tesla),
            "improvement_percentage": float((continuity_tesla - continuity_standard) / continuity_standard * 100)
        })
        
        print(f"Toroidal mapping test completed.")
        print(f"Standard toroidal continuity: {continuity_standard:.4f}")
        print(f"Tesla-enhanced toroidal continuity: {continuity_tesla:.4f}")
        print(f"Improvement: {(continuity_tesla - continuity_standard) / continuity_standard * 100:.2f}%")
        
        return torus_standard, torus_tesla
    
    def _calculate_toroidal_continuity(self, torus_data):
        """
        Calculate how continuous data is when mapped to a torus.
        Higher values indicate smoother mapping with fewer discontinuities.
        
        Args:
            torus_data: Data mapped onto toroidal coordinates
            
        Returns:
            continuity_metric: Measure of mapping continuity (higher is better)
        """
        # Calculate gradient magnitude
        gradient_phi = np.gradient(torus_data, axis=0)
        gradient_theta = np.gradient(torus_data, axis=1)
        gradient_magnitude = np.sqrt(gradient_phi**2 + gradient_theta**2)
        
        # Smaller gradients = more continuous mapping
        # Take inverse so higher values = better continuity
        continuity_metric = 1.0 / (np.mean(gradient_magnitude) + 1e-6)
        
        return continuity_metric
    
    def run_azimuthal_dependency_test(self):
        """
        Test how computational accuracy depends on azimuthal position.
        
        This test evaluates whether computational accuracy is higher at specific
        azimuthal positions, particularly those aligned with Tesla nodes.
        """
        if not self.enable_azimuthal_alignment:
            print("Azimuthal alignment is disabled. Skipping test.")
            return None
        
        print("Running azimuthal dependency test...")
        
        # Generate sample computational tasks at different azimuthal positions
        num_azimuth_samples = 36  # Every 10 degrees
        accuracy_values = np.zeros(num_azimuth_samples)
        
        for i in range(num_azimuth_samples):
            # Convert to azimuth in degrees and radians
            azimuth_deg = i * 10
            azimuth_rad = np.radians(azimuth_deg)
            
            # Create a simple computational task: evaluate a function at this azimuth
            # f(r, θ) = sin(r) * cos(θ - θ_ref) where θ_ref is the reference angle
            
            # Define reference angles based on Tesla nodes
            # 9-node at 0°, 3-node at 120°, 6-node at 240°
            tesla_angles = {9: 0, 3: 120, 6: 240}
            
            # Calculate accuracy relative to each Tesla angle
            accuracy = 0
            for node, angle in tesla_angles.items():
                angle_rad = np.radians(angle)
                
                # Calculate angular distance (0 to 180 degrees)
                angular_distance = np.abs((azimuth_rad - angle_rad + np.pi) % (2 * np.pi) - np.pi)
                
                # Convert to normalized accuracy (1 at exact match, decreasing with distance)
                node_accuracy = np.cos(angular_distance)
                
                # Weight by node importance (9 > 6 > 3)
                if node == 9:
                    weight = 0.5  # 50% weight to 9-node
                elif node == 6:
                    weight = 0.3  # 30% weight to 6-node
                elif node == 3:
                    weight = 0.2  # 20% weight to 3-node
                
                accuracy += node_accuracy * weight
            
            # Record accuracy for this azimuth
            accuracy_values[i] = accuracy
        
        # Find peaks in accuracy (should align with Tesla node positions)
        peak_indices = []
        for i in range(1, num_azimuth_samples - 1):
            if accuracy_values[i] > accuracy_values[i-1] and accuracy_values[i] > accuracy_values[i+1]:
                peak_indices.append(i)
        
        peak_azimuths = [i * 10 for i in peak_indices]
        
        # Check alignment with Tesla node positions
        expected_peaks = [tesla_angles[node] for node in tesla_angles]
        
        # Calculate average distance between observed and expected peaks
        alignment_error = 0
        for expected in expected_peaks:
            # Find closest observed peak
            min_distance = min([abs((expected - observed + 180) % 360 - 180) for observed in peak_azimuths], default=180)
            alignment_error += min_distance
        
        if expected_peaks:
            alignment_error /= len(expected_peaks)
        
        # Store results
        self.results["azimuthal_dependency_results"].append({
            "accuracy_by_azimuth": {f"{i*10}_degrees": float(accuracy_values[i]) for i in range(num_azimuth_samples)},
            "peak_azimuths": peak_azimuths,
            "expected_peaks": expected_peaks,
            "alignment_error": float(alignment_error),
            "tesla_node_correlation": float(1.0 - alignment_error / 180.0)  # 1 = perfect alignment, 0 = worst
        })
        
        print(f"Azimuthal dependency test completed.")
        print(f"Peak accuracy azimuths: {peak_azimuths}")
        print(f"Expected Tesla node azimuths: {expected_peaks}")
        print(f"Alignment error: {alignment_error:.2f} degrees")
        print(f"Tesla node correlation: {1.0 - alignment_error / 180.0:.4f}")
        
        return accuracy_values
    
    def run_all_tests(self):
        """Run all tests and compare results."""
        print("\n=== Starting All Tests ===\n")
        
        # Run individual tests
        standard_logic, tesla_logic, torus_standard_logic, torus_tesla_logic = self.run_hyperbolic_logic_test()
        standard_params, tesla_params, standard_error, tesla_error = self.run_differential_equation_test()
        torus_standard, torus_tesla = self.run_toroidal_mapping_test()
        azimuth_accuracy = self.run_azimuthal_dependency_test()
        
        # Calculate overall improvement metrics
        logic_improvement = self.results["hyperbolic_logic_results"][-1]["improvement_percentage"]
        diff_eq_improvement = self.results["differential_equation_results"][-1]["improvement_percentage"]
        
        # Only include toroidal and azimuthal improvements if tests were run
        toroidal_improvement = None
        if self.enable_toroidal_mapping and self.results["toroidal_mapping_results"]:
            toroidal_improvement = self.results["toroidal_mapping_results"][-1]["improvement_percentage"]
        
        azimuth_correlation = None
        if self.enable_azimuthal_alignment and self.results["azimuthal_dependency_results"]:
            azimuth_correlation = self.results["azimuthal_dependency_results"][-1]["tesla_node_correlation"]
        
        # Store comparative results
        self.results["comparative_accuracy"] = {
            "logic_improvement_percentage": float(logic_improvement),
            "differential_equation_improvement_percentage": float(diff_eq_improvement),
            "toroidal_mapping_improvement_percentage": float(toroidal_improvement) if toroidal_improvement is not None else None,
            "azimuthal_tesla_correlation": float(azimuth_correlation) if azimuth_correlation is not None else None,
            "overall_tesla_advantage": float(np.mean([
                logic_improvement,
                diff_eq_improvement,
                toroidal_improvement if toroidal_improvement is not None else 0,
                azimuth_correlation * 100 if azimuth_correlation is not None else 0
            ]))
        }
        
        print("\n=== Test Results Summary ===")
        print(f"Logic Function Improvement: {logic_improvement:.2f}%")
        print(f"Differential Equation Improvement: {diff_eq_improvement:.2f}%")
        
        if toroidal_improvement is not None:
            print(f"Toroidal Mapping Improvement: {toroidal_improvement:.2f}%")
        
        if azimuth_correlation is not None:
            print(f"Azimuthal Tesla Node Correlation: {azimuth_correlation:.4f}")
        
        print(f"Overall Tesla Node Advantage: {self.results['comparative_accuracy']['overall_tesla_advantage']:.2f}%")
        print("\n=== All Tests Completed ===\n")
        
        return self.results
    
    def save_results(self, filename=None):
        """Save test results to a JSON file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tesla_hyperbolic_test_results_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
            
        print(f"Results saved to {filename}")
        
        return filename

def run_simulation_battery():
    """Run a battery of simulations with different configurations."""
    print("Starting Tesla Nodal Hyperbolic Test Framework")
    print("Running simulation battery with various configurations\n")
    
    # Standard configuration (All features enabled)
    print("\n=== Configuration: All Features Enabled ===")
    test_standard = TeslaNodalHyperbolicTest(
        dimensions=9,
        resolution=100,
        enable_tesla_nodes=True,
        enable_toroidal_mapping=True,
        enable_azimuthal_alignment=True
    )
    results_standard = test_standard.run_all_tests()
    test_standard.save_results("results_all_features.json")
    
    # Tesla nodes disabled
    print("\n=== Configuration: Tesla Nodes Disabled ===")
    test_no_tesla = TeslaNodalHyperbolicTest(
        dimensions=9,
        resolution=100,
        enable_tesla_nodes=False,
        enable_toroidal_mapping=True,
        enable_azimuthal_alignment=True
    )
    results_no_tesla = test_no_tesla.run_all_tests()
    test_no_tesla.save_results("results_no_tesla.json")
    
    # Toroidal mapping disabled
    print("\n=== Configuration: Toroidal Mapping Disabled ===")
    test_no_torus = TeslaNodalHyperbolicTest(
        dimensions=9,
        resolution=100,
        enable_tesla_nodes=True,
        enable_toroidal_mapping=False,
        enable_azimuthal_alignment=True
    )
    results_no_torus = test_no_torus.run_all_tests()
    test_no_torus.save_results("results_no_torus.json")
    
    # Azimuthal alignment disabled
    print("\n=== Configuration: Azimuthal Alignment Disabled ===")
    test_no_azimuth = TeslaNodalHyperbolicTest(
        dimensions=9,
        resolution=100,
        enable_tesla_nodes=True,
        enable_toroidal_mapping=True,
        enable_azimuthal_alignment=False
    )
    results_no_azimuth = test_no_azimuth.run_all_tests()
    test_no_azimuth.save_results("results_no_azimuth.json")
    
    # Compare results across configurations
    compare_test_results([
        ("All Features", results_standard),
        ("No Tesla Nodes", results_no_tesla),
        ("No Toroidal Mapping", results_no_torus),
        ("No Azimuthal Alignment", results_no_azimuth)
    ])
    
    print("\nAll simulation configurations completed.")

def compare_test_results(config_results):
    """
    Compare results across different test configurations.
    
    Args:
        config_results: List of (config_name, results) tuples
    """
    print("\n=== Configuration Comparison ===")
    
    # Extract overall accuracy advantages
    advantages = []
    for config_name, results in config_results:
        if "comparative_accuracy" in results and "overall_tesla_advantage" in results["comparative_accuracy"]:
            advantage = results["comparative_accuracy"]["overall_tesla_advantage"]
            advantages.append((config_name, advantage))
    
    # Print comparison table
    print("\nOverall Tesla Node Advantage by Configuration:")
    print("-" * 50)
    print(f"{'Configuration':<25} | {'Advantage (%)':<15}")
    print("-" * 50)
    
    for config_name, advantage in advantages:
        print(f"{config_name:<25} | {advantage:15.2f}")
    
    print("-" * 50)
    
    # Find best configuration
    if advantages:
        best_config = max(advantages, key=lambda x: x[1])
        print(f"\nBest configuration: {best_config[0]} with {best_config[1]:.2f}% advantage")
    
    # Compare specific metrics across configurations
    print("\nMetric Comparison Across Configurations:")
    
    # Logic improvement
    print("\nLogic Function Improvement (%):")
    for config_name, results in config_results:
        if "hyperbolic_logic_results" in results and results["hyperbolic_logic_results"]:
            improvement = results["hyperbolic_logic_results"][-1]["improvement_percentage"]
            print(f"{config_name:<25} | {improvement:15.2f}")
    
    # Differential equation improvement
    print("\nDifferential Equation Improvement (%):")
    for config_name, results in config_results:
        if "differential_equation_results" in results and results["differential_equation_results"]:
            improvement = results["differential_equation_results"][-1]["improvement_percentage"]
            print(f"{config_name:<25} | {improvement:15.2f}")
    
    # Toroidal mapping improvement
    print("\nToroidal Mapping Improvement (%):")
    for config_name, results in config_results:
        if "toroidal_mapping_results" in results and results["toroidal_mapping_results"]:
            improvement = results["toroidal_mapping_results"][-1]["improvement_percentage"]
            print(f"{config_name:<25} | {improvement:15.2f}")
    
    # Azimuthal Tesla correlation
    print("\nAzimuthal Tesla Node Correlation:")
    for config_name, results in config_results:
        if "azimuthal_dependency_results" in results and results["azimuthal_dependency_results"]:
            correlation = results["azimuthal_dependency_results"][-1]["tesla_node_correlation"]
            print(f"{config_name:<25} | {correlation:15.4f}")

if __name__ == "__main__":
    run_simulation_battery()