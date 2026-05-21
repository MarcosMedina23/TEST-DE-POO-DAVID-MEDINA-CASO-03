# modelo/inventario.py

from modelo.producto import Producto

class Inventario:
    def __init__(self):
        self._productos = []

    def agregar_producto(self, producto):
        self._productos.append(producto)

    def buscar_producto(self, codigo):
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_stock(self, codigo, cantidad):
        producto = self.buscar_producto(codigo)
        if producto:
            return producto.modificar_stock(cantidad)
        return False

    def consultar_stock(self, codigo):
        producto = self.buscar_producto(codigo)
        if producto:
            return producto.stock
        return -1

    def __str__(self):
        if len(self._productos) == 0:
            return "Inventario vacio"
        texto = "=== INVENTARIO ===\n"
        for p in self._productos:
            texto = texto + f"  {p}\n"
        return texto