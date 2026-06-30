from archivos import cargar_datos

from alumnos import cargar_alumno
from alumnos import listar_alumnos
from alumnos import buscar_alumno
from alumnos import modificar_alumno
from alumnos import eliminar_alumno

from estadisticas import mostrar_estadisticas


def mostrar_menu():

    print("\n===== MENÚ =====")
    print("1. Cargar alumno")
    print("2. Listar alumnos")
    print("3. Buscar alumno")
    print("4. Modificar alumno")
    print("5. Eliminar alumno")
    print("6. Estadísticas")
    print("7. Salir")


def main():

    alumnos = cargar_datos()

    opcion = 0

    while opcion != 7:

        mostrar_menu()

        opcion = int(input("Opción: "))

        match opcion:

            case 1:
                cargar_alumno(alumnos)

            case 2:
                listar_alumnos(alumnos)

            case 3:
                buscar_alumno(alumnos)

            case 4:
                modificar_alumno(alumnos)

            case 5:
                eliminar_alumno(alumnos)

            case 6:
                mostrar_estadisticas(alumnos)

            case 7:
                print("Fin del programa.")

            case _:
                print("Opción inválida.")


main()