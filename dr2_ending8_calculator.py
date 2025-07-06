"""
DR=2 Overall with DR=8 Ending Calculator
Calculate adjustment needed for overall DR=2 while maintaining final element DR=8
"""

def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def calculate_dr2_ending8_sequence():
    """Calculate sequence for overall DR=2 with final DR=8."""
    
    # Base sequence ending with 8
    base_sequence = "1584851/1584851/2736372/1584851/1584851/1584851/2736372/1584851/8263628/8263628/1736371/8263628/1584851/1584851/2736372/1584851/1583615472519/51615/51615/47274/51615/1584851/999/2531635/1/37634/574/3478/872/45145/55/215431/3478854/872/45/455/31221135/5534/264/1634/762353653/154/14472413141/10/58485/1/51/27472/9/99/8/636/12321/1/10/1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/1583615472519/8/1/181/8/151/20/540/12321/696/969/369/181/8/1/5/1/51/1/6/7/8/9/18/51/1/5/1/3/1/2/7/7/2/8"
    
    # Parse sequence
    numbers = [int(s) for s in base_sequence.split('/') if s.strip()]
    digital_roots = [digital_root(n) for n in numbers]
    
    # Calculate current sum
    current_sum = sum(digital_roots)
    current_dr = digital_root(current_sum)
    
    print("=== DR=2 OVERALL WITH DR=8 ENDING CALCULATION ===")
    print(f"Base sequence length: {len(numbers)}")
    print(f"Current DR sum: {current_sum}")
    print(f"Current overall DR: {current_dr}")
    print(f"Final element: {numbers[-1]} (DR: {digital_root(numbers[-1])})")
    print()
    
    # Need to adjust to get overall DR=2
    # Find what adjustment is needed
    target_dr = 2
    
    # Calculate what we need to add/subtract to get DR=2
    print("CALCULATING ADJUSTMENT FOR DR=2:")
    
    # Try inserting different numbers before the final 8
    for test_dr in range(1, 10):
        test_sum = current_sum + test_dr
        test_overall_dr = digital_root(test_sum)
        
        print(f"  Insert DR={test_dr}: total sum={test_sum}, overall DR={test_overall_dr}")
        
        if test_overall_dr == target_dr:
            print(f"  ✓ FOUND: Insert number with DR={test_dr}")
            
            # Find smallest number with this DR
            recommended_number = test_dr if test_dr <= 9 else test_dr
            if test_dr == 9:
                recommended_number = 9
            
            # Insert before the final 8
            adjusted_numbers = numbers[:-1] + [recommended_number] + [numbers[-1]]
            adjusted_sequence = '/'.join(map(str, adjusted_numbers))
            
            # Verify
            adjusted_drs = [digital_root(n) for n in adjusted_numbers]
            adjusted_sum = sum(adjusted_drs)
            adjusted_overall_dr = digital_root(adjusted_sum)
            
            print(f"  Recommended number: {recommended_number}")
            print()
            
            print("VERIFICATION:")
            print(f"Adjusted sequence length: {len(adjusted_numbers)}")
            print(f"Adjusted DR sum: {adjusted_sum}")
            print(f"Adjusted overall DR: {adjusted_overall_dr}")
            print(f"Final element: {adjusted_numbers[-1]} (DR: {digital_root(adjusted_numbers[-1])})")
            print(f"Second-to-last element: {adjusted_numbers[-2]} (DR: {digital_root(adjusted_numbers[-2])})")
            
            if adjusted_overall_dr == target_dr and digital_root(adjusted_numbers[-1]) == 8:
                print("✓ VERIFICATION PASSED")
                print(f"Final sequence ending: .../{adjusted_numbers[-2]}/{adjusted_numbers[-1]}")
                
                return {
                    'sequence': adjusted_sequence,
                    'adjustment_number': recommended_number,
                    'adjustment_dr': test_dr,
                    'overall_dr': adjusted_overall_dr,
                    'final_dr': digital_root(adjusted_numbers[-1]),
                    'length': len(adjusted_numbers),
                    'verification_passed': True
                }
            else:
                print("✗ VERIFICATION FAILED")
            
            break
    
    return None

def main():
    """Calculate the DR=2 overall with DR=8 ending sequence."""
    result = calculate_dr2_ending8_sequence()
    
    if result:
        print("\n=== FINAL SEQUENCE FOR SIMULATION ===")
        print(f"Overall DR: {result['overall_dr']}")
        print(f"Final element DR: {result['final_dr']}")
        print(f"Sequence length: {result['length']}")
        print(f"Adjustment made: Added {result['adjustment_number']} (DR={result['adjustment_dr']})")
        print()
        print("COMPLETE SEQUENCE:")
        print(result['sequence'])
        
        return result['sequence']
    else:
        print("ERROR: Could not calculate adjustment")
        return None

if __name__ == "__main__":
    main()