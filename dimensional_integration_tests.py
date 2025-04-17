"""
Dimensional Extension Integration Tests

This module tests the integration of the dimensional extension framework
with existing system components, particularly the Tesla Router, Temporal-Spatial
Synchronizer, and Fractal Compression systems.
"""

import unittest
import time
import numpy as np
from dimensional_extension_prototype import DimensionalExtensionPrototype

# Mock components for integration testing
class MockTeslaRouter:
    """Mock Tesla Router component for integration testing"""
    
    def __init__(self):
        self.pathways = {}
        self.registered_dimensions = set()
    
    def register_dimension(self, dimension):
        """Register dimension with router"""
        self.registered_dimensions.add(dimension)
        return {"status": "registered", "dimension": dimension}
    
    def create_pathway(self, source_dim, target_dim, pathway_type="tesla"):
        """Create pathway between dimensions"""
        key = f"{source_dim}_to_{target_dim}"
        self.pathways[key] = {"type": pathway_type, "source": source_dim, "target": target_dim}
        return {"status": "created", "pathway": key}
    
    def get_pathway(self, source_dim, target_dim):
        """Get pathway if it exists"""
        key = f"{source_dim}_to_{target_dim}"
        return self.pathways.get(key, None)

class MockTemporalSpatialSynchronizer:
    """Mock Temporal-Spatial Synchronizer component for integration testing"""
    
    def __init__(self):
        self.mappings = {}
        self.registered_dimensions = set()
    
    def register_dimension(self, dimension):
        """Register dimension with synchronizer"""
        self.registered_dimensions.add(dimension)
        return {"status": "registered", "dimension": dimension}
    
    def create_mapping(self, spatial_dim, temporal_freq=240):
        """Create temporal-spatial mapping"""
        key = f"{spatial_dim}_{temporal_freq}"
        self.mappings[key] = {"spatial": spatial_dim, "temporal": temporal_freq}
        return {"status": "created", "mapping": key}
    
    def get_mapping(self, spatial_dim, temporal_freq=240):
        """Get mapping if it exists"""
        key = f"{spatial_dim}_{temporal_freq}"
        return self.mappings.get(key, None)

class MockFractalCompression:
    """Mock Fractal Compression component for integration testing"""
    
    def __init__(self):
        self.libraries = {}
        self.registered_dimensions = set()
    
    def register_dimension(self, dimension):
        """Register dimension with compressor"""
        self.registered_dimensions.add(dimension)
        return {"status": "registered", "dimension": dimension}
    
    def create_pattern_library(self, dimension, patterns=None):
        """Create pattern library for dimension"""
        # Default patterns if none provided
        if patterns is None:
            patterns = {"count": min(1000, 9**3), "tesla_ratio": 1/3}
            
        self.libraries[dimension] = patterns
        return {"status": "created", "dimension": dimension}
    
    def get_library(self, dimension):
        """Get pattern library if it exists"""
        return self.libraries.get(dimension, None)

class DimensionalIntegrationTests(unittest.TestCase):
    """Integration tests for dimensional extension framework"""
    
    def setUp(self):
        """Set up test environment"""
        # Create prototype
        self.prototype = DimensionalExtensionPrototype(base_dim=3, max_test_dim=7)
        
        # Create mock components
        self.tesla_router = MockTeslaRouter()
        self.synchronizer = MockTemporalSpatialSynchronizer()
        self.compressor = MockFractalCompression()
        
        # Test dimensions
        self.test_dims = [3, 4, 6, 7]
    
    def test_router_integration(self):
        """Test integration with Tesla Router"""
        print("\nTesting Tesla Router integration...")
        
        for dim in self.test_dims:
            # Register dimension
            reg_result = self.tesla_router.register_dimension(dim)
            self.assertEqual(reg_result["status"], "registered")
            
            # Create pattern library for dimension
            if dim > 3:
                pattern_test = self.prototype._identify_dimensional_patterns(dim, 1000)
                patterns = {
                    "count": pattern_test["unique_patterns"],
                    "tesla_ratio": pattern_test["tesla_ratio"]
                }
                self.compressor.create_pattern_library(dim, patterns)
            
            # Test creating pathways to other dimensions
            for target_dim in self.test_dims:
                if target_dim != dim:
                    pathway_result = self.tesla_router.create_pathway(dim, target_dim)
                    self.assertEqual(pathway_result["status"], "created")
                    
                    # Verify pathway exists
                    pathway = self.tesla_router.get_pathway(dim, target_dim)
                    self.assertIsNotNone(pathway)
            
        # Verify all dimensions registered
        for dim in self.test_dims:
            self.assertIn(dim, self.tesla_router.registered_dimensions)
    
    def test_synchronizer_integration(self):
        """Test integration with Temporal-Spatial Synchronizer"""
        print("\nTesting Temporal-Spatial Synchronizer integration...")
        
        # Test frequencies
        frequencies = [72, 240, 432]
        
        for dim in self.test_dims:
            # Register dimension
            reg_result = self.synchronizer.register_dimension(dim)
            self.assertEqual(reg_result["status"], "registered")
            
            # Create temporal mappings
            for freq in frequencies:
                mapping_result = self.synchronizer.create_mapping(dim, freq)
                self.assertEqual(mapping_result["status"], "created")
                
                # Verify mapping exists
                mapping = self.synchronizer.get_mapping(dim, freq)
                self.assertIsNotNone(mapping)
                self.assertEqual(mapping["spatial"], dim)
                self.assertEqual(mapping["temporal"], freq)
        
        # Verify all dimensions registered
        for dim in self.test_dims:
            self.assertIn(dim, self.synchronizer.registered_dimensions)
    
    def test_compressor_integration(self):
        """Test integration with Fractal Compression"""
        print("\nTesting Fractal Compression integration...")
        
        for dim in self.test_dims:
            # Register dimension
            reg_result = self.compressor.register_dimension(dim)
            self.assertEqual(reg_result["status"], "registered")
            
            # Create pattern library
            pattern_test = self.prototype._identify_dimensional_patterns(dim, 1000)
            patterns = {
                "count": pattern_test["unique_patterns"],
                "tesla_ratio": pattern_test["tesla_ratio"],
                "compression": pattern_test["compression_ratio"]
            }
            
            library_result = self.compressor.create_pattern_library(dim, patterns)
            self.assertEqual(library_result["status"], "created")
            
            # Verify library exists
            library = self.compressor.get_library(dim)
            self.assertIsNotNone(library)
            self.assertEqual(library["count"], patterns["count"])
        
        # Verify all dimensions registered
        for dim in self.test_dims:
            self.assertIn(dim, self.compressor.registered_dimensions)
    
    def test_cross_component_integration(self):
        """Test integration across all components"""
        print("\nTesting cross-component integration...")
        
        # Register dimensions with all components
        for dim in self.test_dims:
            self.tesla_router.register_dimension(dim)
            self.synchronizer.register_dimension(dim)
            self.compressor.register_dimension(dim)
        
        # Test Hohmann transfers with cross-component integration
        for source_dim in self.test_dims[:-1]:
            for target_dim in self.test_dims[self.test_dims.index(source_dim)+1:]:
                # Create pathway with router
                self.tesla_router.create_pathway(source_dim, target_dim)
                
                # Create temporal mappings for both dimensions
                self.synchronizer.create_mapping(source_dim, 240)
                self.synchronizer.create_mapping(target_dim, 240)
                
                # Create pattern libraries for both dimensions
                source_patterns = self.prototype._identify_dimensional_patterns(source_dim, 1000)
                target_patterns = self.prototype._identify_dimensional_patterns(target_dim, 1000)
                
                self.compressor.create_pattern_library(source_dim, {
                    "count": source_patterns["unique_patterns"],
                    "tesla_ratio": source_patterns["tesla_ratio"]
                })
                
                self.compressor.create_pattern_library(target_dim, {
                    "count": target_patterns["unique_patterns"],
                    "tesla_ratio": target_patterns["tesla_ratio"]
                })
                
                # Calculate threshold dimension
                phi = (1 + np.sqrt(5)) / 2
                threshold_dim = int(source_dim + (target_dim - source_dim) / phi)
                
                # Verify components have necessary elements
                self.assertIsNotNone(self.tesla_router.get_pathway(source_dim, target_dim))
                self.assertIsNotNone(self.synchronizer.get_mapping(source_dim, 240))
                self.assertIsNotNone(self.synchronizer.get_mapping(target_dim, 240))
                self.assertIsNotNone(self.compressor.get_library(source_dim))
                self.assertIsNotNone(self.compressor.get_library(target_dim))
                
                print(f"  Verified integration for {source_dim}→{target_dim} (threshold: {threshold_dim})")
    
    def test_performance_impact(self):
        """Test performance impact on existing components"""
        print("\nTesting performance impact on existing components...")
        
        # Baseline performance of components
        start_time = time.time()
        for dim in self.test_dims:
            self.tesla_router.register_dimension(dim)
        baseline_router = time.time() - start_time
        
        start_time = time.time()
        for dim in self.test_dims:
            self.synchronizer.register_dimension(dim)
        baseline_sync = time.time() - start_time
        
        start_time = time.time()
        for dim in self.test_dims:
            self.compressor.register_dimension(dim)
        baseline_comp = time.time() - start_time
        
        # Performance with additional operations
        start_time = time.time()
        for source_dim in self.test_dims[:-1]:
            for target_dim in self.test_dims[self.test_dims.index(source_dim)+1:]:
                self.tesla_router.create_pathway(source_dim, target_dim)
        extended_router = time.time() - start_time
        
        start_time = time.time()
        for dim in self.test_dims:
            self.synchronizer.create_mapping(dim, 240)
        extended_sync = time.time() - start_time
        
        start_time = time.time()
        for dim in self.test_dims:
            patterns = {"count": min(1000, 9**3), "tesla_ratio": 1/3}
            self.compressor.create_pattern_library(dim, patterns)
        extended_comp = time.time() - start_time
        
        # Calculate impact
        router_impact = extended_router / baseline_router if baseline_router > 0 else float('inf')
        sync_impact = extended_sync / baseline_sync if baseline_sync > 0 else float('inf')
        comp_impact = extended_comp / baseline_comp if baseline_comp > 0 else float('inf')
        
        print(f"  Router performance impact: {router_impact:.2f}x")
        print(f"  Synchronizer performance impact: {sync_impact:.2f}x")
        print(f"  Compressor performance impact: {comp_impact:.2f}x")
        
        # Verify impact is reasonable
        self.assertLessEqual(router_impact, 10.0, "Router performance impact too high")
        self.assertLessEqual(sync_impact, 10.0, "Synchronizer performance impact too high")
        self.assertLessEqual(comp_impact, 10.0, "Compressor performance impact too high")
    
    def test_boundary_conditions(self):
        """Test behavior at dimensional boundaries"""
        print("\nTesting boundary conditions at dimensional transitions...")
        
        # Test boundary handling in prototype
        for source_dim in [3, 6]:  # Tesla dimensions
            target_dim = source_dim + 3  # Another Tesla dimension
            
            # Find threshold dimension
            phi = (1 + np.sqrt(5)) / 2
            threshold_dim = int(source_dim + (target_dim - source_dim) / phi)
            
            # Test if Tesla pathways are properly preserved
            braid_results = self.prototype._simulate_dimensional_braiding(
                source_dim, threshold_dim, target_dim, braid_factor=3
            )
            
            # Verify Tesla integrity at boundary
            self.assertGreaterEqual(braid_results["tesla_integrity"], 0.5, 
                                   f"Tesla integrity too low at boundary {source_dim}→{target_dim}")
            
            # Test different braid factors
            for braid_factor in [3, 6, 9]:  # Tesla values
                braid_results = self.prototype._simulate_dimensional_braiding(
                    source_dim, threshold_dim, target_dim, braid_factor
                )
                
                # Tesla braid factors should improve integrity
                if braid_factor > 3:
                    self.assertGreaterEqual(braid_results["tesla_integrity"], 0.6,
                                          f"Higher Tesla braid factor {braid_factor} did not improve integrity")
            
            print(f"  Verified boundary handling for {source_dim}→{target_dim} (threshold: {threshold_dim})")

def run_integration_tests():
    """Run integration tests"""
    print("Running dimensional extension integration tests...")
    
    suite = unittest.TestLoader().loadTestsFromTestCase(DimensionalIntegrationTests)
    test_result = unittest.TextTestRunner(verbosity=2).run(suite)
    
    print("\nIntegration test summary:")
    print(f"  Tests run: {test_result.testsRun}")
    print(f"  Failures: {len(test_result.failures)}")
    print(f"  Errors: {len(test_result.errors)}")
    print(f"  Skipped: {len(test_result.skipped)}")
    
    # Return success status
    return len(test_result.failures) == 0 and len(test_result.errors) == 0

if __name__ == "__main__":
    success = run_integration_tests()
    exit(0 if success else 1)