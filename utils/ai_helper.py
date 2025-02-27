import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

class AIExplainer:
    def __init__(self):
        self.model_name = "gpt2"  # Using GPT-2 as a base model
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
        
    def explain_concept(self, concept_text: str, max_length: int = 150) -> str:
        """Generate an AI-powered explanation for a quantum computing concept."""
        prompt = f"Explain in simple terms the quantum computing concept: {concept_text}\n"
        
        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(
            inputs,
            max_length=max_length,
            num_return_sequences=1,
            temperature=0.7,
            top_k=50,
            top_p=0.95
        )
        
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    def analyze_circuit(self, circuit_description: str) -> str:
        """Analyze a quantum circuit and provide insights."""
        prompt = f"Analyze this quantum circuit and explain its purpose: {circuit_description}\n"
        
        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(
            inputs,
            max_length=200,
            num_return_sequences=1,
            temperature=0.7
        )
        
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

ai_explainer = AIExplainer()
