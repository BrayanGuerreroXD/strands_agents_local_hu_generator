# Instalación y Configuración de Ollama en Windows

Este documento explica cómo instalar y configurar Ollama en Windows con puerto personalizado y ejecución manual.

## 📥 Instalación de Ollama en Windows

### 1. Descargar Ollama

Visita [https://ollama.com/download](https://ollama.com/download) y descarga la versión para Windows.

### 2. Instalar Ollama

Ejecuta el instalador descargado. Por defecto se instalará en:
```
C:\Users\<TuUsuario>\AppData\Local\Programs\Ollama
```

### 3. Descargar el modelo phi3:mini

Abre PowerShell y ejecuta:
```powershell
ollama pull phi3:mini
```

Esto descargará el modelo (aproximadamente 2.3 GB).

## ⚙️ Configuración con Puerto Personalizado

Por defecto, Ollama se ejecuta en el puerto 11434. Para usar un puerto personalizado y evitar que se ejecute automáticamente:

### Opción 1: Usar scripts del proyecto (Recomendado)

El proyecto incluye scripts para iniciar Ollama con configuración personalizada:

```powershell
# Iniciar Ollama en puerto 11435
.\scripts\start_ollama.ps1

# O especificar puerto
.\scripts\start_ollama.ps1 -Port 11435
```

### Opción 2: Configuración manual

#### Desactivar inicio automático:

1. Abre el **Administrador de tareas** (Ctrl + Shift + Esc)
2. Ve a la pestaña **Inicio**
3. Busca "Ollama" y desactívalo

#### Iniciar Ollama manualmente con puerto personalizado:

```powershell
# Detener servicio si está corriendo
Stop-Process -Name "ollama" -Force -ErrorAction SilentlyContinue

# Configurar puerto personalizado (ejemplo: 11435)
$env:OLLAMA_HOST = "127.0.0.1:11435"

# Iniciar Ollama
ollama serve
```

## 🔧 Configurar el proyecto

Actualiza el archivo `config/.env` con el puerto configurado:

```env
# Ollama en Windows con puerto personalizado
OLLAMA_HOST=http://127.0.0.1:11435
OLLAMA_MODEL=phi3:mini
```

## ✅ Verificar instalación

1. **Iniciar Ollama**:
   ```powershell
   .\scripts\start_ollama.ps1
   ```

2. **En otra terminal, verificar conexión**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   python scripts\test_ollama.py
   ```

3. **Si funciona correctamente, verás**:
   ```
   ✓ Conexión exitosa con Ollama usando Strands Agents
   ```

## 🚀 Flujo de trabajo diario

### Iniciar el sistema:

1. **Terminal 1 - Ollama**:
   ```powershell
   .\scripts\start_ollama.ps1
   ```
   Deja esta terminal abierta mientras uses el sistema.

2. **Terminal 2 - API**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   python scripts\start_api.py
   ```

### Detener el sistema:

1. En la terminal de la API: `Ctrl + C`
2. En la terminal de Ollama: `Ctrl + C`
3. Ollama se detendrá completamente (no quedará en segundo plano)

## 📊 Ventajas de esta configuración

✅ **Control total**: Inicias/detienes Ollama cuando lo necesites
✅ **Sin servicios en segundo plano**: No consume recursos cuando no lo usas
✅ **Puerto personalizado**: Evita conflictos con otras aplicaciones
✅ **Fácil de usar**: Scripts automatizados para iniciar todo
✅ **Local y privado**: Todo se ejecuta en tu máquina

## 🔍 Troubleshooting

### Error: "ollama command not found"

Ollama no está en el PATH. Opciones:

1. Reinicia PowerShell después de instalar
2. O usa la ruta completa:
   ```powershell
   & "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve
   ```

### Error: "Address already in use"

El puerto ya está ocupado. Opciones:

1. Usa otro puerto: `.\scripts\start_ollama.ps1 -Port 11436`
2. O detén el proceso que usa ese puerto:
   ```powershell
   Get-Process -Name "ollama" | Stop-Process -Force
   ```

### Ollama se cierra inmediatamente

Verifica que el modelo esté descargado:
```powershell
ollama list
```

Si no aparece phi3:mini:
```powershell
ollama pull phi3:mini
```

## 📝 Modelos disponibles

Lista de modelos instalados:
```powershell
ollama list
```

Descargar otros modelos:
```powershell
ollama pull llama2
ollama pull mistral
ollama pull codellama
```

Ver modelos disponibles: [https://ollama.com/library](https://ollama.com/library)

## 🔄 Cambiar de modelo

Para usar otro modelo en el proyecto:

1. Descarga el modelo:
   ```powershell
   ollama pull llama2
   ```

2. Actualiza `config/.env`:
   ```env
   OLLAMA_MODEL=llama2
   ```

3. Reinicia la API

El agente es agnóstico al modelo, así que funcionará con cualquier modelo compatible con Ollama!
