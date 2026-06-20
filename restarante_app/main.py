# Punto de inicio del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante("Restaurante Sabor y Caña")

# Crear productos
producto1 = Producto("Ceviche", 8.50, "Plato Principal")
producto2 = Producto("Jugo Natural", 2.50, "Bebida")
producto3 = Producto("Encebollado", 5.00, "Plato Principal")

# Crear clientes
cliente1 = Cliente("Juan Pérez", "0987654321")
cliente2 = Cliente("María Gómez", "0912345678")

# Agregar al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)


restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar informacion
print(f"\n--- {restaurante.nombre} ---")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
