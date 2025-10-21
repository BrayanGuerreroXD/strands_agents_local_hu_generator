# Script all-in-one para iniciar el sistema completo
# Inicia Ollama y la API en la misma terminal con pestañas separadas

param(
    [int]$OllamaPort = 11435,
    [int]$ApiPort = 8000
)

Write-Host "=== HU Generator - Inicio del Sistema ===" -ForegroundColor Cyan
Write-Host ""

# Verificar que el venv existe
if (-not (Test-Path ".\venv\Scripts\Activate.ps1")) {
    Write-Host "❌ Entorno virtual no encontrado" -ForegroundColor Red
    Write-Host "Ejecuta primero: py -m venv venv" -ForegroundColor Yellow
    exit 1
}

# Verificar que Ollama está instalado
$ollamaPath = Get-Command ollama -ErrorAction SilentlyContinue
if (-not $ollamaPath) {
    Write-Host "❌ Ollama no está instalado" -ForegroundColor Red
    Write-Host "Instalación: https://ollama.com/download" -ForegroundColor Yellow
    exit 1
}

Write-Host "✓ Verificaciones completadas" -ForegroundColor Green
Write-Host ""
Write-Host "Se abrirán 2 terminales:" -ForegroundColor Cyan
Write-Host "  1. Ollama (puerto $OllamaPort)" -ForegroundColor White
Write-Host "  2. API (puerto $ApiPort)" -ForegroundColor White
Write-Host ""
Write-Host "Presiona Enter para continuar..." -ForegroundColor Yellow
$null = Read-Host

# Terminal 1: Ollama
$ollamaCmd = "cd '$PWD'; .\scripts\start_ollama.ps1 -Port $OllamaPort"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $ollamaCmd

Write-Host "✓ Ollama iniciándose en nueva terminal..." -ForegroundColor Green
Write-Host "Esperando 5 segundos para que Ollama esté listo..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

# Terminal 2: API
$apiCmd = "cd '$PWD'; .\venv\Scripts\Activate.ps1; Write-Host '=== HU Generator API ===' -ForegroundColor Cyan; Write-Host ''; python scripts\start_api.py"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $apiCmd

Write-Host "✓ API iniciándose en nueva terminal..." -ForegroundColor Green
Write-Host ""
Write-Host "=== Sistema iniciado ===" -ForegroundColor Green
Write-Host ""
Write-Host "URLs disponibles:" -ForegroundColor Cyan
Write-Host "  • API: http://localhost:$ApiPort" -ForegroundColor White
Write-Host "  • Docs: http://localhost:${ApiPort}/docs" -ForegroundColor White
Write-Host "  • Ollama: http://127.0.0.1:$OllamaPort" -ForegroundColor White
Write-Host ""
Write-Host "Para detener el sistema:" -ForegroundColor Yellow
Write-Host "  • Cierra ambas terminales" -ForegroundColor White
Write-Host "  • O presiona Ctrl + C en cada una" -ForegroundColor White
Write-Host ""
Write-Host "Presiona Enter para salir de este script..." -ForegroundColor Yellow
$null = Read-Host
