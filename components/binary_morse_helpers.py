"""
Binary/Morse Index Helpers - Utility functions for the binary/morse pattern matching system

This module provides helper functions needed for the binary/morse indexing system,
which implements the two-step process for pattern matching and permutation analysis.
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
        
    # Find common elements
    common = set(elements1).intersection(set(elements2))
    
    # Calculate Jaccard similarity
    similarity = len(common) / (len(set(elements1).union(set(elements2))))
    
    return similarity

def digital_root(n):
    """
    Calculate digital root of a number
    
    Args:
        n: Number to calculate digital root for
        
    Returns:
        root: Digital root (1-9)
    """
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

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
    
    # Tesla nodes (3,6,9)
    tesla_nodes = [3, 6, 9]
    
    # Base weight
    weight = 0.0
    
    # Component DR is Tesla node
    if comp_dr in tesla_nodes:
        weight += 0.2
    
    # Query DR is Tesla node
    if query_dr in tesla_nodes:
        weight += 0.1
    
    # Component and query DRs match
    if comp_dr == query_dr:
        weight += 0.1
    
    # Component has Tesla digits
    if any(d in component for d in '369'):
        weight += 0.1
    
    return weight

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
            
        return sorted(list(common))
        
    return []

def check_tesla_sequence(values):
    """
    Check if values form a Tesla sequence (3,6,9 pattern)
    
    Args:
        values: List of values to check
        
    Returns:
        is_sequence: Whether values form a Tesla sequence
    """
    if not values or len(values) < 3:
        return False
        
    # Count Tesla values (3,6,9)
    tesla_values = [3, 6, 9]
    tesla_count = sum(1 for v in values if v in tesla_values)
    
    # Need at least 3 Tesla values and at least 60% Tesla values
    return tesla_count >= 3 and (tesla_count / len(values)) >= 0.6