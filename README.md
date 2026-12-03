# Fundamentos de Programación — Fase 5

Solución del **Problema 5** del Anexo 4 para la evaluación final del curso Fundamentos de Programación (código 213022).

## Enunciado

Una matriz registra las horas trabajadas por un equipo durante cinco días hábiles. El programa debe calcular el total semanal por persona y clasificar su jornada laboral.

Cada fila de la matriz tiene este formato:

```text
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

La matriz debe contener **4 recursos** y las horas de cada día deben ser valores numéricos.

## Reglas de clasificación

- Si el total semanal es **mayor que 40 horas**, la jornada se clasifica como `Sobretiempo`.
- Si el total es **igual o menor que 40 horas**, se clasifica como `Horario estándar`.

El programa debe mostrar, para cada recurso, su nombre, el total de horas semanales y la clasificación.

## Ejecución

Desde la carpeta del proyecto, ejecútalo con Python 3:

```bash
python problema5_horas.py
```

## Pruebas

Ejecuta las pruebas automatizadas con:

```bash
python -m unittest -v
```

## Contenido del repositorio

- `problema5_horas.py`: solución del problema en Python.
- `test_problema5_horas.py`: pruebas de cálculo, clasificación y reporte.
- `docs/tabla_requerimientos.md`: requerimientos y algoritmo propuesto.
- `README.md`: descripción del problema y sus reglas.

## Referencia

Anexo 4 — Banco de problemas, Fase 5, Problema 5. Actividad individual; la entrega final se realiza según las indicaciones de la guía de aprendizaje del curso.
