# Clase que representa un producto en el restaurante

class Producto:
    def __init__(self, nombre, precio, descripcion):
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion

    def __str__(self):
        return f"Producto: {self.nombre}, Precio: ${self.precio:.2f}, Descripción: {self.descripcion}"
    