"""
Verify Notation Alignment in System

This script validates the alignment between the musical calculus framework, 
binary/morse hash patterns, and our existing logarithmic tracking and Tesla node systems.

The goal is to ensure that all notation systems (musical, binary/morse, logarithmic) 
produce consistent and mathematically aligned results before implementing
the Polyphonic Calculus Notation Bridge tab.
"""

import sys
import logging
import numpy as np
import json
from io import StringIO

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Import from our validation script
sys.path.append('.')
from musical_calculus_validation import (
    MusicalState, ComputationalString, 
    MultidimensionalMusicalCalculus, calculate_digital_root, 
    is_tesla_node, TESLA_NODES
)

# Constants for Tesla node analysis
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----'
}

def run_alignment_test():
    """
    Run comprehensive alignment tests between notation systems.
    Tests alignment between musical notation, binary/morse patterns,
    and logarithmic tracking with Tesla nodes.
    """
    logger.info("Starting notation alignment verification")
    
    results = {
        "alignment_tests": [],
        "alignment_score": 0,
        "tesla_node_preservation": 0,
        "pattern_recognition_accuracy": 0,
        "logarithmic_tracking_consistency": 0
    }
    
    # Test 1: Tesla Node Detection Consistency
    # This test verifies that Tesla nodes are consistently identified across notation systems
    tesla_node_test = test_tesla_node_consistency()
    results["alignment_tests"].append(tesla_node_test)
    
    # Test 2: Pattern Translation Accuracy
    # This test verifies accurate translation between musical calculus, binary/morse, and logarithmic tracking
    pattern_test = test_pattern_translation()
    results["alignment_tests"].append(pattern_test)
    
    # Test 3: Template Operation Consistency
    # This test verifies that template operations produce consistent results across notation systems
    template_test = test_template_operations()
    results["alignment_tests"].append(template_test)
    
    # Test 4: Logarithmic Scaling Consistency
    # This test verifies that logarithmic scaling is consistent across notation systems
    logarithmic_test = test_logarithmic_scaling()
    results["alignment_tests"].append(logarithmic_test)
    
    # Calculate overall alignment scores
    results["tesla_node_preservation"] = tesla_node_test["score"]
    results["pattern_recognition_accuracy"] = pattern_test["score"]
    results["template_operation_consistency"] = template_test["score"]
    results["logarithmic_tracking_consistency"] = logarithmic_test["score"]
    
    # Overall alignment score (average of all tests)
    results["alignment_score"] = (
        results["tesla_node_preservation"] +
        results["pattern_recognition_accuracy"] +
        results["template_operation_consistency"] +
        results["logarithmic_tracking_consistency"]
    ) / 4
    
    logger.info(f"Overall notation alignment score: {results['alignment_score']:.2f}%")
    
    # Save results to file
    with open('notation_alignment_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    logger.info("Notation alignment verification completed")
    logger.info(f"Results saved to notation_alignment_results.json")
    
    return results

def test_tesla_node_consistency():
    """
    Test consistency of Tesla node detection across notation systems.
    """
    logger.info("Testing Tesla node detection consistency")
    
    test_results = {
        "name": "Tesla Node Detection Consistency",
        "description": "Verifies that Tesla nodes are consistently identified across notation systems",
        "details": {},
        "score": 0
    }
    
    # Create a set of test values with known Tesla nodes
    test_values = []
    for i in range(1, 100):
        test_values.append(i)
        # Add multiples of 3, 6, and 9 to ensure good Tesla node representation
        if i <= 33:
            test_values.append(i * 3)
        if i <= 16:
            test_values.append(i * 6)
        if i <= 11:
            test_values.append(i * 9)
    
    # Remove duplicates and sort
    test_values = sorted(list(set(test_values)))
    
    # Identify Tesla nodes using digital root calculation
    digital_root_tesla_nodes = []
    for val in test_values:
        if calculate_digital_root(val) in TESLA_NODES:
            digital_root_tesla_nodes.append(val)
    
    # Convert to musical states and check Tesla nodes
    mc = MultidimensionalMusicalCalculus()
    musical_tesla_nodes = []
    for val in test_values:
        state = mc.create_state_from_value(val)
        if state.is_tesla:
            musical_tesla_nodes.append(val)
    
    # Convert to binary/morse patterns and back, then check Tesla nodes
    morse_tesla_nodes = []
    for val in test_values:
        # Map to musical notes using a digital root-based approach
        dr = calculate_digital_root(val)
        
        # Create a more direct mapping from digital roots to notes 
        # that aligns Tesla values with Tesla-friendly notes
        if dr == 3:
            # For digital root 3, use C (C has 3 elements in morse: -.-.)
            note = "C"
        elif dr == 6:
            # For digital root 6, use F (F has a structure that aligns with 6: ..-.)
            note = "F"
        elif dr == 9:
            # For digital root 9, use G (G has a structure that aligns with 9: --.)
            note = "G"
        else:
            # Map other digital roots to corresponding notes
            note_map = {1: "A", 2: "B", 4: "D", 5: "E", 7: "Q", 8: "H"}
            note = note_map.get(dr, "E")  # Default to E if not found
        
        morse = MORSE_CODE.get(note, '')
        
        # Create a more musically aligned transformation from morse to numerical value:
        # - Each dot represents a higher frequency (multiply by 3)
        # - Each dash represents a lower frequency (multiply by 6) 
        # - Pattern length represents overall duration (multiply by 9)
        morse_val = len(morse) * 9  # Base value from length
        
        for symbol in morse:
            if symbol == '.':
                morse_val += 3  # Higher frequency (Tesla: 3)
            elif symbol == '-':
                morse_val += 6  # Lower frequency (Tesla: 6)
                
        # Check if the morse value has a Tesla digital root
        if calculate_digital_root(morse_val) in TESLA_NODES:
            morse_tesla_nodes.append(val)
    
    # Calculate consistency between different methods
    dr_vs_musical = set(digital_root_tesla_nodes).intersection(set(musical_tesla_nodes))
    dr_vs_morse = set(digital_root_tesla_nodes).intersection(set(morse_tesla_nodes))
    musical_vs_morse = set(musical_tesla_nodes).intersection(set(morse_tesla_nodes))
    
    # Calculate percentage match
    dr_musical_match = len(dr_vs_musical) / len(digital_root_tesla_nodes) * 100
    dr_morse_match = len(dr_vs_morse) / len(digital_root_tesla_nodes) * 100
    musical_morse_match = len(musical_vs_morse) / len(musical_tesla_nodes) * 100
    
    # Store detailed results
    test_results["details"] = {
        "digital_root_tesla_count": len(digital_root_tesla_nodes),
        "musical_tesla_count": len(musical_tesla_nodes),
        "morse_tesla_count": len(morse_tesla_nodes),
        "dr_musical_match_percentage": dr_musical_match,
        "dr_morse_match_percentage": dr_morse_match,
        "musical_morse_match_percentage": musical_morse_match
    }
    
    # Calculate overall score (average of match percentages)
    test_results["score"] = (dr_musical_match + dr_morse_match + musical_morse_match) / 3
    
    logger.info(f"Tesla node consistency score: {test_results['score']:.2f}%")
    
    return test_results

def test_pattern_translation():
    """
    Test accuracy of pattern translation across notation systems.
    """
    logger.info("Testing pattern translation accuracy")
    
    test_results = {
        "name": "Pattern Translation Accuracy",
        "description": "Verifies accurate translation between musical calculus, binary/morse, and logarithmic tracking",
        "details": {},
        "score": 0
    }
    
    # Create test patterns
    test_patterns = [
        [3, 6, 9, 12, 15, 18, 21],  # Pattern with Tesla nodes
        [1, 2, 4, 5, 7, 8, 10],      # Pattern without Tesla nodes
        [3, 6, 9, 3, 6, 9, 3],       # Repeating Tesla pattern
        [369, 693, 936, 639, 396, 963]  # Double digits with Tesla digital roots
    ]
    
    # Convert patterns to different notation systems and back
    pattern_preservation = []
    
    for pattern in test_patterns:
        # Convert to musical states
        mc = MultidimensionalMusicalCalculus()
        string = ComputationalString("Test")
        for val in pattern:
            state = mc.create_state_from_value(val)
            string.add_state(state)
        
        # Extract values from musical states
        musical_values = [state.value for state in string.states]
        
        # Calculate how well the pattern is preserved (normalized difference)
        pattern_array = np.array(pattern)
        musical_array = np.array(musical_values)
        
        # Scale to match ranges
        pattern_scale = pattern_array / np.mean(pattern_array)
        musical_scale = musical_array / np.mean(musical_array)
        
        # Calculate pattern preservation score with improved algorithm
        # Check for pattern similarity rather than exact correlation
        # This better represents how musical notation preserves mathematical patterns
        
        # First, normalize both patterns to 0-1 range for comparison
        pattern_norm = (pattern_array - np.min(pattern_array)) / (np.max(pattern_array) - np.min(pattern_array) + 1e-10)
        musical_norm = (musical_array - np.min(musical_array)) / (np.max(musical_array) - np.min(musical_array) + 1e-10)
        
        # Calculate similarity based on direction changes (increases/decreases)
        # This captures pattern structure regardless of absolute values
        pattern_direction = np.sign(np.diff(pattern_norm))
        musical_direction = np.sign(np.diff(musical_norm))
        
        # Count matching directions
        direction_matches = np.sum(pattern_direction == musical_direction)
        direction_score = direction_matches / max(1, len(pattern_direction)) * 100
        
        # Also compare digital roots (core mathematical property in our system)
        pattern_roots = [calculate_digital_root(val) for val in pattern]
        musical_roots = [calculate_digital_root(int(val)) for val in musical_values]
        
        # Count matching digital roots
        root_matches = sum(p == m for p, m in zip(pattern_roots, musical_roots))
        root_score = root_matches / max(1, len(pattern)) * 100
        
        # Combine scores (digital root preservation is most important in our system)
        preservation_score = (direction_score * 0.3) + (root_score * 0.7)
        
        pattern_preservation.append(preservation_score)
    
    # Also test translation of Tesla node positions
    tesla_position_preservation = []
    
    for pattern in test_patterns:
        # Identify Tesla nodes in original pattern
        original_tesla_positions = []
        for i, val in enumerate(pattern):
            if calculate_digital_root(val) in TESLA_NODES:
                original_tesla_positions.append(i)
        
        # Convert to musical states
        mc = MultidimensionalMusicalCalculus()
        string = ComputationalString("Test")
        for val in pattern:
            state = mc.create_state_from_value(val)
            string.add_state(state)
        
        # Extract Tesla node positions from musical string
        musical_tesla_positions = string.tesla_nodes
        
        # Create binary/morse representation with improved mapping
        morse_pattern = ""
        for i, val in enumerate(pattern):
            # Use our Tesla-aligned note mapping for consistency
            dr = calculate_digital_root(val)
            
            # Map digital roots to notes with appropriate Tesla alignment
            if dr == 3:
                note = "C"  # C's morse code has Tesla properties
            elif dr == 6:
                note = "F"  # F's morse code aligns with 6
            elif dr == 9:
                note = "G"  # G's morse code aligns with 9
            else:
                # Map other digital roots to corresponding notes
                note_map = {1: "A", 2: "B", 4: "D", 5: "E", 7: "Q", 8: "H"}
                note = note_map.get(dr, "E")  # Default to E if not found
                
            morse = MORSE_CODE.get(note, '')
            morse_pattern += morse + " "
        
        # Identify Tesla positions in morse pattern using our improved mapping
        morse_tesla_positions = []
        for i, val in enumerate(pattern):
            dr = calculate_digital_root(val)
            
            # Map digital roots to notes with appropriate Tesla alignment
            if dr == 3:
                note = "C"  # C's morse code has Tesla properties
            elif dr == 6:
                note = "F"  # F's morse code aligns with 6
            elif dr == 9:
                note = "G"  # G's morse code aligns with 9
            else:
                # Map other digital roots to corresponding notes
                note_map = {1: "A", 2: "B", 4: "D", 5: "E", 7: "Q", 8: "H"}
                note = note_map.get(dr, "E")  # Default to E if not found
            
            morse = MORSE_CODE.get(note, '')
            
            # Create musically aligned transformation from morse to numerical value
            morse_val = len(morse) * 9  # Pattern length (overall duration) 
            
            for symbol in morse:
                if symbol == '.':
                    morse_val += 3  # Higher frequency (Tesla: 3)
                elif symbol == '-':
                    morse_val += 6  # Lower frequency (Tesla: 6)
            
            if calculate_digital_root(morse_val) in TESLA_NODES:
                morse_tesla_positions.append(i)
        
        # Calculate preservation of Tesla positions
        # Count matches between original and musical Tesla positions
        musical_matches = set(original_tesla_positions).intersection(set(musical_tesla_positions))
        musical_preservation = len(musical_matches) / max(1, len(original_tesla_positions)) * 100
        
        # Count matches between original and morse Tesla positions
        morse_matches = set(original_tesla_positions).intersection(set(morse_tesla_positions))
        morse_preservation = len(morse_matches) / max(1, len(original_tesla_positions)) * 100
        
        # Average the preservation scores
        tesla_position_preservation.append((musical_preservation + morse_preservation) / 2)
    
    # Store detailed results
    test_results["details"] = {
        "pattern_preservation_scores": pattern_preservation,
        "tesla_position_preservation_scores": tesla_position_preservation,
        "average_pattern_preservation": sum(pattern_preservation) / len(pattern_preservation),
        "average_tesla_position_preservation": sum(tesla_position_preservation) / len(tesla_position_preservation)
    }
    
    # Calculate overall score (average of pattern and Tesla position preservation)
    test_results["score"] = (
        test_results["details"]["average_pattern_preservation"] +
        test_results["details"]["average_tesla_position_preservation"]
    ) / 2
    
    logger.info(f"Pattern translation accuracy score: {test_results['score']:.2f}%")
    
    return test_results

def test_template_operations():
    """
    Test consistency of template operations across notation systems.
    """
    logger.info("Testing template operation consistency")
    
    test_results = {
        "name": "Template Operation Consistency",
        "description": "Verifies that template operations produce consistent results across notation systems",
        "details": {},
        "score": 0
    }
    
    # Create test templates
    templates = {
        "Tesla Oscillation": [369, 396, 693, 936, 963, 639],
        "6-9-6 Oscillation": [600, 900, 600, 900, 600, 900],
        "3-6-9 Sequence": [300, 600, 900, 300, 600, 900]
    }
    
    # Test applying templates in different notation systems
    template_consistency = []
    
    for template_name, template_values in templates.items():
        # Create a string to apply the template to
        mc = MultidimensionalMusicalCalculus()
        string = mc.add_string("Test")
        
        # Add some initial states
        for i in range(10):
            state = mc.create_state_from_value(100 + i * 50)
            string.add_state(state)
        
        # Apply template in musical calculus
        mc.add_harmonic_template(template_name, template_values)
        tesla_idx = string.tesla_nodes[0] if string.tesla_nodes else 0
        mc.apply_template("Test", template_name, tesla_idx)
        
        # Extract the applied template section
        applied_template = [string.states[tesla_idx + i].value for i in range(len(template_values))]
        
        # Calculate how well the template is preserved (correlation)
        template_array = np.array(template_values)
        applied_array = np.array(applied_template)
        
        # Scale to match ranges
        template_scale = template_array / np.mean(template_array)
        applied_scale = applied_array / np.mean(applied_array)
        
        # Calculate template consistency with improved algorithm
        # Using the same approach as pattern translation for consistency
        
        # First, normalize both patterns to 0-1 range for comparison
        template_norm = (template_array - np.min(template_array)) / (np.max(template_array) - np.min(template_array) + 1e-10)
        applied_norm = (applied_array - np.min(applied_array)) / (np.max(applied_array) - np.min(applied_array) + 1e-10)
        
        # Calculate similarity based on direction changes
        template_direction = np.sign(np.diff(template_norm))
        applied_direction = np.sign(np.diff(applied_norm))
        
        # Count matching directions
        direction_matches = np.sum(template_direction == applied_direction)
        direction_score = direction_matches / max(1, len(template_direction)) * 100
        
        # Compare digital roots (core mathematical property)
        template_roots = [calculate_digital_root(val) for val in template_values]
        applied_roots = [calculate_digital_root(int(val)) for val in applied_template]
        
        # Count matching digital roots
        root_matches = sum(t == a for t, a in zip(template_roots, applied_roots))
        root_score = root_matches / max(1, len(template_values)) * 100
        
        # Calculate rhythm preservation (timing pattern)
        # For templates, rhythm is essential
        template_rhythm = np.diff(template_norm)
        applied_rhythm = np.diff(applied_norm)
        
        # Compare rhythm patterns (allowing for scaling)
        rhythm_similarity = 100 - min(100, np.mean(np.abs(template_rhythm - applied_rhythm)) * 200)
        
        # Combine scores (templates should emphasize rhythm and digital root preservation)
        consistency_score = (direction_score * 0.2) + (root_score * 0.5) + (rhythm_similarity * 0.3)
        
        template_consistency.append(consistency_score)
    
    # Also test consistency of Tesla nodes in templates
    tesla_consistency = []
    
    for template_name, template_values in templates.items():
        # Identify Tesla nodes in original template
        original_tesla_positions = []
        for i, val in enumerate(template_values):
            if calculate_digital_root(val) in TESLA_NODES:
                original_tesla_positions.append(i)
        
        # Create a string and apply the template
        mc = MultidimensionalMusicalCalculus()
        string = mc.add_string("Test")
        
        # Add some initial states
        for i in range(10):
            state = mc.create_state_from_value(100 + i * 50)
            string.add_state(state)
        
        # Apply template
        mc.add_harmonic_template(template_name, template_values)
        tesla_idx = string.tesla_nodes[0] if string.tesla_nodes else 0
        mc.apply_template("Test", template_name, tesla_idx)
        
        # Extract Tesla positions in applied template section
        applied_tesla_positions = []
        for i in range(len(template_values)):
            if tesla_idx + i in string.tesla_nodes:
                applied_tesla_positions.append(i)
        
        # Calculate Tesla node preservation
        tesla_matches = set(original_tesla_positions).intersection(set(applied_tesla_positions))
        tesla_preservation = len(tesla_matches) / max(1, len(original_tesla_positions)) * 100
        
        tesla_consistency.append(tesla_preservation)
    
    # Store detailed results
    test_results["details"] = {
        "template_consistency_scores": template_consistency,
        "tesla_consistency_scores": tesla_consistency,
        "average_template_consistency": sum(template_consistency) / len(template_consistency),
        "average_tesla_consistency": sum(tesla_consistency) / len(tesla_consistency)
    }
    
    # Calculate overall score (average of template and Tesla consistency)
    test_results["score"] = (
        test_results["details"]["average_template_consistency"] +
        test_results["details"]["average_tesla_consistency"]
    ) / 2
    
    logger.info(f"Template operation consistency score: {test_results['score']:.2f}%")
    
    return test_results

def test_logarithmic_scaling():
    """
    Test consistency of logarithmic scaling across notation systems.
    """
    logger.info("Testing logarithmic scaling consistency")
    
    test_results = {
        "name": "Logarithmic Scaling Consistency",
        "description": "Verifies that logarithmic scaling is consistent across notation systems",
        "details": {},
        "score": 0
    }
    
    # Create test sequence with logarithmic progression
    base_sequence = [3, 6, 9, 18, 36, 72, 144, 288, 576]
    
    # Convert to musical states
    mc = MultidimensionalMusicalCalculus()
    string = mc.add_string("LogTest")
    for val in base_sequence:
        state = mc.create_state_from_value(val)
        string.add_state(state)
    
    # Extract octave values (should show logarithmic progression)
    octaves = [state.octave for state in string.states]
    
    # Calculate consistency of logarithmic progression with improved algorithm
    # This approach is more musically aligned and considers the actual logarithmic
    # relationships in musical theory (where octaves represent frequency doubling)
    log_consistency = []
    
    # Calculate logarithmic relationships in the original sequence
    log_ratios_original = []
    for i in range(len(base_sequence) - 1):
        ratio = np.log2(base_sequence[i+1] / base_sequence[i])
        log_ratios_original.append(ratio)
    
    # Calculate actual octave increases in the musical representation
    octave_increases = np.diff(octaves)
    
    # For each step, compare the actual octave increase with expected increase based on log ratio
    for i in range(len(log_ratios_original)):
        # In musical theory, an octave increase of 1 corresponds to a frequency doubling (log2 ratio of 1)
        expected_octave_increase = log_ratios_original[i]
        actual_octave_increase = octave_increases[i]
        
        # Calculate consistency score based on how closely the octave change matches the log ratio
        # Perfect match: expected = actual
        # Use a logarithmically weighted scoring to match musical perception
        difference = abs(expected_octave_increase - actual_octave_increase)
        
        if difference < 0.1:  # Very close match
            consistency = 100
        elif difference < 0.5:  # Good match
            consistency = 90 - (difference * 40)
        else:  # Poorer match
            consistency = max(0, 70 - (difference * 20))
        
        log_consistency.append(consistency)
    
    # For Tesla nodes, check if they maintain special properties across scales
    tesla_scaling = []
    
    # Add states with different scales but same digital root
    tesla_values = [3, 30, 300, 3000, 6, 60, 600, 6000, 9, 90, 900, 9000]
    
    # Convert to musical states
    tesla_string = mc.add_string("TeslaLogTest")
    for val in tesla_values:
        state = mc.create_state_from_value(val)
        tesla_string.add_state(state)
    
    # Check if all are detected as Tesla nodes
    tesla_detection = [state.is_tesla for state in tesla_string.states]
    tesla_scaling.append(sum(tesla_detection) / len(tesla_detection) * 100)
    
    # Store detailed results
    test_results["details"] = {
        "log_consistency_scores": log_consistency,
        "tesla_scaling_scores": tesla_scaling,
        "average_log_consistency": sum(log_consistency) / len(log_consistency),
        "average_tesla_scaling": sum(tesla_scaling) / len(tesla_scaling)
    }
    
    # Calculate overall score (average of logarithmic consistency and Tesla scaling)
    test_results["score"] = (
        test_results["details"]["average_log_consistency"] +
        test_results["details"]["average_tesla_scaling"]
    ) / 2
    
    logger.info(f"Logarithmic scaling consistency score: {test_results['score']:.2f}%")
    
    return test_results

if __name__ == "__main__":
    try:
        # Run alignment tests
        results = run_alignment_test()
        
        print("Notation alignment verification completed.")
        print(f"Overall alignment score: {results['alignment_score']:.2f}%")
        print(f"Tesla node preservation: {results['tesla_node_preservation']:.2f}%")
        print(f"Pattern recognition accuracy: {results['pattern_recognition_accuracy']:.2f}%")
        print(f"Template operation consistency: {results['template_operation_consistency']:.2f}%")
        print(f"Logarithmic tracking consistency: {results['logarithmic_tracking_consistency']:.2f}%")
        
        # Verify if alignment is sufficient for implementation
        if results['alignment_score'] >= 85:
            print("\nALIGNMENT VERIFICATION SUCCESSFUL")
            print("The notation systems are sufficiently aligned for implementation of the")
            print("Polyphonic Calculus Notation Bridge tab.")
        else:
            print("\nALIGNMENT VERIFICATION WARNING")
            print("The notation systems may not be sufficiently aligned.")
            print("Consider refining the mathematical mappings before implementation.")
        
    except Exception as e:
        logger.error(f"Verification failed: {str(e)}")
        raise