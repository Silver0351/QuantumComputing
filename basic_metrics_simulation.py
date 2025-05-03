"""
Highly simplified simulation to calculate basic metrics for capacitor configurations.
"""

import json
import os

# Create output directory
os.makedirs("capacitor_metrics", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

def analyze_configuration(name, components):
    """Analyze a specific capacitor configuration."""
    # Basic properties
    component_drs = [calculate_digital_root(comp) for comp in components]
    total = sum(components)
    total_dr = calculate_digital_root(total)
    tesla_components = sum(1 for dr in component_drs if is_tesla_node(dr))
    tesla_total = is_tesla_node(total)
    
    # Advanced properties
    consecutive_ones = count_consecutive_values(component_drs, 1)
    dr_symmetry = analyze_dr_symmetry(component_drs)
    tunneling_potential = calculate_tunneling_potential(component_drs)
    convergence_pathways = identify_convergence_pathways(component_drs)
    
    # Print analysis
    print(f"\nAnalyzing configuration: {name}")
    print(f"Components: {components}")
    print(f"Digital Roots: {component_drs}")
    print(f"Total: {total} (DR={total_dr})")
    print(f"Tesla Components: {tesla_components}/{len(components)}")
    print(f"Tesla Total: {'Yes' if tesla_total else 'No'}")
    print(f"Consecutive Ones: {consecutive_ones}")
    print(f"DR Symmetry Score: {dr_symmetry:.2f}")
    print(f"Tunneling Potential: {tunneling_potential:.2f}")
    print(f"Convergence Pathways: {convergence_pathways}")
    
    return {
        "components": components,
        "component_drs": component_drs,
        "total": total,
        "total_dr": total_dr,
        "tesla_components": tesla_components,
        "tesla_total": tesla_total,
        "consecutive_ones": consecutive_ones,
        "dr_symmetry": dr_symmetry,
        "tunneling_potential": tunneling_potential,
        "convergence_pathways": convergence_pathways
    }

def count_consecutive_values(values, target):
    """Count the maximum consecutive occurrences of target value."""
    max_consecutive = 0
    current_consecutive = 0
    
    for val in values:
        if val == target:
            current_consecutive += 1
            max_consecutive = max(max_consecutive, current_consecutive)
        else:
            current_consecutive = 0
            
    return max_consecutive

def analyze_dr_symmetry(drs):
    """Analyze symmetry in digital root pattern."""
    # Simple reflection symmetry
    symmetry_score = 0
    n = len(drs)
    
    # Check for symmetry at different positions
    for i in range(1, n):
        left = drs[:i]
        right = drs[i:]
        
        # If the right side is longer, trim it
        if len(right) > len(left):
            right = right[:len(left)]
        # If the left side is longer, trim it
        elif len(left) > len(right):
            left = left[-len(right):]
            
        # Reverse the right side for comparison
        right_reversed = right[::-1]
        
        # Calculate similarity
        matches = sum(1 for a, b in zip(left, right_reversed) if a == b)
        if len(left) > 0:  # Prevent division by zero
            local_symmetry = matches / len(left)
            symmetry_score = max(symmetry_score, local_symmetry)
    
    return symmetry_score

def calculate_tunneling_potential(drs):
    """Calculate tunneling potential based on digital root patterns."""
    tunneling_score = 0
    
    # Check for consecutive 1s (quantum array)
    max_ones = count_consecutive_values(drs, 1)
    tunneling_score += max_ones * 0.5  # Each consecutive 1 adds 0.5
    
    # Check for 8-1-1-8 pattern (boundary-interior-interior-boundary)
    for i in range(len(drs) - 3):
        if drs[i] == 8 and drs[i+1] == 1 and drs[i+2] == 1 and drs[i+3] == 8:
            tunneling_score += 2.0  # 8-1-1-8 pattern adds 2.0
    
    # Check for 5-4 sequences (convergence pathway)
    for i in range(len(drs) - 1):
        if drs[i] == 5 and drs[i+1] == 4:
            tunneling_score += 1.5  # 5-4 sequence adds 1.5
            
        # Check for implicit 5-4 sequence (e.g., five 1s followed by 4)
        if i >= 4 and all(drs[i-j] == 1 for j in range(5)) and i+1 < len(drs) and drs[i+1] == 4:
            tunneling_score += 2.5  # Five 1s followed by 4 adds 2.5
    
    return tunneling_score

def identify_convergence_pathways(drs):
    """Identify convergence pathways in the configuration."""
    pathways = []
    
    # Check for 5/4 to 9 convergence
    for i in range(len(drs) - 1):
        if drs[i] == 5 and drs[i+1] == 4:
            pathways.append("5/4→9")
            
        # Check for five 1s (sum=5) followed by 4
        if i >= 4 and all(drs[i-j] == 1 for j in range(5)) and i+1 < len(drs) and drs[i+1] == 4:
            pathways.append("11111/4→5/4→9")
    
    # Check for 8/1/1/8 pattern (boundary circuit)
    for i in range(len(drs) - 3):
        if drs[i] == 8 and drs[i+1] == 1 and drs[i+2] == 1 and drs[i+3] == 8:
            pathways.append("8/1/1/8→9")
    
    return pathways if pathways else ["None identified"]

def simulate_capacitor_metrics(analysis):
    """Calculate simplified metrics based on configuration properties."""
    # Get properties from analysis
    component_drs = analysis["component_drs"]
    consecutive_ones = analysis["consecutive_ones"]
    dr_symmetry = analysis["dr_symmetry"]
    tunneling_potential = analysis["tunneling_potential"]
    
    # Energy retention - how well energy is stored
    # Higher with more DR=1 components (storage) and Tesla totals
    base_retention = 0.4
    dr1_count = sum(1 for dr in component_drs if dr == 1)
    retention_bonus = 0.1 * dr1_count
    tesla_bonus = 0.3 if analysis["tesla_total"] else 0
    energy_retention = base_retention + retention_bonus + tesla_bonus
    
    # Tunneling efficiency - how well energy tunnels across dimensions
    # Higher with consecutive 1s and 5-4 patterns
    base_tunneling = 0.2
    tunneling_efficiency = base_tunneling + 0.1 * consecutive_ones
    # Bonus for quantum array (five 1s) followed by 4
    for i in range(len(component_drs) - 5):
        if all(component_drs[i+j] == 1 for j in range(5)) and i+5 < len(component_drs) and component_drs[i+5] == 4:
            tunneling_efficiency += 0.4
            break
    
    # Convergence strength - how well energy focuses to coherent output
    # Higher with 5-4 patterns and Tesla node outputs
    base_convergence = 0.3
    convergence_bonus = 0.0
    for pathway in analysis["convergence_pathways"]:
        if "5/4→9" in pathway:
            convergence_bonus += 0.4
        if "11111/4→5/4→9" in pathway:
            convergence_bonus += 0.5
        if "8/1/1/8→9" in pathway:
            convergence_bonus += 0.3
    convergence_strength = base_convergence + convergence_bonus
    
    # Harmonic richness - complexity and information density of output
    # Higher with more components and more varied digital roots
    unique_drs = len(set(component_drs))
    harmonic_richness = 0.2 + 0.05 * len(component_drs) + 0.08 * unique_drs
    
    # Boundary strength - how well energy is contained
    # Higher with more DR=8 components
    dr8_count = sum(1 for dr in component_drs if dr == 8)
    boundary_strength = 0.3 + 0.15 * dr8_count
    
    # Dimensional access - how many dimensions can be accessed
    # Higher with more diverse digital roots
    dimensional_access = 0.3 + 0.07 * unique_drs
    
    # Overall capacity index
    capacity_index = 0.3 * energy_retention + 0.2 * tunneling_efficiency + 0.2 * convergence_strength + 0.1 * harmonic_richness + 0.1 * boundary_strength + 0.1 * dimensional_access
    
    metrics = {
        "energy_retention": energy_retention,
        "tunneling_efficiency": tunneling_efficiency,
        "convergence_strength": convergence_strength,
        "harmonic_richness": harmonic_richness,
        "boundary_strength": boundary_strength,
        "dimensional_access": dimensional_access,
        "capacity_index": capacity_index
    }
    
    # Print metrics
    print(f"  Energy Retention: {energy_retention:.4f}")
    print(f"  Tunneling Efficiency: {tunneling_efficiency:.4f}")
    print(f"  Convergence Strength: {convergence_strength:.4f}")
    print(f"  Harmonic Richness: {harmonic_richness:.4f}")
    print(f"  Boundary Strength: {boundary_strength:.4f}")
    print(f"  Dimensional Access: {dimensional_access:.4f}")
    print(f"  Capacity Index: {capacity_index:.4f}")
    
    return metrics

def main():
    """Run the basic metrics simulation."""
    # Define configurations to test
    configurations = {
        "1511/352/775/2681": [1511, 352, 775, 2681],  # Original optimized config (8/1/1/8)
        "1511/322/745/2681": [1511, 322, 745, 2681],  # Previous config (8/7/7/8)
        "1511/352/775/2681/1511/13/4/2": [1511, 352, 775, 2681, 1511, 13, 4, 2],  # Extended with resonance platform (8/1/1/8/8/4/4/2)
        "1511/352/775/2681/1511/13/4/2/1/1/1/1/1/4": [1511, 352, 775, 2681, 1511, 13, 4, 2, 1, 1, 1, 1, 1, 4]  # Full quantum array (8/1/1/8/8/4/4/2/1/1/1/1/1/4)
    }
    
    # Run simulations and generate metrics for each configuration
    results = {}
    
    for name, components in configurations.items():
        # Analyze configuration
        analysis = analyze_configuration(name, components)
        
        # Calculate metrics
        metrics = simulate_capacitor_metrics(analysis)
        
        # Store results
        results[name] = {
            "analysis": analysis,
            "metrics": metrics,
            "summary": {
                "component_drs": ",".join(map(str, analysis["component_drs"])),
                "total": analysis["total"],
                "total_dr": analysis["total_dr"],
                "tesla_total": "Yes" if analysis["tesla_total"] else "No",
                "tunneling_potential": analysis["tunneling_potential"],
                "capacity_index": metrics["capacity_index"],
                "energy_retention": metrics["energy_retention"],
                "tunneling_efficiency": metrics["tunneling_efficiency"],
                "convergence_strength": metrics["convergence_strength"]
            }
        }
    
    # Save results to JSON file
    with open("capacitor_metrics/simulation_results.json", "w") as f:
        json.dump(results, f, indent=4)
    
    # Print summary table
    print("\nSIMULATION SUMMARY:")
    print("=" * 100)
    print(f"{'Configuration':<40} {'Component DRs':<20} {'Total DR':<8} {'Tunneling':<10} {'Capacity':<10} {'Convergence':<10}")
    print("-" * 100)
    
    for name, result in results.items():
        summary = result["summary"]
        print(f"{name:<40} {summary['component_drs']:<20} {summary['total_dr']:<8} {result['analysis']['tunneling_potential']:<10.2f} {summary['capacity_index']:<10.2f} {summary['convergence_strength']:<10.2f}")
    
    print("\nCheck capacitor_metrics/simulation_results.json for detailed results.")

if __name__ == "__main__":
    main()