# Lee estadísticas nativas de un .rdb de ProModel y las emite como CSV compacto.
# El componente RDBDataServer es COM de 32 bits: ejecutar con PowerShell x86, p. ej.
#   & "$env:WINDIR\SysWOW64\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass `
#     -File leer_rdb.ps1 -Rdb ruta.rdb -Campos '% Idle|Maximum Contents'
# Salida: replica,tabla,registro,campo,valor (una fila por dato).
param(
    [Parameter(Mandatory = $true)][string]$Rdb,
    [string]$Tablas = 'LOCATIONS|RESOURCE STATES',   # regex sobre el nombre de tabla
    [string]$Campos = '.',                            # regex sobre el nombre de campo
    [int]$MaxReplicas = 100
)
$ErrorActionPreference = 'Stop'
if ([IntPtr]::Size -ne 4) { throw 'Ejecutar con PowerShell de 32 bits (SysWOW64).' }
$r = New-Object -ComObject RDBDataServer
try {
    if (-not $r.OpenFile((Resolve-Path $Rdb).Path)) { throw "No se pudo abrir $Rdb" }
    'replica,tabla,registro,campo,valor'
    foreach ($rep in 1..$MaxReplicas) {
        $hayDatos = $false
        foreach ($t in 1..30) {
            foreach ($rec in 1..50) {
                $recValido = $false
                foreach ($f in 1..25) {
                    [void]$r.SelectData(1, $rep, 1, $t, $f, $rec)
                    if (-not $r.PositionIsValid) { continue }
                    $recValido = $true; $hayDatos = $true
                    $tabla = $r.TableName(); $campo = $r.FieldName()
                    if ($tabla -match $Tablas -and $campo -match $Campos) {
                        '{0},"{1}","{2}","{3}",{4}' -f $rep, $tabla, $r.RecordName(), $campo, $r.GetValue()
                    }
                }
                if (-not $recValido -and $rec -gt 1) { break }
            }
        }
        if (-not $hayDatos) { break }
    }
} finally {
    $r.CloseFile()
    [void][Runtime.InteropServices.Marshal]::ReleaseComObject($r)
}
