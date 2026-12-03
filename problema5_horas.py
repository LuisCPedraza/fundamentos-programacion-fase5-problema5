# Nombre del estudiante: Luis Carlos Pedraza
# Grupo: 213022_294
# Programa: Fundamentos de Programación
# Código Fuente: autoría propia

# ------------------------------------------------------------
# Problema 5: Cálculo de horas semanales por recurso
# El programa registra las horas de cuatro recursos durante cinco días,
# calcula el total semanal de cada uno y clasifica su jornada laboral.
# Si supera 40 horas, la jornada es "Sobretiempo"; de lo contrario,
# se clasifica como "Horario estándar".
# ------------------------------------------------------------


def calcular_total_y_clasificar(recurso):
    """Calcula las horas semanales y clasifica la jornada de un recurso."""
    total_horas = 0

    # La primera posición contiene el nombre; las demás son las horas diarias.
    for horas_dia in recurso[1:]:
        total_horas += horas_dia

    # El enunciado define sobretiempo solo cuando el total supera 40 horas.
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_reporte(matriz):
    """Muestra el total semanal y la clasificación de cada recurso."""
    print("Reporte de horas trabajadas")
    print("-" * 58)
    print(f"{'Recurso':<18}{'Total semanal':<18}Clasificación")
    print("-" * 58)

    for recurso in matriz:
        total_horas, clasificacion = calcular_total_y_clasificar(recurso)
        print(f"{recurso[0]:<18}{total_horas:<18}{clasificacion}")


def main():
    """Crea los datos iniciales y presenta el reporte semanal."""
    # Cada fila sigue el formato: nombre, lunes, martes, miércoles, jueves, viernes.
    recursos = [
        ["Recurso 1", 8, 8, 8, 8, 8],
        ["Recurso 2", 9, 9, 9, 9, 9],
        ["Recurso 3", 7, 7, 8, 8, 8],
        ["Recurso 4", 8, 9, 8, 9, 8],
    ]

    mostrar_reporte(recursos)


if __name__ == "__main__":
    # Ejecuta el programa cuando este archivo se inicia directamente.
    main()
