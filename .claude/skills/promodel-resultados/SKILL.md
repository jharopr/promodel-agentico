---
name: promodel-resultados
description: Leer las estadísticas nativas de una corrida de ProModel (.rdb) sin abrir el Output Viewer: % Idle de recursos, Maximum Contents de locaciones y demás campos por réplica, con mínimo, máximo y promedio entre réplicas. Usar al responder preguntas de ocio, utilización, colas o contenido, o al validar variables propias contra el reporte.
---

# Resultados de ProModel

ProModel guarda cada escenario en `<salida>/<modelo>.<escenario>.rdb`
(la carpeta de salida está en Simulación → Opciones). El lector COM `RDBDataServer` es de **32 bits**.

## Uso

Ejemplo para tres réplicas de 480 minutos. Ajustar `-MaxReplicas` y `--minutos` a la corrida.

```powershell
$ps32 = "$env:WINDIR\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"
& $ps32 -NoProfile -ExecutionPolicy Bypass -File .claude\skills\promodel-resultados\scripts\leer_rdb.ps1 `
  -Rdb ruta\modelo.Escenario.rdb -MaxReplicas 3 -Tablas 'ENTIT|VARIAB|RESOURCE|LOCATIONS$' `
  -Campos 'Total Exits|Average Minutes In System|Current Value|% Idle|% Down|Maximum Contents' |
  Out-File -Encoding utf8 soluciones\modelo_datos.csv
.\.venv\Scripts\python.exe .claude\skills\promodel-resultados\scripts\resumen.py soluciones\modelo_datos.csv --minutos 480
```

- `leer_rdb.ps1`: CSV `replica,tabla,registro,campo,valor`. Filtrar siempre con `-Tablas` y `-Campos`
  (regex) para no volcar todo el archivo: el volcado completo supera los 100 KB.
- El filtro predeterminado `LOCATIONS|RESOURCE STATES` excluye **ENTITY ACTIVITY** y **VARIABLES**.
  Para leer solo esas dos tablas, usar `-Tablas 'ENTIT|VARIAB'`. Cambiar solo `-Campos` no basta.
- `resumen.py`: una fila por registro y campo con `min, rep_min, max, rep_max, promedio, rep1`;
  con `--minutos` convierte los `%` a minutos.

## Tablas verificadas (ProModel 2026, Student)

| Tabla | Campos útiles |
|---|---|
| `LOCATIONS` | Total Entries, Average Minutes Per Entry, Average Contents, **Maximum Contents**, Current Contents, % Util |
| `LOCATION STATES BY PERCENTAGE (Multiple Capacity)` | % Empty, % Partially Occupied, % Full |
| `RESOURCES` | Units, Work Hours, Number Of Times Used, Average Minutes Per Usage, % Util |
| `RESOURCE STATES BY PERCENTAGE` | % In Use, **% Idle**, % Down |
| `ENTITY ACTIVITY` | Total Exits, Average Minutes In System |
| `VARIABLES` | Current Value |
| `FAILED ARRIVALS` | Total Failed |

`SelectData(1, replica, 1, tabla, campo, registro)`: el 2.º argumento es la réplica (verificado);
los métodos `TableName()`, `RecordName()`, `FieldName()` y `GetValue()` requieren paréntesis.

## Qué pregunta responde cada campo

- Por tipo de entidad, `Total Exits` cuenta las salidas y `Average Minutes In System` mide los minutos promedio
  en el sistema de las entidades que salieron. Comparar por réplica con el valor final (`Current Value`) de las
  variables de conteo y promedio si miden las mismas salidas.
- Ocio de un recurso: `% Idle × duración / 100`. Si el recurso tiene varias unidades, el reporte trae una fila por unidad.
- Cola máxima: `Maximum Contents` de la locación de cola (un lote combinado cuenta como 1).
- Espera máxima: **no** está en el reporte; requiere un atributo con `Clock()` y una variable (ver `promodel-estilo-curso`).
- "Mínimo y máximo con N réplicas": `min` y `max` del campo entre réplicas (columnas de `resumen.py`).
