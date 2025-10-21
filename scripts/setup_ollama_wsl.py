#!/usr/bin/env python
"""Script para configurar la conexión con Ollama en WSL"""

import sys
from pathlib import Path
import subprocess

sys.path.insert(0, str(Path(__file__).parent.parent))

def get_wsl_ip():
    """Obtiene la IP de WSL"""
    try:
        result = subprocess.run(
            ['wsl', 'hostname', '-I'],
            capture_output=True,
            text=True,
            check=True
        )
        ip = result.stdout.strip().split()[0]
        return ip
    except Exception as e:
        print(f"Error obteniendo IP de WSL: {e}")
        return None

def test_ollama_connection(host):
    """Prueba la conexión con Ollama"""
    try:
        from ollama import Client
        client = Client(host=host)
        models = client.list()
        return True, models
    except Exception as e:
        return False, str(e)

def main():
    print("=== Configuración de Ollama en WSL ===\n")
    
    # Método 1: localhost
    print("1. Probando conexión vía localhost...")
    success, result = test_ollama_connection("http://localhost:11434")
    if success:
        print("✓ Ollama accesible en http://localhost:11434")
        print(f"  Modelos disponibles: {[m['name'] for m in result.get('models', [])]}")
        return
    else:
        print(f"✗ No accesible vía localhost: {result}")
    
    # Método 2: IP de WSL
    print("\n2. Obteniendo IP de WSL...")
    wsl_ip = get_wsl_ip()
    if wsl_ip:
        print(f"   IP de WSL: {wsl_ip}")
        host = f"http://{wsl_ip}:11434"
        print(f"   Probando conexión vía {host}...")
        success, result = test_ollama_connection(host)
        if success:
            print(f"✓ Ollama accesible en {host}")
            print(f"  Modelos disponibles: {[m['name'] for m in result.get('models', [])]}")
            print(f"\n  Actualiza config/.env con:")
            print(f"  OLLAMA_HOST={host}")
            return
        else:
            print(f"✗ No accesible vía IP de WSL: {result}")
    
    # Instrucciones
    print("\n" + "="*60)
    print("❌ No se pudo conectar con Ollama")
    print("="*60)
    print("\nPara exponer Ollama desde WSL a Windows:")
    print("\nOpción 1: Configurar Ollama en WSL para escuchar en todas las interfaces")
    print("  En WSL ejecuta:")
    print("    export OLLAMA_HOST=0.0.0.0:11434")
    print("    ollama serve")
    print("\nOpción 2: Port forwarding con netsh (en PowerShell como Admin)")
    print("  netsh interface portproxy add v4tov4 listenport=11434 listenaddress=0.0.0.0 connectport=11434 connectaddress=<WSL_IP>")
    print("\nOpción 3: Usar la IP de WSL directamente")
    if wsl_ip:
        print(f"  Actualiza config/.env con: OLLAMA_HOST=http://{wsl_ip}:11434")
    print("\nLuego verifica con: python scripts\\test_ollama.py")

if __name__ == "__main__":
    main()
