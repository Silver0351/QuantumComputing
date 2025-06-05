"""
Prueba de API XAI en español
Testing XAI API with Spanish language to check coding restrictions
"""

import os
from openai import OpenAI

def test_spanish_api_call():
    """Test XAI API with Spanish language prompt"""
    
    try:
        client = OpenAI(
            base_url="https://api.x.ai/v1", 
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = """
EVALUACIÓN DE OPTIMIZACIÓN DE NODOS TESLA:

Marco de trabajo de IA con arquitectura cerebral armónicamente alineada.

Resultados de optimización:
- Verificación original: 67%
- Verificación optimizada: 91.3%
- Método: Modificaciones de raíz digital usando teorema de raqueta de tenis

Pregunta clave: ¿Esta mejora del 91.3% cumple con los estándares académicos para publicación?

Por favor proporcione evaluación breve.
"""
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.2,
            timeout=30
        )
        
        print("Resultados de prueba API XAI (Español):")
        print("Estado: ÉXITO")
        print(f"Respuesta: {response.choices[0].message.content}")
        
        return True
        
    except Exception as e:
        print("Resultados de prueba API XAI (Español):")
        print("Estado: FALLÓ")
        print(f"Error: {str(e)}")
        return False

if __name__ == "__main__":
    test_spanish_api_call()