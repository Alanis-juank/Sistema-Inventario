"""
Es el sistema que permite almacenar, recuperar y gestionar
productos utilizando archivos de texto y manejo de excepciones.
"""

import os

class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        # Formato en el que se guarda en el archivo
        return f"{self.nombre},{self.cantidad},{self.precio}"


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    # ---------------------------------
    # Cargar productos desde el archivo
    # ---------------------------------
    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                # Si no existe el archivo lo crea automáticamente
                open(self.archivo, "w").close()

            with open(self.archivo, "r") as file:
                for linea in file:
                    datos = linea.strip().split(",")
                    if len(datos) == 3:
                        nombre, cantidad, precio = datos
                        producto = Producto(nombre, int(cantidad), float(precio))
                        self.productos.append(producto)

        except FileNotFoundError:
            print("Error: El archivo no fue encontrado.")
        except PermissionError:
            print("Error: No tienes permisos para acceder al archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar el archivo: {e}")

    # ---------------------------------
    # Guardar productos en el archivo
    # ---------------------------------
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as file:
                for producto in self.productos:
                    file.write(str(producto) + "\n")
            print("Inventario guardado correctamente en el archivo.")

        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Error al guardar el archivo: {e}")

    # ---------------------------------
    # Añadir producto
    # ---------------------------------
    def añadir_producto(self, nombre, cantidad, precio):
        producto = Producto(nombre, cantidad, precio)
        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto añadido exitosamente.")

    # ---------------------------------
    # Eliminar producto
    # ---------------------------------
    def eliminar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre == nombre:
                self.productos.remove(producto)
                self.guardar_en_archivo()
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    # ---------------------------------
    # Actualizar producto
    # ---------------------------------
    def actualizar_producto(self, nombre, nueva_cantidad, nuevo_precio):
        for producto in self.productos:
            if producto.nombre == nombre:
                producto.cantidad = nueva_cantidad
                producto.precio = nuevo_precio
                self.guardar_en_archivo()
                print("Producto actualizado correctamente.")
                return
        print("Producto no encontrado.")

    # ---------------------------------
    # Mostrar inventario
    # ---------------------------------
    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n----- INVENTARIO ACTUAL -----")
            for producto in self.productos:
                print(f"Nombre: {producto.nombre} | Cantidad: {producto.cantidad} | Precio: ${producto.precio}")

