import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

class AIExplainer:
    def __init__(self):
        self.model_name = "gpt2"  # Using GPT-2 as a base model
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForCausalLM.from_pretrained(self.model_name)

    def explain_concept(self, concept_text: str, include_math: bool = True, max_length: int = 300) -> str:
        """
        Generate an AI-powered explanation for a quantum computing concept.

        Args:
            concept_text: The concept to explain
            include_math: Whether to include mathematical notation
            max_length: Maximum length of the generated response
        """
        prompt = (
            f"Explain in clear terms the quantum computing concept: {concept_text}\n"
            + ("Include relevant mathematical notation using LaTeX format.\n" if include_math else "")
            + "Focus on intuitive understanding while maintaining technical accuracy.\n"
        )

        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(
            inputs,
            max_length=max_length,
            num_return_sequences=1,
            temperature=0.7,
            top_k=50,
            top_p=0.95,
            do_sample=True  # Enable sampling for more natural responses
        )

        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

    def analyze_circuit(self, circuit_description: str) -> dict:
        """
        Analyze a quantum circuit and provide structured insights.

        Returns:
            dict: Contains explanation, mathematical representation, and key operations
        """
        prompt = (
            f"Analyze this quantum circuit and provide:\n"
            "1. A clear explanation of its purpose\n"
            "2. Mathematical representation of the quantum operations\n"
            "3. Key quantum operations used\n"
            "\nCircuit description: {circuit_description}"
        )

        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(
            inputs,
            max_length=400,
            num_return_sequences=1,
            temperature=0.7,
            do_sample=True
        )

        analysis = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        # Parse the response into structured format
        return {
            'explanation': analysis.split('\n')[0],
            'math_representation': analysis.split('\n')[1] if len(analysis.split('\n')) > 1 else "",
            'key_operations': analysis.split('\n')[2:] if len(analysis.split('\n')) > 2 else []
        }

    def get_concept_details(self, concept_name: str) -> dict:
        """
        Get detailed information about a quantum computing concept.

        Returns:
            dict: Contains explanation, mathematical formulation, and examples
        """
        prompt = (
            f"Provide detailed information about the quantum computing concept: {concept_name}\n"
            "Include:\n"
            "1. Basic explanation\n"
            "2. Mathematical formulation\n"
            "3. Practical examples\n"
            "4. Common applications"
        )

        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(
            inputs,
            max_length=500,
            num_return_sequences=1,
            temperature=0.7,
            do_sample=True
        )

        details = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return {
            'explanation': details.split('\n')[0] if details else "",
            'math_formulation': details.split('\n')[1] if len(details.split('\n')) > 1 else "",
            'examples': details.split('\n')[2:4] if len(details.split('\n')) > 2 else [],
            'applications': details.split('\n')[4:] if len(details.split('\n')) > 4 else []
        }

ai_explainer = AIExplainer()