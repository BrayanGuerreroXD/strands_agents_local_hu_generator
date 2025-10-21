@echo off
REM Script para iniciar Ollama en Windows (CMD)
REM Uso: scripts\start_ollama.bat [puerto]

setlocal

set PORT=%1
if "%PORT%"=="" set PORT=11435

echo === Iniciando Ollama en Windows ===
echo.

REM Verificar si Ollama está instalado
where ollama >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Ollama no esta instalado o no esta en el PATH
    echo.
    echo Instalacion:
    echo 1. Descarga Ollama desde: https://ollama.com/download
    echo 2. Ejecuta el instalador
    echo 3. Reinicia CMD
    echo 4. Descarga el modelo: ollama pull phi3:mini
    exit /b 1
)

echo [OK] Ollama encontrado
echo.

REM Detener instancias previas
echo Deteniendo instancias previas de Ollama...
taskkill /F /IM ollama.exe >nul 2>&1
timeout /t 2 /nobreak >nul

REM Configurar puerto
set OLLAMA_HOST=127.0.0.1:%PORT%

echo === Configuracion ===
echo Puerto: %PORT%
echo Host: http://127.0.0.1:%PORT%
echo.
echo === Instrucciones ===
echo 1. Ollama se ejecutara en esta terminal
echo 2. Deja esta terminal abierta mientras uses el sistema
echo 3. Para detener Ollama: presiona Ctrl + C
echo.
echo Actualiza config/.env con:
echo OLLAMA_HOST=http://127.0.0.1:%PORT%
echo.
echo === Iniciando Ollama ===
echo Presiona Ctrl + C para detener
echo.

REM Iniciar Ollama
ollama serve
