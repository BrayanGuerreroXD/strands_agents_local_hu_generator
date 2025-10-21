# 🚀 Quick Start - HU Generator

Guía rápida para empezar en menos de 5 minutos.

## ✅ Pre-requisitos

- ✅ Python 3.8+ instalado
- ✅ PowerShell (viene con Windows)

## 📦 Instalación (Una sola vez)

### 1. Instalar Ollama

```powershell
# 1. Descarga Ollama
# Ve a: https://ollama.com/download
# Ejecuta el instalador

# 2. Reinicia PowerShell y descarga el modelo
ollama pull phi3:mini
```

### 2. Configurar el proyecto

El entorno virtual ya está creado, solo instala las dependencias:

```powershell
# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Instalar dependencias (esto puede tardar unos minutos)
pip install -r requirements.txt

# Construir el índice vectorial
python scripts\build_index.py
```

¡Listo! Ya está todo instalado.

## 🎮 Uso diario

Cada vez que quieras usar el sistema:

### Opción A: Inicio automático (Recomendado)

```powershell
.\scripts\start_system.ps1
```

Esto abre 2 ventanas:
- **Ventana 1**: Ollama corriendo
- **Ventana 2**: API lista en http://localhost:8000

### Opción B: Inicio manual

**Terminal 1**:
```powershell
.\scripts\start_ollama.ps1
```

**Terminal 2**:
```powershell
.\venv\Scripts\Activate.ps1
python scripts\start_api.py
```

## 🧪 Probar que funciona

### Desde el navegador:

1. Abre: http://localhost:8000/docs
2. Expande "POST /generar_hu"
3. Click en "Try it out"
4. En el body escribe:
   ```json
   {
     "topic": "autenticación de usuarios"
   }
   ```
5. Click en "Execute"
6. ¡Verás tu Historia de Usuario generada!

### Desde PowerShell:

```powershell
# Probar conexión con Ollama
.\venv\Scripts\Activate.ps1
python scripts\test_ollama.py

# Generar una HU
$body = @{
    topic = "gestión de usuarios"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/generar_hu" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

### Desde Python:

```python
import requests

response = requests.post(
    "http://localhost:8000/generar_hu",
    json={"topic": "crear usuarios en el sistema"}
)

hu = response.json()
print(hu)
```

## 🛑 Detener el sistema

- **Método 1**: Cierra las ventanas de Ollama y API
- **Método 2**: En cada ventana presiona `Ctrl + C`

El sistema se detendrá completamente, sin procesos en segundo plano.

## 📁 Agregar tus propios documentos

1. Crea archivos `.txt` en la carpeta `docs/`
2. Escribe la documentación de tu proyecto
3. Reconstruye el índice:
   ```powershell
   .\venv\Scripts\Activate.ps1
   python scripts\build_index.py
   ```
4. Reinicia la API

Ahora el agente usará tu documentación para generar HUs contextualizadas.

## 🎯 Ejemplo completo

```powershell
# 1. Iniciar sistema
.\scripts\start_system.ps1

# 2. Esperar que todo inicie (~10 segundos)

# 3. En otra terminal PowerShell:
.\venv\Scripts\Activate.ps1

# 4. Generar HU
$topic = @{topic = "autenticación con JWT"} | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8000/generar_hu" `
    -Method Post -ContentType "application/json" -Body $topic | 
    ConvertTo-Json -Depth 10

# 5. Detener: Cierra las ventanas de Ollama y API
```

## 💡 Tips

### Cambiar puerto de Ollama:
```powershell
.\scripts\start_ollama.ps1 -Port 12000
# Actualiza config/.env: OLLAMA_HOST=http://127.0.0.1:12000
```

### Ver modelos disponibles:
```powershell
ollama list
```

### Descargar otro modelo:
```powershell
ollama pull llama2
# Actualiza config/.env: OLLAMA_MODEL=llama2
```

### Ver logs de la API:
Los logs aparecen en la terminal donde corriste `start_api.py`

### Health check:
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/health"
```

## 🆘 Problemas comunes

### "Ollama not found"
→ Instala Ollama y reinicia PowerShell

### "Address already in use"
→ Usa otro puerto: `.\scripts\start_ollama.ps1 -Port 11436`

### "Vector store no inicializado"
→ Ejecuta: `python scripts\build_index.py`

### "Connection refused"
→ Verifica que Ollama esté corriendo en otra terminal

### Ollama consume mucha RAM
→ Es normal, phi3:mini usa ~2-3 GB. Ciérralo cuando no lo uses.

## 📖 Más información

- [README.md](../README.md) - Documentación completa
- [OLLAMA_WINDOWS.md](OLLAMA_WINDOWS.md) - Guía detallada de Ollama
- [Strands Agents Docs](https://strandsagents.com/latest) - Documentación oficial

## 🎉 ¡Todo listo!

Ahora puedes generar Historias de Usuario automáticamente con contexto de tus documentos.

**¿Siguiente paso?** Agrega tus propios documentos en `docs/` y genera HUs personalizadas para tu proyecto.
