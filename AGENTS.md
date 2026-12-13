# Alcance del trabajo

- Limitar los cambios de archivos y las operaciones Git a este repositorio: la carpeta que contiene este archivo y sus descendientes.
- No modificar el repositorio padre `Proyectos`, otros proyectos, configuraciones globales ni el registro de Windows sin una solicitud explícita del usuario.
- Antes de preparar cambios o crear commits, comprobar con `git rev-parse --show-toplevel` que la raíz es esta carpeta. Usar rutas explícitas al preparar archivos.
- Instalar dependencias de Python en `.venv` dentro de este repositorio; no instalarlas globalmente.
- Si el trabajo necesita escribir fuera del repositorio o controlar ProModel de forma que modifique archivos externos, explicar la necesidad y obtener autorización antes de hacerlo.

# Objetivo

Automatizar el modelado en ProModel desde Python y preparar una Skill para Claude y Codex: crear locaciones, entidades y procesos, guardar un `.mod` auténtico, ejecutar la simulación y validar resultados.

La captura del usuario muestra una activación exitosa de `ProModelData`. La activación de `ProModel`, sus métodos, la versión y las restricciones de licencia siguen pendientes de verificación. No asumir métodos COM por el nombre del componente.
