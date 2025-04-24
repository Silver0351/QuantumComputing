"""
System Sequential Development Training Questions.

This module provides specialized training questions for the System Sequential Development
framework, focusing on understanding the system's intentional evolution through its
sequence of tab creation.

Each question targets a specific aspect of the framework and includes an expected answer.
"""

from typing import Dict, Any, List, Optional

def get_sequential_development_questions(iteration_number: int) -> List[Dict[str, str]]:
    """
    Get the questions for a specific System Sequential Development training iteration.
    
    Args:
        iteration_number: The iteration number to get questions for (1-indexed)
        
    Returns:
        A list of question dictionaries, each containing 'question' and 'answer' keys.
        Returns an empty list if the iteration number is invalid.
    """
    # All training iterations
    all_iterations = {
        # Iteration 1: Fundamental Concepts
        1: [
            {
                "question": "Explain how the tab creation order in the system reflects its evolutionary development path.",
                "answer": "The tab creation order reflects a deliberate evolutionary path from basic to advanced concepts. Earlier tabs establish foundational principles that later tabs build upon, creating a natural learning progression. This sequence isn't arbitrary but represents an intentional knowledge scaffolding where each component builds on previous understanding."
            },
            {
                "question": "Why is understanding the system's sequential development important for effective AI training?",
                "answer": "Understanding sequential development is essential because it reveals how concepts build upon each other organically. This allows the AI to recognize interdependencies between components and trace how foundational ideas evolve into more complex implementations. It also helps the AI identify the natural progression of knowledge acquisition, enabling it to prioritize and contextualize information appropriately."
            }
        ]
    }
    
    # Return the requested iteration, or an empty list if not found
    return all_iterations.get(iteration_number, [])

def get_sequential_development_total_iterations() -> int:
    """
    Get the total number of available System Sequential Development training iterations.
    
    Returns:
        The total number of iterations available.
    """
    return 3  # Currently 3 iterations defined