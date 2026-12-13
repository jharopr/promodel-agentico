# Caso de prueba: Archivo de la Nación

## Datos del documento
- **Facultad:** Facultad de Ingeniería Industrial y de Sistemas.
- **Curso:** Simulación.
- **Evaluación:** Tercera práctica calificada, 2026-2.
- **Fecha:** 30 de noviembre de 2026.
## Enunciado

En la sede del Archivo de la Nación se almacena, entre otros, la documentación de las escrituras públicas que envía el colegio de notarios cuando una notaría cierra por baja del notario. Se tienen dos estaciones de atención, la primera encargada de recibir las entregas de documentación de las notarías y la segunda encargada de atender solicitudes de los colegios de notarios de copias de determinadas escrituras para trámites registrales.

El tiempo entre llegadas de la entrega de documentación para su archivo está distribuido con valores 5, 10 y 25 minutos, mientras que el tiempo entre llegadas de las solicitudes de copias de escrituras está distribuido exponencialmente con promedio de 7 minutos.

Las personas que llegan de las notarías para entregar documentación a archivar forman una cola frente a la primera estación y esperan que un empleado se libere para que atienda. El tiempo de recepción de la documentación a archivar está distribuido normalmente con promedio de 10 minutos y desvío estándar de 3 minutos.

Para el caso de la atención en la segunda ventanilla, por política de atención, se juntan 4 solicitudes antes de requerir a un empleado para que ubique y traiga los expedientes solicitados. El tiempo que toma un empleado en atender las 4 solicitudes está distribuido normalmente con promedio de 15 minutos y desvío estándar de 6 minutos.

Considere que las estaciones de atención están juntas y que hay 2 empleados para atender indistintamente cualquiera de las estaciones. Construya un modelo PROMODEL para simular el sistema por 8 horas y determine con una sola réplica:

a) El tiempo de ocio de los empleados encargados de la atención.

b) Los tiempos de espera máximo de los que esperan en primera y segunda estación.

c) La longitud de cola máxima en cada estación.

Considerando 15 réplicas, determinar:

d) La cola mínima y máxima en cada estación.

e) El tiempo de ocio mínimo y máximo de los empleados.


