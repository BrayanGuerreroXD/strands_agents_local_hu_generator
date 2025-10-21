#!/usr/bin/env python
"""Script de prueba para verificar la conexión con Ollama"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config.settings import OLLAMA_HOST, OLLAMA_MODEL

def main():
    print("=== Test de Conexión con Ollama ===\n")
    print(f"Host: {OLLAMA_HOST}")
    print(f"Modelo: {OLLAMA_MODEL}\n")
    
    try:
        # Importar Strands para usar el modelo
        from strands import Agent
        
        # Crear agente de prueba
        test_agent = Agent(
            name="Test Agent",
            model=f"ollama/{OLLAMA_MODEL}",
            instructions="Eres un asistente de prueba. Responde brevemente."
        )
        
        print("Probando conexión con Ollama...")
        response = test_agent.run("Di 'hola' en una palabra")
        
        print(f"Respuesta: {response}")
        print("\n✓ Conexión exitosa con Ollama usando Strands Agents")
        
    except Exception as e:
        print(f"\n✗ Error conectando con Ollama: {e}")
        print("\nVerifica que:")
        print("  1. Ollama esté corriendo en WSL: ollama serve")
        print("  2. El puerto esté accesible desde Windows")
        print("  3. El modelo phi3:mini esté instalado: ollama list")
        print("\nEjecuta: python scripts\\setup_ollama_wsl.py para diagnóstico")
        sys.exit(1)

if __name__ == "__main__":
    main()
