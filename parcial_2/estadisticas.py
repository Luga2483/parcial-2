def mostrar_estadisticas(alumnos: list) -> None:

    if len(alumnos) == 0:
        print("No hay alumnos.")
        return

    total = len(alumnos)

    suma_notas = 0

    for alumno in alumnos:
        suma_notas += alumno["nota"]

    promedio = suma_notas / total

    mejor = alumnos[0]

    for alumno in alumnos:

        if alumno["nota"] > mejor["nota"]:
            mejor = alumno

    aprobados = 0
    desaprobados = 0

    for alumno in alumnos:

        if alumno["nota"] >= 6:
            aprobados += 1
        else:
            desaprobados += 1

    print(f"Cantidad total: {total}")
    print(f"Promedio: {promedio:.2f}")
    print(
        f"Mejor alumno: {mejor['nombre']} "
        f"{mejor['apellido']} "
        f"({mejor['nota']})"
    )
    print(f"Aprobados: {aprobados}")
    print(f"Desaprobados: {desaprobados}")