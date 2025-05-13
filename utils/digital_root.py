"""
Digital Root Utility

Provides efficient methods for calculating digital roots using both traditional
and optimized approaches.
"""

def digital_root(n):
    """
    Traditional method of calculating digital root by summing digits recursively.
    
    Args:
        n (int): Input number
        
    Returns:
        int: Digital root of n
    """
    if n <= 0:
        return 0
        
    # Sum digits until we get a single-digit result
    while n >= 10:
        n = sum(int(digit) for digit in str(n))
        
    return n

def optimized_digital_root(n):
    """
    Optimized digital root calculation using the mathematical formula.
    Digital Root(n) = 1 + ((n - 1) % 9) for n > 0
    
    Args:
        n (int): Input number
        
    Returns:
        int: Digital root of n
    """
    if n <= 0:
        return 0
        
    return 1 + ((n - 1) % 9) if n > 0 else n

def is_tesla_node(n):
    """
    Check if a number is a Tesla node (3, 6, or 9).
    
    Args:
        n (int): Input number
        
    Returns:
        bool: True if n is a Tesla node, False otherwise
    """
    dr = optimized_digital_root(n)
    return dr in (3, 6, 9)
    
def digital_root_sequence(n, length=10):
    """
    Generate a sequence of digital roots for consecutive numbers.
    
    Args:
        n (int): Starting number
        length (int): Length of sequence to generate
        
    Returns:
        list: List of digital roots
    """
    return [optimized_digital_root(n + i) for i in range(length)]