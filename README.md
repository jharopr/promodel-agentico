# ProModel agéntico

## Objetivo

Desarrollar modelado autónomo en ProModel desde Python y una Skill para Claude y Codex: crear locaciones, entidades y procesos, guardar un archivo `.mod` auténtico, ejecutar la simulación y validar sus resultados.

## Contexto aportado por el usuario

- Windows reconoce componentes COM identificados como `ProModel` y `ProModelData`, según una comprobación previa reportada. La captura del usuario muestra que `Dispatch('ProModelData')` terminó con `Conexion exitosa` desde esta carpeta. La activación de `ProModel` sigue pendiente de verificar.
- La captura muestra que `HKCR\ProModel\CurVer` devuelve `ProModel`; ese valor no confirma una versión numérica del producto.
- `ProModelRuntime` no fue encontrado en esa comprobación. Su ausencia no bloquea la exploración inicial; su disponibilidad o identificador quedan por investigar.
- La versión, edición y licencia instaladas todavía deben confirmarse.
- El contexto recibido indica que `Save` y `SaveAs` podrían requerir licencia Professional. Es una restricción pendiente de contrastar con la documentación de la versión instalada. Si corresponde, se investigará el guardado mediante la interfaz gráfica.

## Próximos pasos

1. Comprobar Python y la disponibilidad de `pywin32`.
2. Consultar los registros COM, incluidos `HKCR\ProModel\CurVer` y `HKCR\ProModelData\CurVer` cuando existan, para identificar las versiones registradas.
3. Intentar activar `ProModel` y `ProModelData` desde Python y registrar el resultado o los errores completos. `GetVersion()` es una prueba propuesta, cuya existencia debe verificarse.
4. Inspeccionar las interfaces y métodos disponibles; no dar por válida una API solo por el nombre del componente.
5. Construir un modelo mínimo reproducible y guardarlo como `.mod` auténtico mediante una vía admitida por la instalación.
6. Ejecutar la simulación y validar resultados antes de ampliar el generador.
7. Empaquetar el flujo comprobado en una Skill para Claude y Codex.

## Estado

Contexto actualizado el 13 de diciembre de 2026 con los resultados visibles en la captura del usuario. El agente no ha ejecutado pruebas COM, instalado dependencias ni creado modelos.

## Trabajar solo en este repositorio

La carpeta tiene su propio `.git`. También existe un repositorio en la carpeta superior `Proyectos`. Abrir únicamente esta carpeta en una nueva ventana de VS Code:

```powershell
Set-Location 'C:\Users\JHARO\Desktop\Proyectos\ProModel-agentico'
git rev-parse --show-toplevel
code --new-window .
```

La raíz que devuelve Git debe terminar en `ProModel-agentico`. La configuración local de `.vscode/settings.json` desactiva la detección automática de otros repositorios y la apertura de repositorios superiores. `AGENTS.md` establece el alcance de los cambios del agente; estas instrucciones y la configuración del editor no son una barrera de permisos del sistema.

Para revisar y preparar únicamente los archivos de esta configuración:

```powershell
git status --short
git add -- README.md AGENTS.md .vscode/settings.json
git diff --cached
```
