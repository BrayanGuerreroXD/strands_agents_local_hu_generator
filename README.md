# HU Generator - Agente Local para Generación de Historias de Usuario

Sistema backend local que genera Historias de Usuario estructuradas usando **Strands Agents** (agnóstico al LLM), Ollama (phi3:mini) y RAG con FAISS.

## 🚀 Quick Start

**¿Primera vez?** → [Guía de inicio rápido (5 minutos)](docs/QUICKSTART.md)

```powershell
# 1. Instalar Ollama y descargar modelo
ollama pull phi3:mini

# 2. Instalar dependencias
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\build_index.py

# 3. Iniciar sistema
.\scripts\start_system.ps1

# 4. Abrir en navegador
# http://localhost:8000/docs
```

## 🎯 Características

- **Agente agnóstico al modelo LLM** usando Strands Agents
- **RAG local** con FAISS para búsqueda semántica
- **API REST** con FastAPI
- **Procesamiento 100% local** sin servicios externos
- **Tools integrados** para búsqueda de contexto y validación

## Estructura del Proyecto

```
├── config/              # Configuración
│   ├── .env            # Variables de entorno
│   └── settings.py     # Settings centralizados
├── docs/               # Documentos .txt para contexto
├── src/                # Código fuente
│   ├── api.py         # API FastAPI
│   ├── agent.py       # Agente Strands (agnóstico al LLM)
│   └── vector_store.py # Indexador y buscador vectorial
├── scripts/            # Scripts de utilidad
│   ├── build_index.py      # Construir índice vectorial
│   ├── start_api.py        # Iniciar servidor
│   ├── test_ollama.py      # Verificar conexión Ollama
│   └── setup_ollama_wsl.py # Diagnóstico conexión WSL
├── data/               # Datos generados (índice vectorial)
├── venv/               # Entorno virtual
└── requirements.txt    # Dependencias
```

## Requisitos Previos

1. **Python 3.8+** instalado en Windows
2. **Ollama** instalado en Windows (ver sección de instalación)

## Instalación

### 1. Instalar Ollama en Windows

Descarga e instala Ollama desde [https://ollama.com/download](https://ollama.com/download)

Después de la instalación, descarga el modelo phi3:mini:
```powershell
ollama pull phi3:mini
```

**📖 Guía detallada**: Ver [docs/OLLAMA_WINDOWS.md](docs/OLLAMA_WINDOWS.md)

### 2. Activar entorno virtual

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
.\venv\Scripts\activate.bat
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🚀 Inicio Rápido

### Opción 1: Iniciar todo el sistema automáticamente (Recomendado)

```powershell
.\scripts\start_system.ps1
```

Este script:
- ✅ Inicia Ollama en puerto personalizado (11435)
- ✅ Inicia la API en puerto 8000
- ✅ Abre 2 terminales separadas
- ✅ Todo listo en segundos

### Opción 2: Inicio manual paso a paso

#### Terminal 1 - Iniciar Ollama:
```powershell
.\scripts\start_ollama.ps1
```

#### Terminal 2 - Iniciar API:
```powershell
.\venv\Scripts\Activate.ps1
python scripts\start_api.py
```

## Configuración

### Puerto personalizado de Ollama

Por defecto, Ollama usa el puerto **11435** para evitar conflictos. Para cambiarlo:

```powershell
# Iniciar en puerto diferente
.\scripts\start_ollama.ps1 -Port 11436

# Actualizar config/.env
OLLAMA_HOST=http://127.0.0.1:11436
```

### Desactivar inicio automático de Ollama

1. Abre **Administrador de tareas** (Ctrl + Shift + Esc)
2. Ve a **Inicio**
3. Desactiva "Ollama"

Ahora Ollama solo se ejecutará cuando uses los scripts del proyecto.

## Configuración de Ollama en WSL

El sistema necesita que Ollama en WSL sea accesible desde Windows. Ejecuta el script de diagnóstico:

```bash
python scripts\setup_ollama_wsl.py
```

### Opción 1: Exponer Ollama en todas las interfaces (Recomendado)

En WSL ejecuta:
```bash
export OLLAMA_HOST=0.0.0.0:11434
ollama serve
```

### Opción 2: Usar la IP de WSL

1. Obtén la IP de WSL: El script `setup_ollama_wsl.py` te la mostrará
2. Actualiza `config/.env`:
   ```
   OLLAMA_HOST=http://172.x.x.x:11434
   ```

### Opción 3: Port forwarding (PowerShell como Admin)

```powershell
netsh interface portproxy add v4tov4 listenport=11434 listenaddress=0.0.0.0 connectport=11434 connectaddress=<WSL_IP>
```

## Uso

### 1. Agregar documentos de contexto

Coloca tus archivos `.txt` en la carpeta `docs/`. Estos serán indexados y usados como contexto para generar las HU.

### 2. Construir el índice vectorial

```bash
.\venv\Scripts\Activate.ps1
python scripts\build_index.py
```

Esto procesará todos los `.txt` en `docs/` y creará el índice FAISS en `data/vector_store/`.

### 3. Iniciar el sistema

Usa el script all-in-one:
```powershell
.\scripts\start_system.ps1
```

O manualmente en 2 terminales separadas:

**Terminal 1 - Ollama**:
```powershell
.\scripts\start_ollama.ps1
```

**Terminal 2 - API**:
```powershell
.\venv\Scripts\Activate.ps1
python scripts\start_api.py
```

El servidor estará disponible en `http://localhost:8000`

### 4. Detener el sistema

- **Opción 1**: Cierra las terminales de Ollama y API
- **Opción 2**: Presiona `Ctrl + C` en cada terminal

Ollama **NO** quedará en segundo plano, se detendrá completamente.

## Endpoints

### POST /generar_hu

Genera una Historia de Usuario a partir de un topic.

**Request:**
```json
{
  "topic": "crear usuarios en el sistema"
}
```

**Response:**
```json
{
  "quien": "usuario administrador",
  "que": "poder crear usuarios",
  "para_que": "gestionar acceso al sistema",
  "criterios_aceptacion": [
    "Formulario con nombre y email",
    "Validación de email",
    "Asignar rol"
  ],
  "prioridad": "alta",
  "suposiciones": [
    "El sistema ya tiene tabla de roles"
  ],
  "hu_texto_natural": "Como administrador, quiero crear usuarios para gestionar el acceso al sistema."
}
```

### GET /health

Verifica el estado del servicio y sus componentes.

### GET /docs

Documentación interactiva de la API (Swagger UI).

## Arquitectura del Agente (Strands Agents)

El agente sigue las mejores prácticas de Strands Agents siendo **agnóstico al modelo LLM**:

### Tools disponibles:

1. **buscar_contexto**: Busca fragmentos relevantes usando RAG
2. **validar_hu**: Valida y completa la estructura de la HU

### Flujo de ejecución:

1. El agente recibe un topic
2. Usa la tool `buscar_contexto` para obtener información relevante
3. Genera la HU basándose en el contexto y las instrucciones
4. Valida el resultado con `validar_hu`
5. Retorna el JSON estructurado

### Ventajas:

- ✅ **Agnóstico al modelo**: Cambia fácilmente entre diferentes LLMs
- ✅ **Tools reutilizables**: Las herramientas funcionan con cualquier modelo
- ✅ **Separación de responsabilidades**: Lógica de negocio vs inferencia LLM
- ✅ **Fácil testing**: Puedes mockear el LLM en tests

## Ejemplo de uso con curl

```bash
curl -X POST "http://localhost:8000/generar_hu" \
  -H "Content-Type: application/json" \
  -d "{\"topic\": \"autenticación de usuarios\"}"
```

## Ejemplo de uso con Python

```python
import requests

response = requests.post(
    "http://localhost:8000/generar_hu",
    json={"topic": "gestión de permisos"}
)

hu = response.json()
print(hu)
```

## Configuración avanzada

Edita `config/.env` para ajustar:

- `OLLAMA_HOST`: URL del servidor Ollama (default: http://127.0.0.1:11435)
- `OLLAMA_MODEL`: Modelo a usar (default: phi3:mini)
- `CHUNK_SIZE`: Tamaño de chunks para indexación (default: 500)
- `TOP_K`: Número de fragmentos a recuperar (default: 4)
- `API_PORT`: Puerto del servidor (default: 8000)

### Cambiar de modelo LLM

El agente es agnóstico al modelo, puedes usar cualquier modelo de Ollama:

```powershell
# Descargar otro modelo
ollama pull llama2

# Actualizar config/.env
OLLAMA_MODEL=llama2

# Reiniciar la API
```

## Scripts disponibles

| Script | Descripción |
|--------|-------------|
| `start_system.ps1` | Inicia Ollama + API automáticamente |
| `start_ollama.ps1` | Inicia solo Ollama con puerto personalizado |
| `start_ollama.bat` | Inicia Ollama (versión CMD) |
| `start_api.py` | Inicia solo la API |
| `build_index.py` | Construye el índice vectorial |
| `test_ollama.py` | Verifica conexión con Ollama |
| `setup_ollama_wsl.py` | Diagnóstico de Ollama en WSL |

## Troubleshooting

### Error: "Ollama no está instalado"

1. Descarga Ollama: [https://ollama.com/download](https://ollama.com/download)
2. Instala y reinicia PowerShell
3. Descarga el modelo: `ollama pull phi3:mini`

### Error: "Vector store no inicializado"

Ejecuta `python scripts\build_index.py` para crear el índice.

### Error: "Address already in use"

El puerto está ocupado. Opciones:
- Usa otro puerto: `.\scripts\start_ollama.ps1 -Port 11436`
- O detén el proceso: `Get-Process -Name "ollama" | Stop-Process -Force`

### Error: "No se encontraron documentos"

Agrega archivos `.txt` en la carpeta `docs/` y vuelve a ejecutar el build del índice.

### Ollama se cierra inmediatamente

Verifica que phi3:mini esté descargado:
```powershell
ollama list
```

Si no aparece:
```powershell
ollama pull phi3:mini
```

### Ollama consume mucha RAM

El modelo phi3:mini usa aproximadamente 2-3 GB de RAM. Para usar menos memoria:
- Usa un modelo más pequeño: `ollama pull phi3:mini` (ya es el más pequeño)
- O cierra Ollama cuando no lo uses (los scripts ya lo hacen)

## Notas Importantes

- ✅ **Ollama en Windows**: Puerto personalizado (11435) para evitar conflictos
- ✅ **Ejecución manual**: Ollama NO se ejecuta en segundo plano automáticamente
- ✅ **Strands Agents**: Agente agnóstico al modelo LLM
- ✅ **Control total**: Inicias/detienes cuando lo necesites
- ✅ **100% Local**: Sin servicios externos, todo en tu máquina
- 📦 **Modelo**: phi3:mini (~2.3 GB descarga, ~2-3 GB RAM)
- 🔍 **Embeddings**: all-MiniLM-L6-v2 (ligero y eficiente)
- 🔄 **Reindexar**: Cuando agregues/modifiques documentos en `docs/`

## Estructura de la Historia de Usuario

Cada HU generada contiene:
- **quien**: El rol o usuario que necesita la funcionalidad
- **que**: La funcionalidad o acción deseada
- **para_que**: El objetivo o beneficio esperado
- **criterios_aceptacion**: Lista de criterios que deben cumplirse (2-5 items)
- **prioridad**: alta, media o baja (default: media)
- **suposiciones**: Lista de suposiciones o precondiciones
- **hu_texto_natural**: Redacción en formato natural de la HU

## Referencias

- [Strands Agents Documentation](https://strandsagents.com/latest)
- [Ollama Documentation](https://ollama.com/docs)
- [FAISS Documentation](https://faiss.ai/)
