# Volquetes del tren eléctrico Línea 2

En el proyecto del tren eléctrico Línea 2, la tuneladora va generando material de excavación en un patio de
desmonte que luego debe ser llevado a un botadero en cierta zona de la costa verde. El material excavado se genera
cada 30 minutos en promedio con variación exponencial negativa, en lotes que varían uniformemente de 12 a 20
toneladas y se acumulan en el patio de desmonte. Para el traslado al botadero se tienen 10 volquetes con capacidad de
10 toneladas. Además, se cuenta con 2 palas mecánicas para cargar los volquetes. La carga de un volquete la hace una
sola pala mecánica y toma un tiempo uniformemente distribuido con promedio de 8 minutos y desvío estándar de 2 minutos.
El tiempo de viaje de ida al botadero toma 45 minutos en promedio con variación exponencial negativa y el tiempo de
retorno toma 40 minutos en promedio también con variación exponencial negativa. El tiempo de descarga en el botadero
está distribuido uniformemente y varía de 6 a 10 minutos. Considere que luego de completar 160 horas de simulación los
volquetes que están vacíos deben retirarse del sistema. La simulación debe terminar cuando se cumplan 170 horas.
Asuma que todo se inicia con el ingreso de los volquetes al patio de desmonte y esperan a que la pala les cargue el
material. Construya un modelo ProModel para simular el sistema por 165 horas y con 6 réplicas, estimar:

> Corrección del profesor en clase: la corrida es de **170 horas** (6 réplicas).

a) El total de toneladas mínimo y máximo de material ingresado al botadero.
b) Los tiempos de espera promedio, mínimo y máximo de los volquetes en el patio de desmonte.
c) Los % de tiempo ocioso promedio, mínimo y máximo de las palas.
d) Las colas promedio, mínimo y máxima de volquetes esperando en la zona de excavación.

Envíe al buzón de Respuesta el archivo ProModel y el archivo con las respuestas a las preguntas.
