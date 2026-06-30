# Sistema de Gestión de Alumnos parcial 2

## Descripción

Este proyecto fue desarrollado en Python como solución al Ejercicio de Aprobación Directa (APD).

El sistema permite administrar alumnos de una institución educativa mediante el uso de archivos JSON para almacenar la información de forma permanente.

Cada alumno posee los siguientes datos:

* DNI
* Nombre
* Apellido
* Edad
* Nota final

Toda la información se almacena automáticamente en el archivo `alumnos.json`.

---

## Funcionalidades

El sistema permite:

1. Registrar alumnos.
2. Listar todos los alumnos registrados.
3. Buscar alumnos por DNI.
4. Modificar datos de un alumno.
5. Eliminar alumnos.
6. Mostrar estadísticas generales.
7. Guardar automáticamente los cambios realizados.

---

## Validaciones implementadas

Durante la carga y modificación de datos se realizan las siguientes validaciones:

* No se permiten DNI duplicados.
* No se permiten edades negativas.
* La nota debe encontrarse entre 0 y 10.

---

## Estadísticas disponibles

El sistema calcula:

* Cantidad total de alumnos.
* Promedio de notas.
* Alumno con la nota más alta.
* Cantidad de aprobados (nota mayor o igual a 6).
* Cantidad de desaprobados (nota menor a 6).

---

## Estructura del proyecto

```text
Parcial 2/
│
├── main.py
├── alumnos.py
├── archivos.py
├── validaciones.py
├── estadisticas.py
├── alumnos.json
└── README.md
```

### main.py

Punto de entrada del sistema. Gestiona el menú principal y coordina la ejecución de las funcionalidades.

### alumnos.py

Contiene las operaciones de Alta, Baja, Modificación y Consulta de alumnos.

### archivos.py

Gestiona la lectura y escritura del archivo JSON.

### validaciones.py

Contiene las funciones encargadas de validar los datos ingresados por el usuario.

### estadisticas.py

Calcula y muestra los indicadores estadísticos solicitados por la consigna.

### alumnos.json

Archivo utilizado para almacenar permanentemente la información de los alumnos.

---

## Requisitos

* Python 3.10 o superior.
* No requiere bibliotecas externas.

---

## Ejecución

Desde la terminal, ubicarse en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

o

```bash
py main.py
```

según la configuración del sistema operativo.

---

## Consideraciones de diseño

El proyecto fue desarrollado siguiendo el principio de modularización, asignando una única responsabilidad a cada módulo.

Esta organización permite:

* Mejor mantenimiento del código.
* Mayor reutilización de funciones.
* Menor repetición de código.
* Facilidad para futuras ampliaciones del sistema.
