"""
Binary/Morse Pattern Helpers - Utility functions for binary and morse pattern operations

This module provides helper functions for working with binary and morse patterns,
including similarity calculations, digital root computations, and Tesla pattern analysis.
These functions help reduce code duplication across the codebase.
"""

def calculate_pattern_similarity(pattern1, pattern2):
    """
    Calculate similarity between binary patterns
    
    Args:
        pattern1: First binary pattern
        pattern2: Second binary pattern
        
    Returns:
        similarity: Similarity score (0-1)
    """
    # Ensure same length
    max_len = max(len(pattern1), len(pattern2))
    if max_len == 0:
        return 1.0  # Both empty
        
    # Pad with zeros
    pattern1 = pattern1.ljust(max_len, '0')
    pattern2 = pattern2.ljust(max_len, '0')
    
    # Count matching bits
    matches = sum(1 for a, b in zip(pattern1, pattern2) if a == b)
    
    return matches / max_len

def calculate_morse_similarity(morse1, morse2):
    """
    Calculate similarity between morse patterns
    
    Args:
        morse1: First morse pattern
        morse2: Second morse pattern
        
    Returns:
        similarity: Similarity score (0-1)
    """
    # Split into elements
    elements1 = morse1.split() if morse1 else []
    elements2 = morse2.split() if morse2 else []
    
    if not elements1 and not elements2:
        return 1.0  # Both empty
        
    if not elements1 or not elements2:
        return 0.0  # One empty
        
    # Calculate Jaccard similarity
    intersection = len(set(elements1).intersection(set(elements2)))
    union = len(set(elements1).union(set(elements2)))
    
    return intersection / union

def digital_root(n):
    """
    Calculate digital root of a number
    
    Args:
        n: Number to calculate digital root for
        
    Returns:
        dr: Digital root (1-9 or 0 for 0)
    """
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def check_tesla_sequence(values):
    """
    Check if values form a Tesla sequence (3,6,9 pattern)
    
    Args:
        values: List of values to check
        
    Returns:
        is_tesla: Whether the values form a Tesla sequence
    """
    if not values or len(values) < 3:
        return False
        
    # Check for prevalence of 3,6,9 values
    tesla_values = [3, 6, 9]
    tesla_count = sum(1 for v in values if v in tesla_values)
    
    # Need at least 3 Tesla values and at least 60% of values must be Tesla values
    return tesla_count >= 3 and (tesla_count / len(values)) >= 0.6

def calculate_tesla_weight(component, query):
    """
    Calculate Tesla pattern weight based on digital roots
    
    Args:
        component: Component name
        query: Query string
        
    Returns:
        weight: Tesla pattern weight (0-0.5)
    """
    # Calculate digital roots
    comp_dr = digital_root(len(component))
    query_dr = digital_root(len(query))
    
    # Define Tesla nodes
    tesla_nodes = [3, 6, 9]
    
    # Base weight
    weight = 0.0
    
    # Component has Tesla digital root
    if comp_dr in tesla_nodes:
        weight += 0.2
        
    # Query has Tesla digital root
    if query_dr in tesla_nodes:
        weight += 0.1
        
    # Both have same digital root
    if comp_dr == query_dr:
        weight += 0.1
        
    # Component contains Tesla digits
    if any(d in component for d in '369'):
        weight += 0.1
        
    return weight

def find_common_substring(strings):
    """
    Find longest common substring across multiple strings
    
    Args:
        strings: List of strings to search
        
    Returns:
        common: Longest common substring
    """
    if not strings:
        return ""
        
    # Start with first string
    common = strings[0]
    
    # Compare with each other string
    for s in strings[1:]:
        common = longest_common_substring(common, s)
        if not common:
            break
            
    return common

def longest_common_substring(s1, s2):
    """
    Find longest common substring between two strings
    
    Args:
        s1: First string
        s2: Second string
        
    Returns:
        lcs: Longest common substring
    """
    if not s1 or not s2:
        return ""
        
    m, n = len(s1), len(s2)
    dp = [[0] * (n+1) for _ in range(m+1)]
    max_length = 0
    end_pos = 0
    
    for i in range(1, m+1):
        for j in range(1, n+1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                if dp[i][j] > max_length:
                    max_length = dp[i][j]
                    end_pos = i
                    
    if max_length == 0:
        return ""
        
    return s1[end_pos-max_length:end_pos]

def find_common_morse_elements(patterns):
    """
    Find common morse elements across patterns
    
    Args:
        patterns: List of morse patterns
        
    Returns:
        common: List of common morse elements
    """
    if not patterns:
        return []
        
    # Split into elements
    element_sets = []
    for pattern in patterns:
        elements = pattern.split()
        element_sets.append(set(elements))
        
    # Find intersection
    if element_sets:
        common = element_sets[0]
        for s in element_sets[1:]:
            common = common.intersection(s)
            
        return list(common)
        
    return []

def calculate_combined_similarity(binary1, binary2, morse1, morse2, binary_weight=0.7, morse_weight=0.3):
    """
    Calculate combined similarity between components based on binary and morse patterns
    
    Args:
        binary1: First binary pattern
        binary2: Second binary pattern
        morse1: First morse pattern
        morse2: Second morse pattern
        binary_weight: Weight for binary similarity (default 0.7)
        morse_weight: Weight for morse similarity (default 0.3)
        
    Returns:
        similarity: Combined similarity score (0-1)
    """
    binary_similarity = calculate_pattern_similarity(binary1, binary2)
    morse_similarity = calculate_morse_similarity(morse1, morse2)
    
    return (binary_similarity * binary_weight) + (morse_similarity * morse_weight)