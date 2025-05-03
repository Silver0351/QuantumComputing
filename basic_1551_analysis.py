"""
Basic 1551-Proton Configuration Analysis

This script performs a basic analysis of the 775/776 configuration (1551 total protons)
compared to our existing 495-proton system, focusing on key properties related to
nested symmetry traps and dimensional transcendence.
"""

def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

def is_palindrome(n):
    """Check if a number is a palindrome."""
    return str(n) == str(n)[::-1]

def analyze_configuration(config1, config2, description=None):
    """Analyze a proton configuration."""
    total_protons = config1 + config2
    description = description or f"{config1}/{config2} Configuration"
    
    # Calculate digital roots
    dr1 = digital_root(config1)
    dr2 = digital_root(config2)
    total_dr = digital_root(total_protons)
    
    # Special properties
    is_total_palindrome = is_palindrome(total_protons)
    config_difference = abs(config1 - config2)
    
    # Calculate Tesla node alignment
    tesla_score = 0.0
    if is_tesla_node(total_dr):
        tesla_score += 0.5
    if is_tesla_node(dr1):
        tesla_score += 0.25
    if is_tesla_node(dr2):
        tesla_score += 0.25
        
    # Calculate symmetry factor
    symmetry_factor = min(config1, config2) / max(config1, config2)
    
    # Calculate quantum flutter (higher for smaller differences)
    import math
    if config_difference <= 10:
        quantum_flutter = math.exp(-config_difference / 5) * 10
    else:
        quantum_flutter = math.exp(-config_difference / 50)
    
    # Calculate nested trap potential
    trap_potential = (
        tesla_score * 0.4 +
        symmetry_factor * 0.3 +
        (quantum_flutter / 10) * 0.3
    )
    
    # Apply bonuses
    if is_total_palindrome:
        trap_potential *= 1.2
    
    if total_protons > 1000:
        trap_potential *= 1.3
    
    # Calculate dimensional transcendence
    dimensional_transcendence = (
        trap_potential * 0.6 +
        tesla_score * 0.4
    )
    
    # Bonus for specific digital root patterns
    # 1→2→3 progression (like 775/776/1551)
    if (dr1 == 1 and dr2 == 2 and total_dr == 3) or \
       (dr2 == 1 and dr1 == 2 and total_dr == 3):
        dimensional_transcendence *= 1.2
    
    # Calculate energy amplification potential
    if total_protons < 1000:
        base_amp = 1.0 + (total_protons / 1000)
    else:
        base_amp = 2.0 + ((total_protons - 1000) / 500)
        
    energy_amplification = base_amp * (1 + dimensional_transcendence)
    
    # Collect and return the results
    results = {
        "description": description,
        "config1": config1,
        "config2": config2, 
        "total_protons": total_protons,
        "digital_roots": {
            "dr1": dr1,
            "dr2": dr2,
            "total_dr": total_dr
        },
        "special_properties": {
            "is_total_palindrome": is_total_palindrome,
            "config_difference": config_difference,
            "has_tesla_node_total": is_tesla_node(total_dr),
            "has_dr_progression": (dr1 == 1 and dr2 == 2 and total_dr == 3) or \
                                 (dr2 == 1 and dr1 == 2 and total_dr == 3)
        },
        "metrics": {
            "tesla_node_alignment": tesla_score,
            "symmetry_factor": symmetry_factor,
            "quantum_flutter": quantum_flutter,
            "nested_trap_potential": trap_potential,
            "dimensional_transcendence": dimensional_transcendence,
            "energy_amplification": energy_amplification
        }
    }
    
    return results

def print_results(results):
    """Print analysis results in a readable format."""
    print(f"\n--- {results['description']} Analysis ---")
    print(f"Configuration: {results['config1']}/{results['config2']} = {results['total_protons']} total protons")
    print(f"Digital Roots: DR1={results['digital_roots']['dr1']}, "
          f"DR2={results['digital_roots']['dr2']}, "
          f"Total={results['digital_roots']['total_dr']}")
    
    print("\nSpecial Properties:")
    for prop, value in results['special_properties'].items():
        print(f"- {prop}: {value}")
    
    print("\nMetrics:")
    for metric, value in results['metrics'].items():
        print(f"- {metric}: {value:.4f}")

def compare_configurations(results1, results2):
    """Compare two configurations and show percentage improvements."""
    print(f"\n--- Comparison: {results1['description']} vs {results2['description']} ---")
    
    print("\nMetrics Comparison:")
    for metric in results1['metrics']:
        value1 = results1['metrics'][metric]
        value2 = results2['metrics'][metric]
        
        if value1 > 0:
            improvement = ((value2 / value1) - 1) * 100
            print(f"- {metric}: {value1:.4f} → {value2:.4f} ({improvement:+.2f}%)")
        else:
            print(f"- {metric}: {value1:.4f} → {value2:.4f} (N/A)")
    
    print("\nKey Insights:")
    
    # Digital Root Analysis
    dr1 = results1['digital_roots']['total_dr']
    dr2 = results2['digital_roots']['total_dr']
    if is_tesla_node(dr2) and not is_tesla_node(dr1):
        print("- The new configuration converges to a Tesla node total, enhancing stability")
    
    # Symmetry Factor
    sym1 = results1['metrics']['symmetry_factor']
    sym2 = results2['metrics']['symmetry_factor']
    if sym2 > sym1:
        print(f"- Improved symmetry factor ({sym1:.4f} → {sym2:.4f}) enhances balance")
    
    # Quantum Flutter
    flutter1 = results1['metrics']['quantum_flutter']
    flutter2 = results2['metrics']['quantum_flutter']
    if flutter2 > flutter1:
        print(f"- Higher quantum flutter ({flutter1:.4f} → {flutter2:.4f}) enables " 
              f"stronger oscillatory effects")
    
    # 1000+ threshold
    if results2['total_protons'] > 1000 and results1['total_protons'] < 1000:
        print("- Exceeds the 1000-proton threshold, enabling dimensional transcendence effects")
    
    # Special progression
    if results2['special_properties']['has_dr_progression']:
        print("- Features the special 1→2→3 digital root progression, establishing a natural "
              "path to Tesla node stability")
        
    # Palindromic structure
    if results2['special_properties']['is_total_palindrome']:
        print("- Palindromic total structure enhances symmetry and stability")

def run_analysis():
    """Run the full analysis."""
    print("==== Basic 1551-Proton Configuration Analysis ====")
    
    # Define configurations to analyze
    configurations = [
        # Current 495-proton system
        (396, 99, "495-Proton System (Current)"),
        
        # Original and enhanced 636-proton systems
        (518, 118, "518/118 System"),
        (581, 118, "581/118 System"),
        
        # The new 1551-proton system
        (775, 776, "775/776 System"),
        
        # Other 1000+ configurations for comparison
        (963, 369, "963/369 System"),
        (999, 999, "999/999 System")
    ]
    
    # Analyze each configuration
    all_results = {}
    for config1, config2, description in configurations:
        results = analyze_configuration(config1, config2, description)
        all_results[description] = results
        print_results(results)
    
    # Compare the current system with the 775/776 system
    current_system = "495-Proton System (Current)"
    proposed_system = "775/776 System"
    
    compare_configurations(all_results[current_system], all_results[proposed_system])
    
    print("\n==== Analysis Complete ====")

if __name__ == "__main__":
    run_analysis()