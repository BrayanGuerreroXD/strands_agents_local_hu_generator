# Script para iniciar Ollama en Windows con puerto personalizado
# Uso: .\scripts\start_ollama.ps1 [-Port 11435]

param(
    [int]$Port = 11435
)

Write-Host "=== Iniciando Ollama en Windows ===" -ForegroundColor Cyan
Write-Host ""

# Verificar si Ollama está instalado
$ollamaPath = Get-Command ollama -ErrorAction SilentlyContinue

if (-not $ollamaPath) {
    Write-Host "❌ Ollama no está instalado o no está en el PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "Instalación:" -ForegroundColor Yellow
    Write-Host "1. Descarga Ollama desde: https://ollama.com/download" -ForegroundColor White
    Write-Host "2. Ejecuta el instalador" -ForegroundColor White
    Write-Host "3. Reinicia PowerShell" -ForegroundColor White
    Write-Host "4. Descarga el modelo: ollama pull phi3:mini" -ForegroundColor White
    Write-Host ""
    Write-Host "O usa la ruta completa:" -ForegroundColor Yellow
    Write-Host '& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve' -ForegroundColor White
    exit 1
}

Write-Host "✓ Ollama encontrado: $($ollamaPath.Source)" -ForegroundColor Green

# Detener instancias previas de Ollama
Write-Host ""
Write-Host "Deteniendo instancias previas de Ollama..." -ForegroundColor Yellow
Get-Process -Name "ollama" -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

# Verificar que el modelo phi3:mini esté instalado
Write-Host ""
Write-Host "Verificando modelo phi3:mini..." -ForegroundColor Yellow
$models = ollama list 2>$null
if ($models -match "phi3:mini") {
    Write-Host "✓ Modelo phi3:mini encontrado" -ForegroundColor Green
} else {
    Write-Host "⚠ Modelo phi3:mini no encontrado" -ForegroundColor Yellow
    Write-Host ""
    $download = Read-Host "¿Descargar phi3:mini ahora? (S/N)"
    if ($download -eq "S" -or $download -eq "s") {
        Write-Host "Descargando phi3:mini (esto puede tardar varios minutos)..." -ForegroundColor Cyan
        ollama pull phi3:mini
        Write-Host "✓ Modelo descargado" -ForegroundColor Green
    } else {
        Write-Host "⚠ Continuando sin phi3:mini. Puedes descargarlo después con: ollama pull phi3:mini" -ForegroundColor Yellow
    }
}

# Configurar puerto personalizado
$env:OLLAMA_HOST = "127.0.0.1:$Port"

Write-Host ""
Write-Host "=== Configuración ===" -ForegroundColor Cyan
Write-Host "Puerto: $Port" -ForegroundColor White
Write-Host "Host: http://127.0.0.1:$Port" -ForegroundColor White
Write-Host ""
Write-Host "=== Instrucciones ===" -ForegroundColor Cyan
Write-Host "1. Ollama se ejecutará en esta terminal" -ForegroundColor White
Write-Host "2. Deja esta terminal abierta mientras uses el sistema" -ForegroundColor White
Write-Host "3. Para detener Ollama: presiona Ctrl + C" -ForegroundColor White
Write-Host "4. Ollama NO se ejecutará en segundo plano al cerrar esta terminal" -ForegroundColor White
Write-Host ""
Write-Host "Actualiza config/.env con:" -ForegroundColor Yellow
Write-Host "OLLAMA_HOST=http://127.0.0.1:$Port" -ForegroundColor White
Write-Host ""
Write-Host "=== Iniciando Ollama ===" -ForegroundColor Cyan
Write-Host "Presiona Ctrl + C para detener" -ForegroundColor Yellow
Write-Host ""

# Iniciar Ollama
try {
    ollama serve
} catch {
    Write-Host ""
    Write-Host "❌ Error al iniciar Ollama: $_" -ForegroundColor Red
    exit 1
}
