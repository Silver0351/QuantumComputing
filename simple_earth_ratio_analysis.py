"""
Simple Earth Ratio Analysis
Focused analysis of Earth's rotational-orbital mechanics and ratio relationships.
"""

import math

def analyze_earth_basic_ratios():
    """Analyze basic Earth ratios with standard calculations."""
    
    # Precise Earth parameters
    orbital_speed_ms = 29784.752  # m/s
    earth_circumference = 40075016.686  # meters
    sidereal_day_seconds = 86164.0905  # seconds
    
    # Calculate rotational speed at equator
    rotational_speed_ms = earth_circumference / sidereal_day_seconds
    
    # Key ratio: Orbital speed vs Rotational speed
    orbital_vs_rotational = orbital_speed_ms / rotational_speed_ms
    
    # Other Earth parameters
    year_seconds = 31558149.7635456  # seconds
    lunar_month_seconds = 2360591.424  # seconds
    lunar_synodic_seconds = 2551442.896  # seconds
    
    # Calculate key ratios
    ratios = {
        'orbital_vs_rotational': orbital_vs_rotational,
        'rotational_vs_orbital': 1 / orbital_vs_rotational,
        'days_per_year': year_seconds / sidereal_day_seconds,
        'lunar_months_per_year': year_seconds / lunar_month_seconds,
        'synodic_vs_sidereal_month': lunar_synodic_seconds / lunar_month_seconds,
    }
    
    # Test against 18/25 variations
    ratio_18_25 = 18 / 25  # 0.72
    ratio_18_75_25 = 18.75 / 25  # 0.75
    
    # Golden ratio
    phi = (1 + math.sqrt(5)) / 2
    
    print("=== EARTH ROTATIONAL-ORBITAL RATIO ANALYSIS ===\n")
    print(f"Orbital speed: {orbital_speed_ms:.6f} m/s")
    print(f"Rotational speed: {rotational_speed_ms:.6f} m/s")
    print()
    
    print("KEY EARTH RATIOS:")
    for name, value in ratios.items():
        print(f"{name:25s}: {value:12.8f}")
    
    print(f"\nRATIO TESTS:")
    print(f"18/25 ratio (0.72):     {ratio_18_25:.8f}")
    print(f"18.75/25 ratio (0.75):  {ratio_18_75_25:.8f}")
    print(f"Golden ratio φ:         {phi:.8f}")
    print(f"φ - 1:                  {phi - 1:.8f}")
    
    # Test specific relationships
    print(f"\nSPECIFIC RATIO RELATIONSHIPS:")
    
    # Test if orbital/rotational relates to any key ratios
    print(f"Orbital/Rotational ratio: {orbital_vs_rotational:.8f}")
    print(f"  vs 18/25 × 100:        {ratio_18_25 * 100:.8f} (diff: {abs(orbital_vs_rotational - ratio_18_25 * 100):.6f})")
    print(f"  vs 18.75/25 × 100:     {ratio_18_75_25 * 100:.8f} (diff: {abs(orbital_vs_rotational - ratio_18_75_25 * 100):.6f})")
    
    # Test lunar relationships
    lunar_year_ratio = ratios['lunar_months_per_year']
    print(f"\nLunar months per year:   {lunar_year_ratio:.8f}")
    print(f"  vs golden ratio φ × 8:  {phi * 8:.8f} (diff: {abs(lunar_year_ratio - phi * 8):.6f})")
    print(f"  vs 18.75/25 × 18:      {ratio_18_75_25 * 18:.8f} (diff: {abs(lunar_year_ratio - ratio_18_75_25 * 18):.6f})")
    
    # Test synodic relationship
    synodic_ratio = ratios['synodic_vs_sidereal_month']
    print(f"\nSynodic/Sidereal ratio:  {synodic_ratio:.8f}")
    print(f"  vs 18.75/25 × 1.44:    {ratio_18_75_25 * 1.44:.8f} (diff: {abs(synodic_ratio - ratio_18_75_25 * 1.44):.6f})")
    print(f"  vs φ - 0.54:           {phi - 0.54:.8f} (diff: {abs(synodic_ratio - (phi - 0.54)):.6f})")
    
    # Test days per year
    days_ratio = ratios['days_per_year']
    print(f"\nDays per year:           {days_ratio:.8f}")
    print(f"  365.25 (ideal):        365.25000000 (diff: {abs(days_ratio - 365.25):.6f})")
    print(f"  18 × 20.35:            {18 * 20.35:.8f} (diff: {abs(days_ratio - 18 * 20.35):.6f})")
    
    # Look for 18.75 pattern specifically
    print(f"\n18.75 PATTERN ANALYSIS:")
    test_values = [
        orbital_vs_rotational / 100,
        lunar_year_ratio / 18,
        synodic_ratio / 1.44,
        days_ratio / 488.5
    ]
    
    for i, test_val in enumerate(test_values):
        diff_18_75 = abs(test_val - ratio_18_75_25)
        print(f"Test {i+1}: {test_val:.8f} vs 0.75000000 (diff: {diff_18_75:.6f})")
    
    return ratios

def test_recursive_relationship():
    """Test for recursive relationships in Earth system."""
    
    print(f"\n=== RECURSIVE RELATIONSHIP ANALYSIS ===")
    
    # Our calculated values from previous analysis
    completion_1 = 0.98279580
    completion_2 = 0.98410197
    remainder_1 = 0.01720420
    remainder_2 = 0.01589803
    
    # Earth ratios
    ratios = analyze_earth_basic_ratios()
    
    print(f"\nCOMPARISON WITH OUR VALUES:")
    print(f"Our completion values: {completion_1:.8f}, {completion_2:.8f}")
    print(f"Our remainder values:  {remainder_1:.8f}, {remainder_2:.8f}")
    
    # Test against Earth ratios
    for name, earth_value in ratios.items():
        # Test scaled comparisons
        if 0.5 < earth_value < 2.0:  # Values in reasonable range
            diff_comp1 = abs(earth_value - completion_1)
            diff_comp2 = abs(earth_value - completion_2)
            if diff_comp1 < 0.1 or diff_comp2 < 0.1:
                print(f"{name}: {earth_value:.8f} (close to completion values)")
        
        # Test remainder comparisons (scaled)
        earth_scaled = earth_value / 100 if earth_value > 1 else earth_value * 100
        diff_rem1 = abs(earth_scaled - remainder_1)
        diff_rem2 = abs(earth_scaled - remainder_2)
        if diff_rem1 < 0.01 or diff_rem2 < 0.01:
            print(f"{name} scaled: {earth_scaled:.8f} (close to remainder values)")
    
    # Test specific pattern: 18.75/25 relationship
    ratio_18_75_25 = 18.75 / 25
    print(f"\n18.75/25 RATIO ({ratio_18_75_25:.8f}) CORRELATIONS:")
    
    # Test if any Earth ratio × some factor ≈ 0.75
    for name, earth_value in ratios.items():
        for factor in [1, 10, 100, 0.1, 0.01, math.pi, math.e, (1+math.sqrt(5))/2]:
            scaled_earth = earth_value * factor
            diff = abs(scaled_earth - ratio_18_75_25)
            if diff < 0.001:  # Very close match
                print(f"{name} × {factor:.3f} = {scaled_earth:.8f} ≈ 0.75000000 (diff: {diff:.6f})")

if __name__ == "__main__":
    analyze_earth_basic_ratios()
    test_recursive_relationship()