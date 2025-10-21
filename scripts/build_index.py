#!/usr/bin/env python
"""Script para construir el índice vectorial a partir de los documentos .txt"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.vector_store import VectorStore

def main():
    print("=== Construcción del Índice Vectorial ===\n")
    
    vector_store = VectorStore()
    
    try:
        vector_store.build_index()
        print("\n✓ Índice construido exitosamente")
        from config.settings import VECTOR_STORE_PATH
        print(f"  Ubicación: {VECTOR_STORE_PATH}")
        print(f"  Total de chunks: {len(vector_store.chunks)}")
        
    except Exception as e:
        print(f"\n✗ Error construyendo el índice: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
