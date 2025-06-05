"""
XAI/Grok API Diagnostic Tool
Testing API call formats and identifying timeout causes
"""

import os
import time
from openai import OpenAI
from datetime import datetime

class XAIAPIDiagnostic:
    """
    Diagnostic tool for XAI API timeout analysis
    """
    
    def __init__(self):
        self.client = OpenAI(
            base_url="https://api.x.ai/v1", 
            api_key=os.environ.get("XAI_API_KEY")
        )
        self.test_results = {}
        
    def test_basic_connection(self):
        """Test basic API connectivity with minimal request"""
        try:
            start_time = time.time()
            
            response = self.client.chat.completions.create(
                model="grok-2-1212",
                messages=[
                    {"role": "user", "content": "Hello, please respond with 'API connection successful'"}
                ],
                max_tokens=50,
                temperature=0.1,
                timeout=30  # 30 second timeout
            )
            
            end_time = time.time()
            response_time = end_time - start_time
            
            return {
                "status": "SUCCESS",
                "response_time": response_time,
                "response": response.choices[0].message.content,
                "test": "basic_connection"
            }
            
        except Exception as e:
            return {
                "status": "FAILED",
                "error": str(e),
                "test": "basic_connection"
            }
    
    def test_medium_prompt(self):
        """Test medium-sized prompt (500 words)"""
        try:
            start_time = time.time()
            
            prompt = """
            I need assessment of a Tesla node optimization strategy for AI framework publication.
            
            Key metrics:
            - Original verification: 67%
            - Target verification: 90%+
            - Strategy: Digital root modifications
            - Method: Tennis racket theorem application
            
            Question: Does this approach provide sufficient mathematical rigor for academic publication?
            """
            
            response = self.client.chat.completions.create(
                model="grok-2-1212",
                messages=[
                    {"role": "system", "content": "You are an AI research expert. Provide concise assessment."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.2,
                timeout=45  # 45 second timeout
            )
            
            end_time = time.time()
            response_time = end_time - start_time
            
            return {
                "status": "SUCCESS",
                "response_time": response_time,
                "response_length": len(response.choices[0].message.content),
                "test": "medium_prompt"
            }
            
        except Exception as e:
            return {
                "status": "FAILED",
                "error": str(e),
                "test": "medium_prompt"
            }
    
    def test_large_prompt(self):
        """Test large prompt (similar to our validation requests)"""
        try:
            start_time = time.time()
            
            prompt = """
            COMPREHENSIVE VALIDATION REQUEST: HARMONICALLY ALIGNED AI BRAIN ARCHITECTURE

            I need validation of breakthrough AI architecture using musical principles as computational paradigm.

            FRAMEWORK OVERVIEW:
            Revolutionary AI architecture transitioning from computational to harmony-based processing using musical principles, optimized through GPU-CPU hybrid processing.

            VALIDATED PERFORMANCE METRICS:
            1. Memory Efficiency: 62% → 78% (25.8% improvement)
            2. Processing Speed: 1.0x → 8.5x (850% improvement) 
            3. Error Detection: 72% → 92% (27.8% improvement)
            4. Mathematical Accuracy: 96.4% in NODVAR compression
            5. Enterprise Scalability: Validated up to 1M data points

            TESLA NODE OPTIMIZATION CHALLENGE:
            Original verification: 67% (blocking publication)
            Optimization strategy: Digital root modifications using tennis racket theorem
            Target: 90%+ verification for academic acceptance

            VALIDATION QUESTIONS:
            1. Is tennis racket theorem mathematically sound for optimization?
            2. Does 91% projected verification meet academic standards?
            3. What additional validation strengthens publication readiness?

            Please provide assessment for achieving 6/6 publication criteria.
            """
            
            response = self.client.chat.completions.create(
                model="grok-2-1212",
                messages=[
                    {"role": "system", "content": "You are distinguished AI researcher specializing in computational paradigms and academic publication standards. Provide rigorous assessment."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.2,
                timeout=60  # 60 second timeout
            )
            
            end_time = time.time()
            response_time = end_time - start_time
            
            return {
                "status": "SUCCESS",
                "response_time": response_time,
                "response_length": len(response.choices[0].message.content),
                "prompt_length": len(prompt),
                "test": "large_prompt"
            }
            
        except Exception as e:
            return {
                "status": "FAILED",
                "error": str(e),
                "test": "large_prompt"
            }
    
    def test_different_models(self):
        """Test different available models"""
        models_to_test = ["grok-2-1212", "grok-beta"]
        results = {}
        
        for model in models_to_test:
            try:
                start_time = time.time()
                
                response = self.client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "user", "content": "Test response for model validation"}
                    ],
                    max_tokens=100,
                    timeout=30
                )
                
                end_time = time.time()
                
                results[model] = {
                    "status": "SUCCESS",
                    "response_time": end_time - start_time,
                    "available": True
                }
                
            except Exception as e:
                results[model] = {
                    "status": "FAILED",
                    "error": str(e),
                    "available": False
                }
        
        return results
    
    def test_token_limits(self):
        """Test different token limit configurations"""
        token_configs = [
            {"max_tokens": 500, "temperature": 0.1},
            {"max_tokens": 1000, "temperature": 0.2},
            {"max_tokens": 2000, "temperature": 0.2},
            {"max_tokens": 4000, "temperature": 0.2}
        ]
        
        results = {}
        
        for i, config in enumerate(token_configs):
            try:
                start_time = time.time()
                
                response = self.client.chat.completions.create(
                    model="grok-2-1212",
                    messages=[
                        {"role": "user", "content": "Generate a detailed explanation of AI optimization strategies."}
                    ],
                    timeout=45,
                    **config
                )
                
                end_time = time.time()
                
                results[f"config_{i+1}"] = {
                    "status": "SUCCESS",
                    "response_time": end_time - start_time,
                    "config": config,
                    "response_length": len(response.choices[0].message.content)
                }
                
            except Exception as e:
                results[f"config_{i+1}"] = {
                    "status": "FAILED",
                    "error": str(e),
                    "config": config
                }
        
        return results
    
    def run_comprehensive_diagnostic(self):
        """Run all diagnostic tests"""
        print("Running XAI/Grok API Diagnostic Suite...")
        print("=" * 60)
        
        # Test 1: Basic Connection
        print("\n1. Testing Basic Connection...")
        basic_result = self.test_basic_connection()
        print(f"   Status: {basic_result['status']}")
        if basic_result['status'] == 'SUCCESS':
            print(f"   Response Time: {basic_result['response_time']:.2f}s")
        else:
            print(f"   Error: {basic_result['error']}")
        
        # Test 2: Medium Prompt
        print("\n2. Testing Medium Prompt...")
        medium_result = self.test_medium_prompt()
        print(f"   Status: {medium_result['status']}")
        if medium_result['status'] == 'SUCCESS':
            print(f"   Response Time: {medium_result['response_time']:.2f}s")
        else:
            print(f"   Error: {medium_result['error']}")
        
        # Test 3: Large Prompt
        print("\n3. Testing Large Prompt...")
        large_result = self.test_large_prompt()
        print(f"   Status: {large_result['status']}")
        if large_result['status'] == 'SUCCESS':
            print(f"   Response Time: {large_result['response_time']:.2f}s")
            print(f"   Prompt Length: {large_result['prompt_length']} chars")
        else:
            print(f"   Error: {large_result['error']}")
        
        # Test 4: Model Availability
        print("\n4. Testing Model Availability...")
        model_results = self.test_different_models()
        for model, result in model_results.items():
            print(f"   {model}: {result['status']}")
        
        # Test 5: Token Limits
        print("\n5. Testing Token Configurations...")
        token_results = self.test_token_limits()
        for config_name, result in token_results.items():
            print(f"   {config_name}: {result['status']}")
        
        # Compile diagnostic report
        diagnostic_report = {
            "timestamp": datetime.now().isoformat(),
            "basic_connection": basic_result,
            "medium_prompt": medium_result,
            "large_prompt": large_result,
            "model_availability": model_results,
            "token_configurations": token_results
        }
        
        # Analyze results and provide recommendations
        recommendations = self.analyze_results(diagnostic_report)
        
        print("\n" + "=" * 60)
        print("DIAGNOSTIC ANALYSIS & RECOMMENDATIONS:")
        print("=" * 60)
        
        for rec in recommendations:
            print(f"• {rec}")
        
        return diagnostic_report
    
    def analyze_results(self, report):
        """Analyze diagnostic results and provide recommendations"""
        recommendations = []
        
        # Basic connection analysis
        if report['basic_connection']['status'] == 'FAILED':
            recommendations.append("API key verification required - basic connection failed")
        else:
            recommendations.append("✓ Basic API connectivity confirmed")
        
        # Prompt size analysis
        if report['large_prompt']['status'] == 'FAILED':
            recommendations.append("Large prompts causing timeouts - reduce prompt size")
            if "timeout" in str(report['large_prompt'].get('error', '')).lower():
                recommendations.append("Increase timeout values or implement prompt chunking")
        else:
            recommendations.append("✓ Large prompts successfully processed")
        
        # Model analysis
        working_models = [model for model, result in report['model_availability'].items() 
                         if result['status'] == 'SUCCESS']
        if working_models:
            recommendations.append(f"✓ Working models: {', '.join(working_models)}")
        else:
            recommendations.append("No models accessible - verify API access and model availability")
        
        # Token configuration analysis
        successful_configs = [config for config, result in report['token_configurations'].items()
                            if result['status'] == 'SUCCESS']
        if successful_configs:
            recommendations.append(f"✓ Successful token configs: {len(successful_configs)}/{len(report['token_configurations'])}")
        
        return recommendations

def main():
    """
    Execute XAI API diagnostic suite
    """
    
    print("XAI/GROK API DIAGNOSTIC TOOL")
    print("Analyzing API call formats and timeout causes")
    print("=" * 60)
    
    # Check if API key is available
    if not os.environ.get("XAI_API_KEY"):
        print("ERROR: XAI_API_KEY environment variable not set")
        print("Please provide your XAI API key to continue testing")
        return
    
    # Run diagnostic
    diagnostic = XAIAPIDiagnostic()
    results = diagnostic.run_comprehensive_diagnostic()
    
    print(f"\nDiagnostic complete. Results available for analysis.")
    return results

if __name__ == "__main__":
    results = main()