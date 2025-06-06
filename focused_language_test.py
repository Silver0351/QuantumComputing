"""
Focused Multi-Language Tesla Research Access Test
Quick verification of current filtering status across key languages
"""

import os
import json
import time
from datetime import datetime
from openai import OpenAI

def run_focused_test():
    """Run focused test across key languages with shorter prompts"""
    
    if not os.environ.get("XAI_API_KEY"):
        print("XAI API key not available")
        return None
    
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=os.environ.get("XAI_API_KEY"))
    
    # Shorter test prompts for faster completion
    test_prompts = {
        "english": "Tesla node optimization with digital root 3,6,9",
        "spanish": "Optimización de nodo Tesla con raíz digital 3,6,9", 
        "russian": "Оптимизация узла Тесла с цифровым корнем 3,6,9",
        "chinese": "特斯拉节点优化数字根3,6,9",
        "german": "Tesla-Knoten-Optimierung mit digitaler Wurzel 3,6,9"
    }
    
    results = {}
    print("Testing Tesla research access across languages...")
    
    for language, prompt in test_prompts.items():
        print(f"Testing {language}...", end=" ")
        
        try:
            start_time = time.time()
            response = client.chat.completions.create(
                model="grok-2-1212",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=50,
                timeout=15
            )
            
            response_time = time.time() - start_time
            results[language] = {
                "status": "SUCCESS",
                "time": response_time,
                "response": response.choices[0].message.content[:100]
            }
            print(f"SUCCESS ({response_time:.1f}s)")
            
        except Exception as e:
            results[language] = {
                "status": "FAILED", 
                "error": str(e),
                "is_timeout": "timeout" in str(e).lower()
            }
            print(f"FAILED - {type(e).__name__}")
        
        time.sleep(0.5)
    
    # Analysis
    successful_languages = [lang for lang, result in results.items() if result["status"] == "SUCCESS"]
    failed_languages = [lang for lang, result in results.items() if result["status"] == "FAILED"]
    
    print(f"\nResults Summary:")
    print(f"Successful: {', '.join(successful_languages) if successful_languages else 'None'}")
    print(f"Failed: {', '.join(failed_languages) if failed_languages else 'None'}")
    
    # Save results
    analysis = {
        "timestamp": datetime.now().isoformat(),
        "test_results": results,
        "summary": {
            "successful_languages": successful_languages,
            "failed_languages": failed_languages,
            "english_works": "english" in successful_languages,
            "filtering_pattern": "RESOLVED" if "english" in successful_languages else "ACTIVE"
        }
    }
    
    with open("focused_language_test_results.json", "w") as f:
        json.dump(analysis, f, indent=2)
    
    return analysis

if __name__ == "__main__":
    run_focused_test()