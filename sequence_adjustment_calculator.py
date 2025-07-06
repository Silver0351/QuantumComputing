"""
Sequence Adjustment Calculator
Calculate the exact number needed to achieve Digital Root 8
while maintaining the /1/2/7/7/2 ending pattern
"""

def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def calculate_adjustment_number():
    """Calculate the number needed to achieve DR=8 with /1/2/7/7/2 ending."""
    
    # Original sequence without the final /1/2/7/7/2 ending
    base_sequence = "1584851/1584851/2736372/1584851/1584851/1584851/2736372/1584851/8263628/8263628/1736371/8263628/1584851/1584851/2736372/1584851/1583615472519/51615/51615/47274/51615/1584851/999/2531635/1/37634/574/3478/872/45145/55/215431/3478854/872/45/455/31221135/5534/264/1634/762353653/154/14472413141/10/58485/1/51/27472/9/99/8/636/12321/1/10/1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/1583615472519/8/1/181/8/151/20/540/12321/696/969/369/181/8/1/5/1/51/1/6/7/8/9/18/51/1/5"
    
    # Parse base sequence
    base_numbers = [int(s) for s in base_sequence.split('/') if s.strip()]
    base_digital_roots = [digital_root(n) for n in base_numbers]
    base_sum = sum(base_digital_roots)
    
    print("=== SEQUENCE ADJUSTMENT CALCULATION ===")
    print(f"Base sequence length: {len(base_numbers)}")
    print(f"Base sequence digital root sum: {base_sum}")
    print(f"Base sequence digital root: {digital_root(base_sum)}")
    print()
    
    # Fixed ending pattern: /1/2/7/7/2
    ending_pattern = [1, 2, 7, 7, 2]
    ending_digital_roots = [digital_root(n) for n in ending_pattern]
    ending_sum = sum(ending_digital_roots)
    
    print("ENDING PATTERN: /1/2/7/7/2")
    print(f"Ending digital roots: {ending_digital_roots}")
    print(f"Ending sum: {ending_sum}")
    print(f"Ending digital root: {digital_root(ending_sum)}")
    print()
    
    # Calculate what we need to achieve DR=8
    # We need: base_sum + adjustment_dr + ending_sum = target_sum
    # Where digital_root(target_sum) = 8
    
    # Target sum should have DR=8
    # The smallest sum with DR=8 is 8 itself
    # But we need to find the right target considering our current total
    
    current_total = base_sum + ending_sum
    current_dr = digital_root(current_total)
    
    print(f"Current total (base + ending): {current_total}")
    print(f"Current digital root: {current_dr}")
    print()
    
    # Find the adjustment needed
    # We need to add something to make the final DR = 8
    # DR works in cycles of 9, so we need to find what to add
    
    print("CALCULATING ADJUSTMENT NUMBER:")
    
    # Try different adjustment values to find what gives us DR=8
    for adjustment_dr in range(1, 10):
        test_total = current_total + adjustment_dr
        test_dr = digital_root(test_total)
        
        print(f"  If we add DR={adjustment_dr}: total={test_total}, DR={test_dr}")
        
        if test_dr == 8:
            print(f"  ✓ FOUND: Need to add a number with DR={adjustment_dr}")
            
            # Generate example numbers with this digital root
            example_numbers = []
            for i in range(1, 100):
                if digital_root(i) == adjustment_dr:
                    example_numbers.append(i)
                    if len(example_numbers) >= 10:
                        break
            
            print(f"  Example numbers with DR={adjustment_dr}: {example_numbers}")
            
            # Recommend the smallest number
            recommended = example_numbers[0]
            print(f"  RECOMMENDED: {recommended}")
            print()
            
            # Verify the complete sequence
            complete_sequence_numbers = base_numbers + [recommended] + ending_pattern
            complete_digital_roots = [digital_root(n) for n in complete_sequence_numbers]
            complete_sum = sum(complete_digital_roots)
            complete_dr = digital_root(complete_sum)
            
            print("VERIFICATION:")
            print(f"Complete sequence length: {len(complete_sequence_numbers)}")
            print(f"Complete sequence digital root sum: {complete_sum}")
            print(f"Complete sequence digital root: {complete_dr}")
            print(f"Final number in sequence: {complete_sequence_numbers[-1]}")
            print()
            
            if complete_dr == 8:
                print("✓ VERIFICATION PASSED: Final sequence achieves DR=8")
                
                # Show the final pattern
                final_pattern = complete_sequence_numbers[-6:]  # Last 6 numbers
                final_dr_pattern = [digital_root(n) for n in final_pattern]
                
                print("FINAL ENDING PATTERN:")
                print(f"Numbers: {'/'.join(map(str, final_pattern))}")
                print(f"Digital roots: {final_dr_pattern}")
                
                return {
                    'adjustment_number': recommended,
                    'adjustment_dr': adjustment_dr,
                    'complete_dr': complete_dr,
                    'verification_passed': True,
                    'final_pattern': final_pattern
                }
            else:
                print("✗ VERIFICATION FAILED")
            
            break
    
    return None

def main():
    """Main calculation function."""
    result = calculate_adjustment_number()
    
    if result:
        print("=== FINAL RECOMMENDATION ===")
        print(f"Insert number: {result['adjustment_number']}")
        print(f"Digital root: {result['adjustment_dr']}")
        print(f"Final sequence pattern: .../{result['adjustment_number']}/1/2/7/7/2")
        print(f"Achieves overall DR: {result['complete_dr']}")
        print("Ready for atmospheric simulation: YES")
    else:
        print("=== ERROR ===")
        print("Could not find suitable adjustment number")

if __name__ == "__main__":
    main()