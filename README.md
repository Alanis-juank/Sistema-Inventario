# Sistema de Gestión de Inventarios Mejorado

Proyecto desarrollado en Python para la gestión de productos utilizando archivos de texto y manejo de excepciones.

Autor: Alanis Juank

---

## Introducción

Este sistema permite administrar un inventario de productos almacenando la información en un archivo de texto llamado inventario.txt.

El programa puede añadir, eliminar, actualizar y mostrar productos, asegurando que la información permanezca guardada incluso después de cerrar el sistema.

---

## Características

- Almacenamiento en archivo de texto
- Recuperación automática de datos al iniciar
- Manejo de excepciones (FileNotFoundError, PermissionError)
- Creación automática del archivo si no existe
- Interfaz de usuario en consola
- Código organizado y comentado

---

## Estructura del Proyecto

- inventario.py → Contiene las clases Producto e Inventario.
- main.py → Contiene el menú principal del sistema.
- inventario.txt → Archivo donde se almacenan los productos.
- README.md → Documentación del proyecto.

---

## Conclusión

El sistema mejorado permite una gestión eficiente y segura del inventario, utilizando almacenamiento persistente y manejo adecuado de errores.
