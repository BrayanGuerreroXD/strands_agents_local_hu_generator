#!/usr/bin/env python
"""Script para iniciar el servidor API"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent.parent))

import uvicorn
from config.settings import API_HOST, API_PORT

def main():
    print("=== Iniciando HU Generator API ===\n")
    print(f"Host: {API_HOST}")
    print(f"Port: {API_PORT}")
    print(f"Docs: http://{API_HOST if API_HOST != '0.0.0.0' else 'localhost'}:{API_PORT}/docs\n")
    
    uvicorn.run(
        "src.api:app",
        host=API_HOST,
        port=API_PORT,
        reload=True
    )

if __name__ == "__main__":
    main()
