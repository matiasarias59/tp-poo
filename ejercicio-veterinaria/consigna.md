# Ejercicio Integrador de Programación Orientada a Objetos (POO) en Python
Se desea desarrollar un sistema de gestión para una Veterinaria. El objetivo del sistema es administrar la información de los clientes, sus mascotas, los turnos médicos, y la gestión de productos de la tienda de la veterinaria.

## Descripción Funcional del Sistema

### El sistema deberá permitir realizar las siguientes funciones:
1. Registrar clientes con sus datos personales (nombre, teléfono, dirección).
2. Registrar mascotas, asociadas a un cliente. Cada mascota tiene nombre, especie, raza y edad.
3. Registrar veterinarios con especialidad y disponibilidad.
4. Permitir dar de alta, modificar y eliminar clientes, mascotas y veterinarios (CRUD).
5. Agendar turnos médicos, asociando mascota, cliente y veterinario en una fecha y hora.
6. Gestionar productos de la veterinaria (alimentos, medicamentos, accesorios).
7. Registrar ventas de productos, asociadas a un cliente y un producto.
8. Permitir generar un listado de turnos por veterinario o por mascota.
9. Mostrar un listado de ventas realizadas, con totales por cliente.
10. Implementar un login básico para usuarios del sistema (administrador y recepcionista).

## Ejercitación Propuesta

Con base en la descripción funcional, se pide a los alumnos diseñar un conjunto de clases en Python usando Programación Orientada a Objetos (POO), implementando al menos los siguientes conceptos:
- Clases y objetos (Cliente, Mascota, Veterinario, Turno, Producto, Venta, Usuario).
- Constructores (__init__).
- Métodos de instancia y de clase.
- Encapsulamiento (atributos privados con getters y setters).
- Herencia (ejemplo: Usuario -&gt; Administrador, Recepcionista).
- Polimorfismo (sobreescribir métodos).
- Composición (un Cliente puede tener varias Mascotas).
- Uso de listas y diccionarios para almacenar entidades.
- Métodos CRUD (crear, leer, actualizar, eliminar).
- Ejemplo de uso de excepciones para validar datos (ej: edad negativa de mascota).

El ejercicio deberá ser desarrollado en varias etapas, permitiendo ir probando los distintos módulos (clientes, mascotas, turnos, productos) de manera incremental.