"""
Test knot untangling with a known phrase
"""

import hashlib
from knot_mathematics_hash_untangler import KnotMathematicsHashUntangler
import json

# Test with a common phrase
test_phrase = "the quick brown fox jumps over"
test_hash = hashlib.sha256(test_phrase.encode()).hexdigest()

print(f"Testing with phrase: '{test_phrase}'")
print(f"Hash: {test_hash[:32]}...")

untangler = KnotMathematicsHashUntangler()

# Convert to knot
knot_structure = untangler.hash_to_knot_structure(test_hash[:30])  # 30 chars to match phrase length
print(f"\nKnot crossings: {knot_structure['crossing_number']}")

# Calculate invariants
invariants = untangler.calculate_knot_invariants(knot_structure)
print(f"Alexander determinant: {invariants['alexander_det']:.2f}")
print(f"Writhe: {invariants['writhe']}")

# Untangle
untangling_result = untangler.untangle_with_constraints(knot_structure, charset='english')
print(f"\nRecovered text: '{untangling_result['solution']}'")
print(f"Confidence: {untangling_result['confidence']:.1%}")

# Check for partial matches
solution = untangling_result['solution'].lower()
words_found = []
for word in ['the', 'quick', 'brown', 'fox', 'jumps', 'over']:
    if word in solution:
        words_found.append(word)

print(f"Words found: {words_found}")
print(f"Word recovery rate: {len(words_found)}/6 = {len(words_found)/6:.1%}")

# Character accuracy
matches = sum(1 for a, b in zip(test_phrase, solution[:len(test_phrase)]) if a == b)
accuracy = matches / len(test_phrase)
print(f"Character accuracy: {accuracy:.1%}")

# Save detailed results
results = {
    'test_phrase': test_phrase,
    'hash': test_hash,
    'knot_crossings': knot_structure['crossing_number'],
    'solution': untangling_result['solution'],
    'confidence': untangling_result['confidence'],
    'words_found': words_found,
    'character_accuracy': accuracy
}

with open('phrase_test_results.json', 'w') as f:
    json.dump(results, f, indent=2)