"""
System Verification Training Coordinator

This module coordinates the training process for the mathematical proofs in the system
verification component. It extracts proofs, manages the training process, validates
results, and integrates with the main system.

Usage: python system_verification_training_coordinator.py
"""

import os
import json
import time
from datetime import datetime
import importlib
import sys
import re
import random

# Import Anthropic for API calls
import anthropic
from anthropic import Anthropic

# Ensure we have the necessary API key
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
if not ANTHROPIC_API_KEY:
    print("ERROR: ANTHROPIC_API_KEY environment variable is not set.")
    print("This key is required for the mathematical proofs training system.")
    sys.exit(1)

# Initialize Anthropic client
client = Anthropic(api_key=ANTHROPIC_API_KEY)

# Configuration
CONFIG = {
    "proofs_file": "components/system_verification.py",
    "output_dir": "training_data/mathematical_proofs",
    "validation_threshold": 0.8,  # Minimum score for a successful validation
    "max_retries": 3,             # Maximum number of training retries per proof
    "model": "claude-3-5-sonnet-20241022", # the newest Anthropic model is "claude-3-5-sonnet-20241022" which was released October 22, 2024
    "temperature": 0.2,           # Low temperature for more deterministic responses
    "system_message": """You are Claude, a mathematical proof validator for an advanced quantum computational research platform. 
You are evaluating mathematical proofs related to a system that bridges quantum principles, vortex mathematics, and harmonic frameworks.
Your task is to carefully analyze mathematical proofs for accuracy, theoretical consistency, and notational precision.
Focus specifically on the mathematical reasoning, the logical flow of the proof, and its consistency with established principles."""
}

# Ensure output directory exists
os.makedirs(CONFIG["output_dir"], exist_ok=True)

class ProofExtractor:
    """Extracts mathematical proofs from the system verification component"""
    
    def __init__(self, file_path):
        """
        Initialize with the path to the system verification file
        
        Args:
            file_path: Path to the system_verification.py file
        """
        self.file_path = file_path
        
    def extract_all_proofs(self):
        """
        Extract all proofs from the system verification file
        
        Returns:
            List of proof dictionaries with title, content, and metadata
        """
        try:
            with open(self.file_path, "r") as f:
                content = f.read()
                
            # Use regex to find all proof expanders
            proof_pattern = r'with st\.expander\("(Proof \d+: [^"]+)"\):'
            matches = re.finditer(proof_pattern, content)
            
            proofs = []
            for match in matches:
                proof_title = match.group(1)
                line_number = content[:match.start()].count('\n') + 1
                
                # Extract proof content
                proof_content = self._extract_proof_content(line_number)
                
                # Parse the proof ID and name
                proof_id_match = re.match(r'Proof (\d+): (.+)', proof_title)
                if proof_id_match:
                    proof_id = int(proof_id_match.group(1))
                    proof_name = proof_id_match.group(2)
                else:
                    proof_id = len(proofs)
                    proof_name = proof_title
                
                # Create a proof dictionary
                proof = {
                    "id": proof_id,
                    "title": proof_title,
                    "name": proof_name,
                    "content": proof_content,
                    "line_number": line_number,
                    "categories": self._extract_categories(proof_content),
                    "concepts": self._extract_concepts(proof_content)
                }
                
                proofs.append(proof)
            
            # Sort proofs by ID
            proofs.sort(key=lambda p: p["id"])
            
            return proofs
        except Exception as e:
            print(f"Error extracting proofs: {e}")
            return []
    
    def _extract_proof_content(self, line_number):
        """
        Extract the content of a proof based on its starting line number
        
        Args:
            line_number: Line number where the proof starts
            
        Returns:
            The full text of the proof
        """
        try:
            with open(self.file_path, "r") as f:
                lines = f.readlines()
                
            # Start from the proof line
            proof_lines = []
            i = line_number
            in_proof = False
            
            # Skip the first line (with st.expander)
            i += 1
            
            # Look for "st.markdown("""" line
            while i < len(lines) and "st.markdown(\"\"\"" not in lines[i]:
                i += 1
                
            if i < len(lines):
                # Found the start of the proof content
                in_proof = True
                i += 1  # Move to first content line
                
                # Collect lines until the closing """
                while i < len(lines) and "\"\"\")" not in lines[i]:
                    proof_lines.append(lines[i])
                    i += 1
            
            return "".join(proof_lines)
        except Exception as e:
            print(f"Error extracting proof content: {e}")
            return ""
    
    def _extract_categories(self, content):
        """
        Extract categories from the proof content
        
        Args:
            content: The proof content text
            
        Returns:
            List of categories
        """
        categories = []
        
        # Look for keywords in the content to determine categories
        category_keywords = {
            "vortex_mathematics": ["vortex", "3-6-9", "digital root", "tesla"],
            "harmonic_framework": ["harmonic", "resonance", "frequency", "vibration", "musical"],
            "quantum_concepts": ["quantum", "tunneling", "superposition", "entanglement"],
            "fractal_calculus": ["fractal", "calculus", "topology", "dimensional"],
            "matrix_operations": ["matrix", "transformation", "domain mapping", "transposition"],
            "binary_encoding": ["binary", "encoding", "hash", "morse"],
            "logarithmic_principles": ["logarithmic", "log", "exponential", "scaling"],
            "dimensional_analysis": ["dimension", "3D", "topology", "extension"]
        }
        
        for category, keywords in category_keywords.items():
            for keyword in keywords:
                if keyword.lower() in content.lower():
                    if category not in categories:
                        categories.append(category)
                    break
        
        return categories
    
    def _extract_concepts(self, content):
        """
        Extract specific concepts from the proof content
        
        Args:
            content: The proof content text
            
        Returns:
            List of specific concepts
        """
        concepts = []
        
        # Look for specific concept patterns
        concept_patterns = [
            r"Theorem \d+: ([^\.]+)",
            r"\*\*([^:]+):\*\*",
            r"Definition: ([^\.]+)",
            r"Lemma \d+: ([^\.]+)"
        ]
        
        for pattern in concept_patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                concept = match.group(1).strip()
                if concept and concept not in concepts:
                    concepts.append(concept)
        
        return concepts

class TrainingManager:
    """Manages the training process for mathematical proofs"""
    
    def __init__(self, proofs):
        """
        Initialize with a list of proofs
        
        Args:
            proofs: List of proof dictionaries
        """
        self.proofs = proofs
        self.training_results = []
        
        # Create output directory if it doesn't exist
        os.makedirs(CONFIG["output_dir"], exist_ok=True)
        
        # Load previous results if available
        results_file = os.path.join(CONFIG["output_dir"], "training_results.json")
        if os.path.exists(results_file):
            try:
                with open(results_file, "r") as f:
                    self.training_results = json.load(f)
            except Exception as e:
                print(f"Error loading previous results: {e}")
    
    def run_training(self):
        """
        Run the training process for all proofs
        
        Returns:
            Dictionary with training results
        """
        print(f"Starting training process for {len(self.proofs)} mathematical proofs...")
        
        start_time = time.time()
        total_proofs = len(self.proofs)
        successful_proofs = 0
        
        for i, proof in enumerate(self.proofs):
            print(f"\nTraining on proof {i+1}/{total_proofs}: {proof['title']}")
            
            # Check if we already have a successful result for this proof
            existing_result = self._find_existing_result(proof["id"])
            if existing_result and existing_result.get("success", False):
                print(f"  Skipping - already trained successfully")
                successful_proofs += 1
                continue
            
            # Train on this proof
            result = self._train_on_proof(proof)
            
            # Update or add the result
            if existing_result:
                # Update existing result
                for key, value in result.items():
                    existing_result[key] = value
            else:
                # Add new result
                self.training_results.append(result)
            
            # Save results after each proof
            self._save_results()
            
            if result.get("success", False):
                successful_proofs += 1
        
        # Calculate statistics
        elapsed_time = time.time() - start_time
        success_rate = successful_proofs / total_proofs if total_proofs > 0 else 0
        
        # Summarize results
        summary = {
            "total_proofs": total_proofs,
            "successful_proofs": successful_proofs,
            "success_rate": success_rate,
            "elapsed_time": elapsed_time,
            "timestamp": datetime.now().isoformat(),
            "model": CONFIG["model"]
        }
        
        # Save summary
        with open(os.path.join(CONFIG["output_dir"], "training_summary.json"), "w") as f:
            json.dump(summary, f, indent=2)
        
        print(f"\nTraining completed: {successful_proofs}/{total_proofs} proofs successful ({success_rate*100:.1f}%)")
        print(f"Total time: {elapsed_time:.1f} seconds")
        
        return summary
    
    def _find_existing_result(self, proof_id):
        """
        Find an existing result for a proof
        
        Args:
            proof_id: ID of the proof to find
            
        Returns:
            The existing result dictionary or None
        """
        for result in self.training_results:
            if result.get("proof_id") == proof_id:
                return result
        return None
    
    def _train_on_proof(self, proof):
        """
        Train on a single proof
        
        Args:
            proof: The proof dictionary
            
        Returns:
            Dictionary with training result
        """
        # Prepare the prompt
        prompt = self._create_training_prompt(proof)
        
        # Create a result dictionary
        result = {
            "proof_id": proof["id"],
            "proof_title": proof["title"],
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "validation_score": 0,
            "retries": 0
        }
        
        # Try training with retries
        max_retries = CONFIG["max_retries"]
        for attempt in range(max_retries):
            result["retries"] = attempt + 1
            
            try:
                print(f"  Attempt {attempt+1}/{max_retries}...")
                
                # Call the Anthropic API
                response = client.messages.create(
                    model=CONFIG["model"],
                    max_tokens=2000,
                    temperature=CONFIG["temperature"],
                    system=CONFIG["system_message"],
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                
                # Extract the response text
                response_text = response.content[0].text
                
                # Save the response
                result["response"] = response_text
                
                # Validate the response
                validation_result = self._validate_response(proof, response_text)
                result["validation_score"] = validation_result["score"]
                result["validation_details"] = validation_result["details"]
                
                # Check if validation passed
                if validation_result["score"] >= CONFIG["validation_threshold"]:
                    result["success"] = True
                    print(f"  Success! Validation score: {validation_result['score']:.2f}")
                    break
                else:
                    print(f"  Validation failed. Score: {validation_result['score']:.2f}")
                    
                    # Wait before retrying
                    if attempt < max_retries - 1:
                        time.sleep(2)
            
            except Exception as e:
                print(f"  Error during training: {e}")
                result["error"] = str(e)
                
                # Wait before retrying
                if attempt < max_retries - 1:
                    time.sleep(5)
        
        # Save the result file for this proof
        proof_file = os.path.join(CONFIG["output_dir"], f"proof_{proof['id']:02d}.json")
        with open(proof_file, "w") as f:
            json.dump({
                "proof": proof,
                "training_result": result
            }, f, indent=2)
        
        return result
    
    def _create_training_prompt(self, proof):
        """
        Create a training prompt for a proof
        
        Args:
            proof: The proof dictionary
            
        Returns:
            Training prompt text
        """
        prompt = f"""Please analyze the following mathematical proof titled "{proof['title']}" carefully.

MATHEMATICAL PROOF:
{proof['content']}

Your task:
1. Summarize the key mathematical concepts in this proof
2. Explain the logical flow of the proof step by step
3. Identify any mathematical notations or special terms used
4. Evaluate the proof's mathematical validity and theoretical consistency
5. Suggest how this proof relates to the broader mathematical framework

Focus specifically on the mathematical aspects, theoretical consistency, and notational precision of the proof.
"""
        return prompt
    
    def _validate_response(self, proof, response):
        """
        Validate a training response
        
        Args:
            proof: The proof dictionary
            response: The response text
            
        Returns:
            Dictionary with validation result
        """
        # Create a validation dictionary
        validation = {
            "score": 0,
            "details": {}
        }
        
        # Calculate concept coverage
        validation["details"]["concept_coverage"] = self._calculate_concept_coverage(proof, response)
        
        # Check for mathematical structure
        validation["details"]["mathematical_structure"] = self._check_mathematical_structure(response)
        
        # Check for notation precision
        validation["details"]["notation_precision"] = self._check_notation_precision(response)
        
        # Calculate the overall score as a weighted average
        weights = {
            "concept_coverage": 0.5,
            "mathematical_structure": 0.3,
            "notation_precision": 0.2
        }
        
        overall_score = sum(validation["details"][key]["score"] * weights[key] 
                          for key in weights)
        
        validation["score"] = overall_score
        return validation
    
    def _calculate_concept_coverage(self, proof, response):
        """
        Calculate how well the response covers the concepts in the proof
        
        Args:
            proof: The proof dictionary
            response: The response text
            
        Returns:
            Dictionary with concept coverage score and details
        """
        # Get concepts from the proof
        proof_concepts = proof.get("concepts", [])
        proof_categories = proof.get("categories", [])
        
        # Count how many concepts are mentioned in the response
        mentioned_concepts = []
        for concept in proof_concepts:
            if concept.lower() in response.lower():
                mentioned_concepts.append(concept)
        
        # Count how many categories are covered in the response
        covered_categories = []
        category_keywords = {
            "vortex_mathematics": ["vortex", "3-6-9", "digital root", "tesla"],
            "harmonic_framework": ["harmonic", "resonance", "frequency", "vibration", "musical"],
            "quantum_concepts": ["quantum", "tunneling", "superposition", "entanglement"],
            "fractal_calculus": ["fractal", "calculus", "topology", "dimensional"],
            "matrix_operations": ["matrix", "transformation", "domain mapping", "transposition"],
            "binary_encoding": ["binary", "encoding", "hash", "morse"],
            "logarithmic_principles": ["logarithmic", "log", "exponential", "scaling"],
            "dimensional_analysis": ["dimension", "3D", "topology", "extension"]
        }
        
        for category in proof_categories:
            keywords = category_keywords.get(category, [])
            for keyword in keywords:
                if keyword.lower() in response.lower():
                    if category not in covered_categories:
                        covered_categories.append(category)
                    break
        
        # Calculate scores
        concept_score = len(mentioned_concepts) / len(proof_concepts) if proof_concepts else 1.0
        category_score = len(covered_categories) / len(proof_categories) if proof_categories else 1.0
        
        # Combine scores with more weight on concepts
        combined_score = 0.7 * concept_score + 0.3 * category_score
        
        return {
            "score": combined_score,
            "mentioned_concepts": mentioned_concepts,
            "covered_categories": covered_categories,
            "concept_coverage": concept_score,
            "category_coverage": category_score
        }
    
    def _check_mathematical_structure(self, response):
        """
        Check the mathematical structure of the response
        
        Args:
            response: The response text
            
        Returns:
            Dictionary with mathematical structure score and details
        """
        # Check for mathematical elements
        has_definitions = bool(re.search(r"Definition|is defined as", response))
        has_theorems = bool(re.search(r"Theorem|Lemma|Corollary", response))
        has_equations = bool(re.search(r"=|\+|-|\*|\/|\^|\(|\)|∫|∂|∇|∑|∏", response))
        has_logical_flow = bool(re.search(r"therefore|thus|hence|because|since|implies", response))
        has_steps = bool(re.search(r"step \d|first|second|third|finally", response))
        
        # Calculate a score based on these elements
        score = 0.0
        if has_definitions:
            score += 0.2
        if has_theorems:
            score += 0.2
        if has_equations:
            score += 0.2
        if has_logical_flow:
            score += 0.2
        if has_steps:
            score += 0.2
        
        return {
            "score": score,
            "has_definitions": has_definitions,
            "has_theorems": has_theorems,
            "has_equations": has_equations,
            "has_logical_flow": has_logical_flow,
            "has_steps": has_steps
        }
    
    def _check_notation_precision(self, response):
        """
        Check the notation precision of the response
        
        Args:
            response: The response text
            
        Returns:
            Dictionary with notation precision score and details
        """
        # Check for precise notation
        has_variables = bool(re.search(r"[a-zA-Z]_[a-zA-Z0-9]", response))
        has_mathematical_symbols = bool(re.search(r"∫|∂|∇|∑|∏|√|≤|≥|≠|∈|∉|∀|∃|→|⇒|⇔", response))
        has_consistent_notation = not bool(re.search(r"inconsistent notation", response.lower()))
        has_equation_references = bool(re.search(r"equation \d|formula \d|expression \d", response.lower()))
        
        # Calculate a score based on these elements
        score = 0.0
        if has_variables:
            score += 0.25
        if has_mathematical_symbols:
            score += 0.25
        if has_consistent_notation:
            score += 0.25
        if has_equation_references:
            score += 0.25
        
        return {
            "score": score,
            "has_variables": has_variables,
            "has_mathematical_symbols": has_mathematical_symbols,
            "has_consistent_notation": has_consistent_notation,
            "has_equation_references": has_equation_references
        }
    
    def _save_results(self):
        """Save the training results to a JSON file"""
        results_file = os.path.join(CONFIG["output_dir"], "training_results.json")
        with open(results_file, "w") as f:
            json.dump(self.training_results, f, indent=2)

def main():
    """Main function to run the training process"""
    # Print header
    print("=" * 80)
    print("Mathematical Proofs Training System".center(80))
    print("=" * 80)
    
    # Extract proofs
    print("\nExtracting mathematical proofs from system verification component...")
    extractor = ProofExtractor(CONFIG["proofs_file"])
    proofs = extractor.extract_all_proofs()
    
    if not proofs:
        print("ERROR: No proofs found in the system verification component.")
        return
    
    print(f"Found {len(proofs)} mathematical proofs:")
    for i, proof in enumerate(proofs):
        print(f"  {i+1}. {proof['title']}")
    
    # Run training
    print("\nStarting training process...")
    manager = TrainingManager(proofs)
    results = manager.run_training()
    
    # Print completion message
    print("\n" + "=" * 80)
    print("Training complete!".center(80))
    print("=" * 80)
    print(f"Successfully trained on {results['successful_proofs']}/{results['total_proofs']} proofs")
    print(f"Success rate: {results['success_rate']*100:.1f}%")
    print(f"Training data saved to: {CONFIG['output_dir']}")
    print("=" * 80)

if __name__ == "__main__":
    main()