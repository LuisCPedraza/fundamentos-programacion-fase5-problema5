def calcular_total_y_clasificar(recurso):
    """Calcula las horas semanales y clasifica la jornada de un recurso."""
    total_horas = 0

    for horas_dia in recurso[1:]:
        total_horas += horas_dia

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
    recursos = [
        ["Recurso 1", 8, 8, 8, 8, 8],
        ["Recurso 2", 9, 9, 9, 9, 9],
        ["Recurso 3", 7, 7, 8, 8, 8],
        ["Recurso 4", 8, 9, 8, 9, 8],
    ]

    mostrar_reporte(recursos)


if __name__ == "__main__":
    main()
