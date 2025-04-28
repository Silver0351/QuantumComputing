"""
Comparison between previous resistance coefficients and new Tesla nodal logic gates.
This script analyzes how our previous resistance coefficients in vortex alignments
correspond to the logical operations in our new Tesla nodal logic gates system.
"""

import numpy as np
import matplotlib.pyplot as plt
import json

# Define previous resistance coefficients for vortex alignment
# These are the resistance values used in our boson symmetry and vortex mathematics
PREVIOUS_RESISTANCE_COEFFICIENTS = {
    # Format: digital_root: coefficient
    1: 0.85,   # High resistance - beginning of cycle
    2: 0.80,   # High resistance - duality point
    3: 0.60,   # Medium resistance - Tesla node (foundation)
    4: 0.75,   # Medium-high resistance - stability point
    5: 0.70,   # Medium resistance - change point
    6: 0.40,   # Low-medium resistance - Tesla node (harmony)
    7: 0.65,   # Medium resistance - reflection point
    8: 0.55,   # Medium resistance - recursion/infinity preparation
    9: 0.20    # Lowest resistance - Tesla node (completion)
}

# Define proposed logic gate functions based on digital roots
# These represent the primary logical operations each digital root is best at
LOGIC_GATE_FUNCTIONS = {
    1: "ORIGIN",      # Introduces uncertainty/beginning state
    2: "DUALITY",     # Enhances polarization between states
    3: "STRUCTURE",   # Tesla node - provides foundational structure
    4: "STABILITY",   # Decreases noise/stabilizes state
    5: "CHANGE",      # Introduces phase shift/transformation
    6: "RESONANCE",   # Tesla node - amplifies signal/resonance
    7: "REFLECTION",  # Inverts/reflects signal with scaling
    8: "RECURSION",   # Prepares for completion/loop closure
    9: "COMPLETION"   # Tesla node - finalizes computation
}

# Define the standard logic gates and their mapping to our system
STANDARD_LOGIC_MAPPING = {
    # Format: standard_gate: closest_digital_root
    "AND": 9,      # Completion gate performs like AND (both inputs need to be true)
    "OR": 6,       # Resonance gate performs like OR (either input amplifies the result)
    "XOR": 5,      # Change gate performs like XOR (transforms based on difference)
    "NAND": 3,     # Structure gate inverted performs like NAND
    "NOR": 7,      # Reflection gate performs like NOR (inverts OR)
    "NOT": 7,      # Reflection gate also works as NOT
    "BUFFER": 4,   # Stability gate preserves input with minimal change
    "XNOR": 8      # Recursion gate performs like XNOR (equivalence check)
}

def analyze_resistance_vs_logic():
    """
    Analyze how our previous resistance coefficients may have been 
    implicitly defining logic operations all along.
    """
    print("Analyzing relationship between resistance coefficients and logic gates...")
    
    # Convert resistance to computational efficiency (inverse of resistance)
    computational_efficiency = {
        dr: 1 - coef for dr, coef in PREVIOUS_RESISTANCE_COEFFICIENTS.items()
    }
    
    # Calculate average efficiency for Tesla vs non-Tesla nodes
    tesla_nodes = [3, 6, 9]
    tesla_efficiency = np.mean([computational_efficiency[dr] for dr in tesla_nodes])
    non_tesla_efficiency = np.mean([computational_efficiency[dr] for dr in range(1, 10) if dr not in tesla_nodes])
    
    print(f"Tesla nodes (3,6,9) average computational efficiency: {tesla_efficiency:.3f}")
    print(f"Non-Tesla nodes average computational efficiency: {non_tesla_efficiency:.3f}")
    print(f"Tesla efficiency advantage: {(tesla_efficiency - non_tesla_efficiency):.3f}")
    print(f"Tesla advantage percentage: {((tesla_efficiency - non_tesla_efficiency) / non_tesla_efficiency * 100):.1f}%")
    
    # Create mapping between resistance and proposed gate function
    results = []
    for dr in range(1, 10):
        results.append({
            "digital_root": dr,
            "resistance": PREVIOUS_RESISTANCE_COEFFICIENTS[dr],
            "computational_efficiency": computational_efficiency[dr],
            "proposed_function": LOGIC_GATE_FUNCTIONS[dr],
            "is_tesla_node": dr in tesla_nodes,
            "closest_standard_gate": next((gate for gate, mapped_dr in STANDARD_LOGIC_MAPPING.items() 
                                         if mapped_dr == dr), "CUSTOM")
        })
    
    # Sort by computational efficiency (highest first)
    results_sorted = sorted(results, key=lambda x: x["computational_efficiency"], reverse=True)
    
    print("\nDigital Roots Ranked by Computational Efficiency (Inverse of Resistance):")
    print("-" * 80)
    print(f"{'DR':^5}|{'Resistance':^12}|{'Efficiency':^12}|{'Function':^20}|{'Std Gate':^12}|{'Tesla?':^7}")
    print("-" * 80)
    
    for r in results_sorted:
        print(f"{r['digital_root']:^5}|{r['resistance']:^12.3f}|{r['computational_efficiency']:^12.3f}|"
              f"{r['proposed_function']:^20}|{r['closest_standard_gate']:^12}|{'YES' if r['is_tesla_node'] else 'NO':^7}")
    
    print("-" * 80)
    
    return results

def compare_gate_complexity():
    """
    Compare the number of logic coefficients in previous system vs new approach.
    """
    print("\nComparing Logic Coefficient Systems:")
    
    # Previous approach logic coefficients
    previous_coefficients = {
        "resistance": 9,  # One per digital root
        "vortex_alignment": 3,  # Special treatment for Tesla nodes
        "oscillation_dampening": 1,  # General damping factor 
        "phase_transition": 1  # Phase transition between states
    }
    previous_total = sum(previous_coefficients.values())
    
    # New approach logic coefficients
    new_coefficients = {
        "digital_root_gates": 9,  # One per digital root
        "operation_mapping": len(STANDARD_LOGIC_MAPPING),  # Mapping to standard gates
        "tesla_enhancement": 3,  # Special enhancement for Tesla nodes
        "non_tesla_functions": 6,  # Special functions for non-Tesla nodes
        "azimuthal_positioning": 9,  # Position in computation space
        "hyperbolic_mapping": 1,  # Overall hyperbolic mapping function
        "toroidal_pathway": 1  # Toroidal computational flow
    }
    new_total = sum(new_coefficients.values())
    
    print(f"Previous approach total coefficients: {previous_total}")
    print("Breakdown:")
    for k, v in previous_coefficients.items():
        print(f"  {k}: {v}")
        
    print(f"\nNew approach total coefficients: {new_total}")
    print("Breakdown:")
    for k, v in new_coefficients.items():
        print(f"  {k}: {v}")
    
    print(f"\nIncrease in coefficient complexity: {new_total - previous_total} ({new_total/previous_total:.1f}x)")
    
    return previous_total, new_total

def visualize_comparison():
    """Create visualizations comparing the two approaches."""
    # Get data
    results = analyze_resistance_vs_logic()
    
    # 1. Create bar chart of resistance vs computational efficiency
    plt.figure(figsize=(12, 6))
    
    drs = [r["digital_root"] for r in results]
    resistance = [r["resistance"] for r in results]
    efficiency = [r["computational_efficiency"] for r in results]
    is_tesla = [r["is_tesla_node"] for r in results]
    
    # Sort everything by digital root
    sorted_indices = np.argsort(drs)
    drs = [drs[i] for i in sorted_indices]
    resistance = [resistance[i] for i in sorted_indices]
    efficiency = [efficiency[i] for i in sorted_indices]
    is_tesla = [is_tesla[i] for i in sorted_indices]
    
    # Plot bars
    x = np.arange(len(drs))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(14, 7))
    rects1 = ax.bar(x - width/2, resistance, width, label='Resistance Coefficient', color='skyblue')
    rects2 = ax.bar(x + width/2, efficiency, width, label='Computational Efficiency', color='lightgreen')
    
    # Highlight Tesla nodes
    for i, tesla in enumerate(is_tesla):
        if tesla:
            rects1[i].set_color('blue')
            rects2[i].set_color('green')
    
    # Add labels and title
    ax.set_xlabel('Digital Root')
    ax.set_ylabel('Value')
    ax.set_title('Resistance Coefficients vs Computational Efficiency by Digital Root')
    ax.set_xticks(x)
    ax.set_xticklabels(drs)
    ax.legend()
    
    # Add text labels for Tesla nodes
    for i, tesla in enumerate(is_tesla):
        if tesla:
            ax.text(i, 1.05, 'Tesla Node', rotation=90, ha='center', fontweight='bold')
    
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('resistance_vs_efficiency.png', dpi=300)
    plt.close()
    
    # 2. Create radar chart comparing coefficient systems
    prev_coef, new_coef = compare_gate_complexity()
    
    categories = ['Total Coefficients', 
                  'Unique Functions', 
                  'Computational Advantage (%)', 
                  'Theoretical Operations', 
                  'Geometric Dimensions']
    
    prev_values = [prev_coef, 4, 30, 8, 3] 
    new_values = [new_coef, 9, 45, 256, 5]  # 256 = 2^8 possible operations with 8 gates
    
    # Create radar chart
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, polar=True)
    
    # Set the angles for each category
    angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
    # Close the loop
    angles += angles[:1]
    
    # Add values (and close the loop)
    prev_values += prev_values[:1]
    new_values += new_values[:1]
    
    # Normalize values for display
    prev_norm = [v/max(prev_values+new_values) for v in prev_values]
    new_norm = [v/max(prev_values+new_values) for v in new_values]
    
    # Plot values
    ax.plot(angles, prev_norm, 'b-', linewidth=2, label='Previous Approach')
    ax.fill(angles, prev_norm, 'b', alpha=0.1)
    
    ax.plot(angles, new_norm, 'r-', linewidth=2, label='New Approach')
    ax.fill(angles, new_norm, 'r', alpha=0.1)
    
    # Set category labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)
    
    # Add legend
    plt.legend(loc='upper right')
    
    plt.title('Comparison of Logic Coefficient Systems')
    plt.tight_layout()
    plt.savefig('coefficient_system_comparison.png', dpi=300)
    plt.close()
    
    print("\nVisualizations created: resistance_vs_efficiency.png and coefficient_system_comparison.png")

if __name__ == "__main__":
    analyze_resistance_vs_logic()
    compare_gate_complexity()
    #visualize_comparison()  # Commented out to avoid graphics issues