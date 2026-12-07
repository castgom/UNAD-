"""Problema 5. Horas trabajadas de lunes a viernes."""


def resumir_jornada(horas_diarias):
    total = sum(horas_diarias)
    if total > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"
    return total, jornada


def main():
    # Cada fila contiene el nombre y las horas de lunes a viernes, en ese orden.
    equipo = [
        ["Ana",   8, 8,   8, 8, 8],
        ["Luis",  9, 9,   8, 9, 8],
        ["Marta", 7, 7.5, 8, 7, 7.5],
        ["Diego", 8, 8,   8, 8, 8.5],
    ]

    print("Registro semanal del equipo")
    print(f"{'Nombre':<10}{'Horas':>6}   Jornada")
    for registro in equipo:
        nombre = registro[0]
        total, jornada = resumir_jornada(registro[1:])
        print(f"{nombre:<10}{total:>6g}   {jornada}")


if __name__ == "__main__":
    main()
