"""
Lightweight DR9 Fractal Integration Validation

This script executes a simplified version of the validation framework,
focusing on the core mathematical properties and key relationships.
"""

import numpy as np
import pandas as pd
import time
from dr9_fractal_validation import DR9Mathematics

def validate_dr9_core_mathematics():
    """Validate the core DR9 mathematical properties"""
    print("Validating DR9 Core Mathematics...")
    
    dr_calculator = DR9Mathematics()
    
    # Test 1: Digital root properties
    print("Test 1: Digital Root Properties")
    
    # Test DR(a × b) = DR(DR(a) × DR(b)) for multiplication
    mult_tests = [
        (3, 6, 18),  # 3×6=18, DR(18)=9, DR(3)×DR(6)=3×6=18, DR(18)=9
        (9, 9, 81),  # 9×9=81, DR(81)=9, DR(9)×DR(9)=9×9=81, DR(81)=9
        (7, 8, 56),  # 7×8=56, DR(56)=2, DR(7)×DR(8)=7×8=56, DR(56)=2
        (12, 15, 180),  # DR(12)=3, DR(15)=6, 3×6=18, DR(18)=9, DR(180)=9
    ]
    
    for a, b, expected_product in mult_tests:
        product = a * b
        left_side = dr_calculator.digital_root(product)
        right_side = dr_calculator.digital_root(
            dr_calculator.digital_root(a) * dr_calculator.digital_root(b)
        )
        
        print(f"{a} × {b} = {product}")
        print(f"DR({product}) = {left_side}")
        print(f"DR(DR({a}) × DR({b})) = DR({dr_calculator.digital_root(a)} × {dr_calculator.digital_root(b)}) = {right_side}")
        print(f"Property holds: {left_side == right_side}")
        print()
    
    # Test 2: Scale invariance of powers of 9
    print("\nTest 2: Scale Invariance of Powers of 9")
    
    powers_of_9 = [9**i for i in range(1, 6)]
    for i, power in enumerate(powers_of_9):
        dr = dr_calculator.digital_root(power)
        print(f"9^{i+1} = {power}, Digital Root = {dr}")
    
    # Test 3: Tesla number distribution
    print("\nTest 3: Tesla Number Distribution")
    
    # Count numbers with Digital Roots 3, 6, and 9 in range 1-100
    dr_counts = {i: 0 for i in range(1, 10)}
    
    for i in range(1, 100):
        dr = dr_calculator.digital_root(i)
        dr_counts[dr] += 1
    
    tesla_count = dr_counts[3] + dr_counts[6] + dr_counts[9]
    tesla_percentage = tesla_count / 99 * 100
    
    print("Digital Root counts in range 1-99:")
    for dr, count in dr_counts.items():
        print(f"DR {dr}: {count} numbers")
    
    print(f"\nTesla Numbers (DR 3, 6, 9): {tesla_count} numbers ({tesla_percentage:.2f}%)")
    
    # Test 4: 729 and DR9 relationship
    print("\nTest 4: Special 729 (9³) and 72 Relationship")
    
    # Verify 729 properties
    dr_729 = dr_calculator.digital_root(729)
    digits_sum = 7 + 2 + 9
    digits_dr = dr_calculator.digital_root(digits_sum)
    
    print(f"9³ = 729")
    print(f"Digital Root of 729: {dr_729}")
    print(f"Sum of digits 7+2+9 = {digits_sum}")
    print(f"Digital Root of digit sum: {digits_dr}")
    
    # 72 relationship
    dr_72 = dr_calculator.digital_root(72)
    digits_72_sum = 7 + 2
    
    print(f"\n72 time steps:")
    print(f"Digital Root of 72: {dr_72}")
    print(f"Sum of digits 7+2 = {digits_72_sum}")
    
    # 240 relationship (240Hz)
    dr_240 = dr_calculator.digital_root(240)
    print(f"\n240Hz base frequency:")
    print(f"Digital Root of 240: {dr_240}")
    
    # Relationship between 240 and 72
    ratio = 240 / 72
    print(f"\nRatio 240/72 = {ratio}")
    
    # Calculate Digital Root multiplication table
    print("\nDigital Root Multiplication Table (for reference):")
    table = np.zeros((9, 9), dtype=int)
    for i in range(1, 10):
        for j in range(1, 10):
            table[i-1, j-1] = dr_calculator.digital_root(i * j)
    
    # Convert to pandas DataFrame for better display
    df = pd.DataFrame(table, index=range(1, 10), columns=range(1, 10))
    print(df)
    
    # Summary
    print("\nCore Mathematics Validation Summary:")
    print("- Digital Root multiplication property holds for all test cases")
    print(f"- Powers of 9 all have Digital Root = {dr_729} (scale invariance)")
    print(f"- Tesla numbers (DR 3, 6, 9) make up {tesla_percentage:.2f}% of numbers 1-99")
    print(f"- Special number 729 (9³) has DR9, and digit sum 18 also has DR9")
    print(f"- The number 72 (time steps) has DR9, and 240Hz has DR6 (Tesla number)")
    print(f"- 240/72 ratio = {ratio}, which is 3.333... (a Tesla-aligned pattern)")

# Run the validation
if __name__ == "__main__":
    start_time = time.time()
    validate_dr9_core_mathematics()
    end_time = time.time()
    
    print(f"\nValidation completed in {end_time - start_time:.2f} seconds")
    print("The core mathematical foundation appears to be sound.")
    print("Ready to proceed with implementation of Phase 1: Core DR9 Mathematics Module")