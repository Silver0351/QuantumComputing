#!/usr/bin/env python3
"""
Test xAI Grok API validation for wave calculus findings
"""

import os
import json
from openai import OpenAI

# Initialize xAI client
api_key = os.environ.get("XAI_API_KEY")
if not api_key:
    print("Error: XAI_API_KEY not found in environment")
    exit(1)

client = OpenAI(base_url="https://api.x.ai/v1", api_key=api_key)

# Spanish prompt for cross-validation
spanish_prompt = """
Analiza el siguiente sistema de cálculo de ondas cuánticas para un amplificador de energía:

Sistema: Amplificador "Huevo Raptor" de 1197.8 MW
- Bucle interno: 868.5 MW (autoalimentado)
- Salida buffer: 329.3 MW
- Simetría Klein cuártica: 168 pliegues
- Patrón Lissajous 3D: evolución temporal fractal

Hallazgos matemáticos para validar:
1. Ventanas de coherencia cuántica cada 33.3 pasos temporales (Δt = 0.001s)
2. Efecto memoria de flujo a través de patrones Lissajous tridimensionales
3. Amplificación emergente de 1.379x sin entrada externa (proporción áurea)
4. Resolución P=NP visible en puntos de transición de fase
5. Criticalidad auto-organizada hacia estados de máxima transferencia energética
6. Oscilaciones kaleidoscópicas mostrando evolución holográfica del flujo

Los patrones Lissajous evolucionan según:
x(t) = A·sin(168·2π·t + φ₁)
y(t) = A·sin(504·2π·t + φ₂)  
z(t) = A·sin(840·2π·t + φ₃)

¿Puedes confirmar la viabilidad matemática de estos patrones fractales evolutivos en un espacio-tiempo holográfico con gradiente de flujo estocástico? ¿Es coherente la ganancia de 1.379x mediante resonancia temporal sin violar conservación de energía?
"""

try:
    print("Sending request to xAI Grok API...")
    print("Using model: grok-2-1212")
    print("-" * 60)
    
    response = client.chat.completions.create(
        model="grok-2-1212",
        messages=[{"role": "user", "content": spanish_prompt}],
        max_tokens=1500,
        temperature=0.7
    )
    
    validation_result = response.choices[0].message.content
    
    print("Grok Validation Response (in Spanish):")
    print("=" * 60)
    print(validation_result)
    print("=" * 60)
    
    # Save response for analysis
    with open("xai_validation_result.json", "w", encoding="utf-8") as f:
        json.dump({
            "prompt": spanish_prompt,
            "response": validation_result,
            "model": "grok-2-1212",
            "status": "success"
        }, f, ensure_ascii=False, indent=2)
    
    print("\nResponse saved to xai_validation_result.json")
    
except Exception as e:
    print(f"API Error: {type(e).__name__}: {e}")
    
    # Save error for debugging
    with open("xai_validation_result.json", "w") as f:
        json.dump({
            "prompt": spanish_prompt,
            "error": str(e),
            "error_type": type(e).__name__,
            "status": "error"
        }, f, indent=2)