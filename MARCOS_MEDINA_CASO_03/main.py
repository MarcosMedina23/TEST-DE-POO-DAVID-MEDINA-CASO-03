# main.py

from modelo.producto import Producto
from modelo.inventario import Inventario

def main():
    # Crear inventario
    inventario = Inventario()

    # 1. Agregar 3 productos
    print("=" * 50)
    print("1. AGREGAR 3 PRODUCTOS")
    print("=" * 50)

    prod1 = Producto("P001", "Cuaderno", 2.50, 50)
    prod2 = Producto("P002", "Lapiz", 0.50, 100)
    prod3 = Producto("P003", "Borrador", 0.75, 30)

    inventario.agregar_producto(prod1)
    print(f"  + {prod1}")
    inventario.agregar_producto(prod2)
    print(f"  + {prod2}")
    inventario.agregar_producto(prod3)
    print(f"  + {prod3}")

    print(f"\n{inventario}")

    # 2. Aumentar el stock de uno
    print("=" * 50)
    print("2. AUMENTAR STOCK (Cuaderno +25)")
    print("=" * 50)

    if inventario.actualizar_stock("P001", 25):
        print(f"  Stock actualizado. Nuevo stock: {inventario.consultar_stock('P001')}")

    # 3. Reducir el stock de otro
    print("\n" + "=" * 50)
    print("3. REDUCIR STOCK (Lapiz -15)")
    print("=" * 50)

    if inventario.actualizar_stock("P002", -15):
        print(f"  Stock actualizado. Nuevo stock: {inventario.consultar_stock('P002')}")

    # 4. Mostrar stock final de un producto
    print("\n" + "=" * 50)
    print("4. MOSTRAR STOCK FINAL DE UN PRODUCTO")
    print("=" * 50)

    print(f"  Stock final de Borrador (P003): {inventario.consultar_stock('P003')} unidades")

    # Inventario final completo
    print(f"\n{inventario}")

    # Validación extra (evitar stock negativo)
    print("=" * 50)
    print("VALIDACION: Intentar reducir mas del disponible")
    print("=" * 50)

    print("  Intentando vender 100 borradores (solo hay 30)...")
    if not inventario.actualizar_stock("P003", -100):
        print("  RESULTADO: Operacion RECHAZADA (stock negativo no permitido)")
        print(f"  Stock de Borrador se mantiene en: {inventario.consultar_stock('P003')}")

if __name__ == "__main__":
    main()