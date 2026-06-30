from archivos import guardar_datos
from validaciones import validar_dni
from validaciones import validar_edad
from validaciones import validar_nota

def cargar_alumno(alumnos: list) -> None:

    dni = input("DNI: ")

    if not validar_dni(dni, alumnos):
        print("DNI duplicado.")
        return

    nombre = input("Nombre: ")
    apellido = input("Apellido: ")

    edad = int(input("Edad: "))

    if not validar_edad(edad):
        print("Edad inválida.")
        return

    nota = float(input("Nota: "))

    if not validar_nota(nota):
        print("Nota inválida.")
        return

    alumno = {
        "dni": dni,
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "nota": nota
    }

    alumnos.append(alumno)

    guardar_datos(alumnos)

    print("Alumno registrado.")


def listar_alumnos(alumnos: list) -> None:

    if len(alumnos) == 0:
        print("No hay alumnos.")
        return

    for alumno in alumnos:

        print(f"DNI: {alumno['dni']}")
        print(f"Nombre: {alumno['nombre']}")
        print(f"Apellido: {alumno['apellido']}")
        print(f"Edad: {alumno['edad']}")
        print(f"Nota: {alumno['nota']}")
        print("-------------------")


def buscar_alumno(alumnos: list) -> None:

    dni = input("Ingrese DNI: ")

    for alumno in alumnos:

        if alumno["dni"] == dni:

            print(alumno)
            return

    print("Alumno no encontrado.")


def modificar_alumno(alumnos: list) -> None:

    dni = input("DNI a modificar: ")

    for alumno in alumnos:

        if alumno["dni"] == dni:

            alumno["nombre"] = input("Nuevo nombre: ")
            alumno["apellido"] = input("Nuevo apellido: ")

            edad = int(input("Nueva edad: "))

            if validar_edad(edad):
                alumno["edad"] = edad

            nota = float(input("Nueva nota: "))

            if validar_nota(nota):
                alumno["nota"] = nota

            guardar_datos(alumnos)

            print("Alumno actualizado.")
            return

    print("Alumno no encontrado.")

def eliminar_alumno(alumnos: list) -> None:

    dni = input("DNI a eliminar: ")

    for alumno in alumnos:

        if alumno["dni"] == dni:

            alumnos.remove(alumno)

            guardar_datos(alumnos)

            print("Alumno eliminado.")
            return

    print("Alumno no encontrado.")