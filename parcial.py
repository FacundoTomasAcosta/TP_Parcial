# ==========================
#   SISTEMA DE FORRAJERÍA
# ==========================

import datetime

# --------------------------
# Datos iniciales de ejemplo
# --------------------------
productos = [
    {"id": 1, "nombre": "Dog Chow 10kg", "animal": "perro", "presentacion": "10kg", "precio": 28000,
     "stock": 15, "vencimiento": "2026-01-01", "marca": "Purina"},
    {"id": 2, "nombre": "Cat Chow 5kg", "animal": "gato", "presentacion": "5kg", "precio": 23000,
     "stock": 8, "vencimiento": "2025-12-10", "marca": "Purina"},
    {"id": 3, "nombre": "Old Prince 10kg", "animal": "perro", "presentacion": "10kg", "precio": 41000,
     "stock": 5, "vencimiento": "2026-03-15", "marca": "Old Prince"},
     {"id": 4, "nombre": "Vital Can 20kg", "animal": "perro", "presentacion": "20kg", "precio": 53000,
     "stock": 3, "vencimiento": "2025-12-10", "marca": "Vital Can"},
     {"id": 5, "nombre": "Pro Plan 15kg", "animal": "perro", "presentacion": "15kg", "precio": 78000,
     "stock": 30, "vencimiento": "2025-12-10", "marca": "Purina"},
     {"id": 6, "nombre": "Excellent 10kg", "animal": "gato", "presentacion": "10kg", "precio": 42000,
     "stock": 18, "vencimiento": "2025-12-10", "marca": "Purina"},
     {"id": 7, "nombre": "Raza 15kg", "animal": "gato", "presentacion": "15kg", "precio": 31000,
     "stock": 12, "vencimiento": "2025-12-10", "marca": "Raza"}
]

clientes = [
    {"id": 1, "nombre": "Fabrizio Fontana", "telefono": "1122334455", "direccion": "Av. Siempre Viva 123", "historial": []},
    {"id": 2, "nombre": "Lucia Gonzalez", "telefono": "1144556677", "direccion": "Calle 9 Nº456", "historial": []},
    {"id": 3, "nombre": "Facundo Acosta", "telefono": "1122334455", "direccion": "Calle 9 Nº457", "historial": []}
]

ventas = []

# --------------------------
# Funciones del programa
# --------------------------

def gestionar_productos():
    """Permite agregar o eliminar productos del sistema"""
    print("\n--- Gestión de Productos ---")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    opcion = input("Seleccione una opción: ")

    # 🔹 Opción 1: Agregar un nuevo producto
    if opcion == "1":
        try:
            nuevo = {}
            nuevo["id"] = len(productos) + 1  # ID automático
            nuevo["nombre"] = input("Nombre del producto: ")
            nuevo["animal"] = input("Tipo de animal (perro/gato): ").lower()
            nuevo["presentacion"] = input("Presentación (ej: 5kg, 10kg): ")
            nuevo["precio"] = float(input("Precio de venta: "))
            nuevo["stock"] = int(input("Stock disponible: "))
            nuevo["vencimiento"] = input("Fecha de vencimiento (AAAA-MM-DD): ")
            nuevo["marca"] = input("Marca o proveedor: ")

            # Validaciones básicas
            if not nuevo["nombre"] or nuevo["precio"] <= 0 or nuevo["stock"] < 0:
                print("Error: datos inválidos.")
                return

            productos.append(nuevo)
            print(f"Producto '{nuevo['nombre']}' agregado correctamente.")

        except ValueError:
            print("Error: formato de número incorrecto.")

    # 🔹 Opción 2: Eliminar un producto existente
    elif opcion == "2":
        try:
            id_prod = int(input("Ingrese ID del producto a eliminar: "))
            producto = next((p for p in productos if p["id"] == id_prod), None)

            if not producto:
                print("Producto no encontrado.")
                return

            productos.remove(producto)
            print(f"Producto '{producto['nombre']}' eliminado correctamente.")

        except ValueError:
            print("Error: debe ingresar un número válido.")
        except Exception as e:
            print("Error al eliminar producto:", e)

    else:
        print("Opción no válida.")


def mostrar_productos_por_animal():
    """Filtra productos por tipo de animal"""
    tipo = input("Ingrese tipo de animal (perro/gato): ").lower()
    filtrados = [p for p in productos if p["animal"] == tipo]
    if filtrados:
        print("\nProductos encontrados:")
        for p in filtrados:
            print(f"- {p['nombre']} (${p['precio']}) | Stock: {p['stock']}")
    else:
        print("No se encontraron productos para ese tipo de animal.")


def aplicar_descuento():
    """Aplica un descuento del 5% a todos los productos o por tipo de animal"""
    print("1. Descuento a todos los productos")
    print("2. Descuento por tipo de animal")
    opcion = input("Seleccione una opción: ")

    try:
        if opcion == "1":
            for p in productos:
                p["precio"] *= 0.95
            print("Descuento aplicado a todos los productos.")
        elif opcion == "2":
            tipo = input("Ingrese tipo de animal (perro/gato): ").lower()
            for p in productos:
                if p["animal"] == tipo:
                    p["precio"] *= 0.95
            print(f"Descuento aplicado a productos de {tipo}.")
        else:
            print("Opción no válida.")
    except Exception as e:
        print("Error al aplicar descuento:", e)


def registrar_venta():
    """Registra una venta y actualiza el stock"""
    try:
        id_cliente = int(input("Ingrese ID del cliente: "))
        cliente = next((c for c in clientes if c["id"] == id_cliente), None)
        if not cliente:
            print("Cliente no encontrado.")
            return

        productos_vendidos = []
        total = 0

        while True:
            id_producto = int(input("Ingrese ID del producto (0 para terminar): "))
            if id_producto == 0:
                break

            producto = next((p for p in productos if p["id"] == id_producto), None)
            if not producto:
                print("Producto no encontrado.")
                continue

            cantidad = int(input("Cantidad: "))
            if cantidad > producto["stock"]:
                print("Stock insuficiente.")
                continue

            # Actualizar stock y calcular subtotal
            producto["stock"] -= cantidad
            subtotal = producto["precio"] * cantidad
            total += subtotal
            productos_vendidos.append({"nombre": producto["nombre"], "cantidad": cantidad, "subtotal": subtotal})

        if total == 0:
            print("No se registraron productos.")
            return

        metodo_pago = input("Método de pago (efectivo/tarjeta/transferencia): ").lower()

        venta = {
            "id": len(ventas) + 1,
            "cliente_id": id_cliente,
            "fecha": str(datetime.date.today()),
            "productos": productos_vendidos,
            "total": total,
            "pago": metodo_pago
        }

        ventas.append(venta)
        cliente["historial"].append(venta["id"])
        print("Venta registrada exitosamente. Total: $", total)

    except ValueError:
        print("Error: debe ingresar un número válido.")
    except Exception as e:
        print("Error al registrar la venta:", e)


def alerta_stock_bajo():
    """Muestra productos con stock menor a 5 unidades"""
    print("\nProductos con stock bajo:")
    bajos = [p for p in productos if p["stock"] < 5]
    if bajos:
        for p in bajos:
            print(f"- {p['nombre']} | Stock: {p['stock']}")
    else:
        print("No hay productos con stock bajo.")


def consulta_precio():
    """Busca producto por nombre y muestra su precio"""
    nombre = input("Ingrese nombre del producto: ").strip().lower()

    # Validar que el usuario haya ingresado algo
    if not nombre:
        print("Error: debe ingresar un nombre válido.")
        return

    # Buscar el producto
    encontrado = next((p for p in productos if nombre in p["nombre"].lower()), None)
    if encontrado:
        print(f"El precio de {encontrado['nombre']} es ${encontrado['precio']}")
    else:
        print("Producto no encontrado.")


def actualizar_producto():
    """Permite modificar datos de un producto existente"""
    try:
        id_prod = int(input("Ingrese ID del producto a actualizar: "))
        producto = next((p for p in productos if p["id"] == id_prod), None)
        if not producto:
            print("Producto no encontrado.")
            return

        print("Deje en blanco si no desea cambiar un campo.")
        nuevo_precio = input("Nuevo precio: ")
        nuevo_stock = input("Nuevo stock: ")

        if nuevo_precio:
            producto["precio"] = float(nuevo_precio)
        if nuevo_stock:
            producto["stock"] = int(nuevo_stock)

        print("Producto actualizado correctamente.")
    except ValueError:
        print("Error: valor numérico inválido.")
    except Exception as e:
        print("Error al actualizar producto:", e)


def estadisticas():
    """Muestra estadísticas básicas"""
    print("\n--- Estadísticas ---")
    if not ventas:
        print("Aún no hay ventas registradas.")
        return

    # Productos más vendidos
    contador = {}
    for v in ventas:
        for item in v["productos"]:
            contador[item["nombre"]] = contador.get(item["nombre"], 0) + item["cantidad"]
    mas_vendidos = sorted(contador.items(), key=lambda x: x[1], reverse=True)

    print("\nProductos más vendidos:")
    for nombre, cantidad in mas_vendidos[:3]:
        print(f"- {nombre}: {cantidad} unidades")

    # Clientes más frecuentes
    contador_clientes = {}
    for v in ventas:
        contador_clientes[v["cliente_id"]] = contador_clientes.get(v["cliente_id"], 0) + 1

    frecuentes = sorted(contador_clientes.items(), key=lambda x: x[1], reverse=True)
    print("\nClientes más frecuentes:")
    for cid, cant in frecuentes[:3]:
        cliente = next(c for c in clientes if c["id"] == cid)
        print(f"- {cliente['nombre']}: {cant} compras")

def expotar_datos():
    """
    Exporta una lista de listas a un archivo CSV.
    """
    nombre_archivo =  str(datetime.date.today()) + "_forrajeria_productos.csv"
    datos = productos

    if not datos:
        print("No hay datos para exportar.")
        return

    # Obtener los nombres de las columnas
    encabezados = list(datos[0].keys())

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            # Escribir encabezados
            archivo.write(",".join(encabezados) + "\n")

            # Escribir cada fila
            for fila in datos:
                valores = []
                for clave in encabezados:
                    valor = str(fila.get(clave, ""))

                    # Escapar comas o comillas si es necesario
                    if "," in valor or '"' in valor:
                        valor = '"' + valor.replace('"', '""') + '"'

                    valores.append(valor)

                archivo.write(",".join(valores) + "\n")

        print(f"✅ Archivo '{nombre_archivo}' exportado correctamente.")

    except Exception as e:
        print(f"Error al exportar: {e}")

# --------------------------
# Menú principal
# --------------------------
def menu():
    while True:
        print("\n====== MENÚ PRINCIPAL ======")
        print("1. Filtrar productos por tipo de animal")
        print("2. Aplicar descuentos")
        print("3. Registrar venta")
        print("4. Mostrar alerta de stock bajo")
        print("5. Consulta rápida de precios")
        print("6. Actualizar información de producto")
        print("7. Ver estadísticas")
        print("8. Agregar o eliminar productos")
        print("9. Exportar datos a archivo Excel")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_productos_por_animal()
        elif opcion == "2":
            aplicar_descuento()
        elif opcion == "3":
            registrar_venta()
        elif opcion == "4":
            alerta_stock_bajo()
        elif opcion == "5":
            consulta_precio()
        elif opcion == "6":
            actualizar_producto()
        elif opcion == "7":
            estadisticas()
        elif opcion == "8":
            gestionar_productos()
        elif opcion == '9':
            expotar_datos()
        elif opcion == "0":
            print("Saliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


# --------------------------
# Inicio del programa
# --------------------------
menu()