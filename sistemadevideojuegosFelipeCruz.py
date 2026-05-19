# ============================================
# SISTEMA DE GESTIÓN DE TIENDA DE VIDEOJUEGOS
# ============================================

# ----------------------------
# Datos iniciales
# ----------------------------

videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10,
        "vendidos": 0
    },
    "VG002": {
        "nombre": "Zelda: Breath of the Wild",
        "plataforma": "Nintendo Switch",
        "precio": 220000,
        "cantidad": 5,
        "vendidos": 0
    },
    "VG003": {
        "nombre": "Forza Horizon 5",
        "plataforma": "Xbox Series X",
        "precio": 210000,
        "cantidad": 8,
        "vendidos": 0
    }
}

# Lista para guardar historial de ventas
historial_ventas = []


# ----------------------------
# Función agregar videojuego
# ----------------------------

def agregar_videojuego(videojuegos):

    print("\n=== AGREGAR VIDEOJUEGO ===")

    codigo = input("Ingrese código: ").upper()

    if codigo in videojuegos:
        print(":( Error: El código ya existe.")
        return

    nombre = input("Ingrese nombre del videojuego: ")
    plataforma = input("Ingrese plataforma: ")

    try:
        precio = float(input("Ingrese precio: "))
        cantidad = int(input("Ingrese cantidad: "))

        if precio <= 0 or cantidad <= 0:
            print(":( Precio y cantidad deben ser mayores a cero.")
            return

        videojuegos[codigo] = {
            "nombre": nombre,
            "plataforma": plataforma,
            "precio": precio,
            "cantidad": cantidad,
            "vendidos": 0
        }

        print(":) Videojuego agregado correctamente.")

    except ValueError:
        print(":( Error: Datos inválidos.")


# ----------------------------
# Mostrar inventario
# ----------------------------

def mostrar_inventario(videojuegos):

    print("\n=== INVENTARIO ===")

    if len(videojuegos) == 0:
        print("No hay videojuegos registrados.")
        return

    for codigo, datos in videojuegos.items():

        print(f"""
Código: {codigo}
Nombre: {datos['nombre']}
Plataforma: {datos['plataforma']}
Precio: ${datos['precio']:,.0f}
Cantidad: {datos['cantidad']}
Vendidos: {datos['vendidos']}
----------------------------------------
""")


# ----------------------------
# Buscar videojuego
# ----------------------------

def buscar_videojuego(videojuegos):

    print("\n=== BUSCAR VIDEOJUEGO ===")

    codigo = input("Ingrese código: ").upper()

    if codigo in videojuegos:

        datos = videojuegos[codigo]

        print(f"""
Código: {codigo}
Nombre: {datos['nombre']}
Plataforma: {datos['plataforma']}
Precio: ${datos['precio']:,.0f}
Cantidad: {datos['cantidad']}
Vendidos: {datos['vendidos']}
""")

    else:
        print(":( Videojuego no encontrado.")


# ----------------------------
# Actualizar precio
# ----------------------------

def actualizar_precio(videojuegos):

    print("\n=== ACTUALIZAR PRECIO ===")

    codigo = input("Ingrese código del videojuego: ").upper()

    if codigo not in videojuegos:
        print(":( El videojuego no existe.")
        return

    try:
        nuevo_precio = float(input("Ingrese nuevo precio: "))

        if nuevo_precio <= 0:
            print(":( El precio debe ser mayor a cero.")
            return

        videojuegos[codigo]["precio"] = nuevo_precio

        print(":) Precio actualizado correctamente.")

    except ValueError:
        print(":( Error: Precio inválido.")


# ----------------------------
# Registrar venta
# ----------------------------

def registrar_venta(videojuegos):

    print("\n=== REGISTRAR VENTA ===")

    codigo = input("Ingrese código del videojuego: ").upper()

    if codigo not in videojuegos:
        print(":( El videojuego no existe.")
        return

    try:
        cantidad_vender = int(input("Ingrese cantidad a vender: "))

        if cantidad_vender <= 0:
            print("La cantidad debe ser mayor a cero.")
            return

        inventario = videojuegos[codigo]["cantidad"]

        if cantidad_vender > inventario:
            print("No hay suficiente inventario.")
            return

        precio = videojuegos[codigo]["precio"]
        nombre = videojuegos[codigo]["nombre"]

        subtotal = precio * cantidad_vender

        # Descuento del 10%
        descuento = 0

        if subtotal > 500000:
            descuento = subtotal * 0.10

        total = subtotal - descuento

        # Actualizar inventario
        videojuegos[codigo]["cantidad"] -= cantidad_vender

        # Actualizar vendidos
        videojuegos[codigo]["vendidos"] += cantidad_vender

        # Guardar historial
        venta = {
            "codigo": codigo,
            "nombre": nombre,
            "cantidad": cantidad_vender,
            "total": total
        }

        historial_ventas.append(venta)

        # Factura
        print("\n========== FACTURA ==========")
        print(f"Juego: {nombre}")
        print(f"Precio unitario: ${precio:,.0f}")
        print(f"Cantidad: {cantidad_vender}")
        print(f"Subtotal: ${subtotal:,.0f}")

        if descuento > 0:
            print(f"Descuento 10%: -${descuento:,.0f}")

        print(f"TOTAL: ${total:,.0f}")
        print("=============================")

    except ValueError:
        print("Error: Cantidad inválida.")


# ----------------------------
# Mostrar estadísticas
# ----------------------------

def mostrar_estadisticas(videojuegos):

    print("\n=== ESTADÍSTICAS ===")

    if len(videojuegos) == 0:
        print("No hay videojuegos registrados.")
        return

    total_juegos = len(videojuegos)

    valor_total = 0
    suma_precios = 0

    juego_costoso = None
    mayor_cantidad = None
    mas_vendido = None

    for codigo, datos in videojuegos.items():

        valor_total += datos["precio"] * datos["cantidad"]
        suma_precios += datos["precio"]

        # Juego más costoso
        if juego_costoso is None or datos["precio"] > juego_costoso["precio"]:
            juego_costoso = datos

        # Mayor cantidad disponible
        if mayor_cantidad is None or datos["cantidad"] > mayor_cantidad["cantidad"]:
            mayor_cantidad = datos

        # Más vendido
        if mas_vendido is None or datos["vendidos"] > mas_vendido["vendidos"]:
            mas_vendido = datos

    promedio = suma_precios / total_juegos

    print(f"Total de videojuegos: {total_juegos}")
    print(f"Valor total inventario: ${valor_total:,.0f}")
    print(f"Promedio de precios: ${promedio:,.0f}")

    print(f"\n Juego más costoso: {juego_costoso['nombre']}")
    print(f"\nPrecio: ${juego_costoso['precio']:,.0f}")

    print(f"\n Mayor cantidad disponible: {mayor_cantidad['nombre']}")
    print(f"\nCantidad: {mayor_cantidad['cantidad']}")

    print(f"\n Juego más vendido: {mas_vendido['nombre']}")
    print(f"Vendidos: {mas_vendido['vendidos']}")


# ----------------------------
# Eliminar videojuego
# ----------------------------

def eliminar_videojuego(videojuegos):

    print("\n=== ELIMINAR VIDEOJUEGO ===")

    codigo = input("Ingrese código: ").upper()

    if codigo in videojuegos:

        del videojuegos[codigo]

        print("Videojuego eliminado correctamente.")

    else:
        print("El videojuego no existe.")


# ----------------------------
# Buscar por plataforma
# ----------------------------

def buscar_por_plataforma(videojuegos):

    print("\n=== BUSCAR POR PLATAFORMA ===")

    plataforma = input("Ingrese plataforma: ").lower()

    encontrados = False

    for codigo, datos in videojuegos.items():

        if datos["plataforma"].lower() == plataforma:

            print(f"""
Código: {codigo}
Nombre: {datos['nombre']}
Precio: ${datos['precio']:,.0f}
Cantidad: {datos['cantidad']}
----------------------------
""")
            encontrados = True

    if not encontrados:
        print("No se encontraron videojuegos.")


# ----------------------------
# Inventario bajo
# ----------------------------

def inventario_bajo(videojuegos):

    print("\n=== INVENTARIO BAJO ===")

    encontrado = False

    for codigo, datos in videojuegos.items():

        if datos["cantidad"] < 3:

            print(f"""
Código: {codigo}
Nombre: {datos['nombre']}
Cantidad: {datos['cantidad']}
----------------------------
""")

            encontrado = True

    if not encontrado:
        print("✅ No hay videojuegos con inventario bajo.")


# ----------------------------
# Mostrar historial ventas
# ----------------------------

def mostrar_historial():

    print("\n=== HISTORIAL DE VENTAS ===")

    if len(historial_ventas) == 0:
        print("No hay ventas registradas.")
        return

    for venta in historial_ventas:

        print(f"""
Juego: {venta['nombre']}
Código: {venta['codigo']}
Cantidad: {venta['cantidad']}
Total: ${venta['total']:,.0f}
----------------------------
""")


# ----------------------------
# Menú principal
# ----------------------------

def menu():

    while True:

        print("""
===== TIENDA DE VIDEOJUEGOS =====

1. Agregar videojuego
2. Mostrar inventario
3. Buscar videojuego por código
4. Actualizar precio
5. Registrar venta
6. Mostrar estadísticas
7. Eliminar videojuego
8. Buscar por plataforma
9. Mostrar inventario bajo
10. Historial de ventas
11. Salir
""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_videojuego(videojuegos)

        elif opcion == "2":
            mostrar_inventario(videojuegos)

        elif opcion == "3":
            buscar_videojuego(videojuegos)

        elif opcion == "4":
            actualizar_precio(videojuegos)

        elif opcion == "5":
            registrar_venta(videojuegos)

        elif opcion == "6":
            mostrar_estadisticas(videojuegos)

        elif opcion == "7":
            eliminar_videojuego(videojuegos)

        elif opcion == "8":
            buscar_por_plataforma(videojuegos)

        elif opcion == "9":
            inventario_bajo(videojuegos)

        elif opcion == "10":
            mostrar_historial()

        elif opcion == "11":
            print("👋 Gracias por usar el sistema.")
            break

        else:
            print("❌ Opción inválida.")


# ----------------------------
# Ejecutar programa
# ----------------------------

menu()