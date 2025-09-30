# Ejercicio Libreria
Desarrollar un sistema de gestión de biblioteca utilizando Programación Orientada a Objetos (POO) en Python. Este sistema permitirá registrar libros, gestionar miembros y manejar el préstamo y devolución de libros, proporcionando una solución eficiente y organizada para el manejo de una biblioteca.

## Requisitos Funcionales

### Registro de Libros:
- El sistema debe permitir la adición de nuevos libros con la siguiente información: título, autor e ISBN.
- Cada libro debe tener un estado que indique si está disponible o prestado.

### Registro de Miembros:
- El sistema debe permitir la adición de nuevos miembros con la siguiente información: nombre e ID.
Cada miembro debe tener la capacidad de tomar prestados libros y devolverlos.

### Préstamo de Libros:
- Los miembros pueden tomar prestados libros si están disponibles.
- El sistema debe actualizar el estado del libro a no disponible cuando se presta.
- Se debe registrar qué miembro ha tomado prestado cada libro.
### Devolución de Libros:
- Los miembros pueden devolver libros prestados.
- El sistema debe actualizar el estado del libro a disponible cuando se devuelve.
### Consulta de Estado:
- El sistema debe permitir la consulta del estado de todos los libros, indicando si están disponibles o prestados y, en caso de estar prestados, a qué miembro.

- El sistema debe permitir la consulta del estado de todos los miembros, incluyendo una lista de los libros que tienen prestados.
