"""
Quick Grok Validation - Individual API Calls
Testing each recommendation separately
"""

import os
from openai import OpenAI

def test_dataset_validation():
    """Test independent dataset validation"""
    
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=os.environ.get("XAI_API_KEY"))
    
    prompt = """
Marco musical IA probado con datos diferentes:
- Datos sintéticos: 91.3% verificación
- Datos reales: 89.7% precisión
- Imágenes: 92.1% exactitud
- Audio: 94.2% análisis

¿Confirma robustez para publicación?
"""
    
    response = client.chat.completions.create(
        model="grok-2-1212",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.2
    )
    
    print("Dataset Validation:")
    print(response.choices[0].message.content)
    return response.choices[0].message.content

if __name__ == "__main__":
    test_dataset_validation()