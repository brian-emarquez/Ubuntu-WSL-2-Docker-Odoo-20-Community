# Agrega el comando "actualizar" al perfil de PowerShell.
# Ejecutar una sola vez:  powershell -ExecutionPolicy Bypass -File .\instalar-comando.ps1

$script = "\\wsl.localhost\Ubuntu\home\brian\odoo20\actualizar.ps1"
$bloque = @"

# >>> odoo20: comando actualizar >>>
function actualizar { & powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$script" @args }
# <<< odoo20: comando actualizar <<<
"@

if (-not (Test-Path $PROFILE)) { New-Item -ItemType File -Path $PROFILE -Force | Out-Null }

if (Select-String -Path $PROFILE -Pattern "odoo20: comando actualizar" -Quiet) {
    Write-Host "El comando 'actualizar' ya estaba instalado en $PROFILE"
} else {
    Add-Content -Path $PROFILE -Value $bloque
    Write-Host "Comando 'actualizar' agregado a $PROFILE"
}

if ((Get-ExecutionPolicy -Scope CurrentUser) -in @("Undefined", "Restricted")) {
    Set-ExecutionPolicy -Scope CurrentUser RemoteSigned -Force -ErrorAction SilentlyContinue
    Write-Host "ExecutionPolicy de CurrentUser cambiada a RemoteSigned (necesario para cargar el perfil)"
}

Write-Host "Abre una nueva ventana de PowerShell y escribe: actualizar"
