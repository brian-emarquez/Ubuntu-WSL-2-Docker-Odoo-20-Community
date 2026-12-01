# Reinicia Odoo y actualiza los módulos de ./addons (ejecuta actualizar.sh dentro de WSL).
#
# Uso:
#   .\actualizar.ps1                          -> todos los módulos de ./addons en la base odoo20
#   .\actualizar.ps1 productos_no_aptos       -> solo ese módulo (varios separados por coma)
#   .\actualizar.ps1 -Db otra_base            -> usa otra base de datos
param(
    [string]$Modulos = "",
    [string]$Db = "odoo20",
    [string]$Distro = "Ubuntu",
    [string]$Ruta = "/home/brian/odoo20"
)

$argumentos = @("-d", $Distro, "--cd", $Ruta, "--", "env", "DB=$Db", "./actualizar.sh")
if ($Modulos) { $argumentos += $Modulos }

wsl.exe @argumentos
exit $LASTEXITCODE
