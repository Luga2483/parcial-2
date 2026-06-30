def validar_dni(dni: str, alumnos: list) -> bool:
    # Verifica que el DNI no esté repetido.
  
    for alumno in alumnos:
        if alumno["dni"] == dni:
            return False

    return True

def validar_edad(edad: int) -> bool:
    return edad >= 0

def validar_nota(nota: float) -> bool:
    return 0 <= nota <= 10