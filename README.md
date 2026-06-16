# Agenda de Contactos en Python

Aplicación de consola desarrollada en Python para gestionar una agenda de contactos mediante operaciones CRUD.

## Funcionalidades

* Añadir contactos.
* Buscar contactos por nombre.
* Mostrar la lista completa de contactos.
* Modificar datos de un contacto.
* Eliminar contactos.
* Salir de la aplicación.

## Tecnologías utilizadas

* Python 3

## Conceptos practicados

* Variables y entrada de datos (`input`).
* Condicionales (`if`, `elif`, `else`).
* Bucles `while` y `for`.
* Listas y diccionarios.
* Búsqueda y modificación de elementos.
* Manejo básico de excepciones (`try/except`).
* Métodos de cadenas (`lower`).

## Ejecución

Clonar el repositorio y ejecutar:

```bash
python agenda.py
```

## Estructura de los datos

Cada contacto se almacena como un diccionario dentro de una lista:

```python
{
    "nombre": "Contacto Ejemplo",
    "telefono": "600123456",
    "direccion": "Ciudad Ejemplo"
}
```
