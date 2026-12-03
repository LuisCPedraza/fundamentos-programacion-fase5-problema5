# Análisis y tabla de requerimientos — Problema 5

## Objetivo

Procesar las horas trabajadas de cuatro recursos durante cinco días hábiles, calcular el total semanal de cada uno y clasificar su jornada.

## Tabla de requerimientos

| ID | Requerimiento | Datos de entrada | Proceso | Resultado esperado |
|---|---|---|---|---|
| R1 | Registrar cuatro recursos en una matriz. | Nombre de cada recurso y horas numéricas de lunes a viernes. | Organizar cada recurso en una fila con el formato `[nombre, lunes, martes, miércoles, jueves, viernes]`. | Una matriz con cuatro filas y seis datos por fila. |
| R2 | Calcular el total semanal de cada recurso. | Las cinco horas diarias de una fila. | Sumar las horas de lunes a viernes para cada recurso. | Total semanal individual. |
| R3 | Clasificar la jornada laboral. | Total semanal calculado. | Si el total es mayor que 40, asignar `Sobretiempo`; en caso contrario, asignar `Horario estándar`. | Una clasificación por recurso. |
| R4 | Mostrar el resultado de cada recurso. | Nombre, total semanal y clasificación. | Recorrer los recursos y presentar sus resultados. | Nombre, total de horas y clasificación para cada uno de los cuatro recursos. |
| R5 | Modularizar el cálculo y la clasificación. | Datos de un recurso. | Implementar una función que calcule el total y determine la clasificación. | Una función reutilizable para procesar cada recurso. |
| R6 | Utilizar repetición para procesar la matriz. | Matriz de cuatro recursos. | Recorrer sus filas para calcular y mostrar los resultados. | Los cuatro recursos procesados sin repetir código manualmente. |

## Algoritmo propuesto

1. Crear la matriz con cuatro recursos y sus horas numéricas de lunes a viernes.
2. Recorrer la matriz, una fila por recurso.
3. Para cada fila, calcular la suma de las cinco horas trabajadas.
4. Comparar el total con 40:
   - Si es mayor que 40, clasificar como `Sobretiempo`.
   - Si es igual o menor que 40, clasificar como `Horario estándar`.
5. Mostrar el nombre del recurso, el total semanal y la clasificación.

## Alcance

La solución debe cumplir las condiciones del Problema 5 del Anexo 4. La verificación de los resultados se documentará junto con las pruebas de la implementación.
