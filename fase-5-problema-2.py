menu = [
    ["Hamburguesa", "Comida Rapida", 22000],
    ["Pizza Personal", "Comida Rapida", 15000],
    ["Perro Caliente", "Comida Rapida", 20000],
    ["Jugo Natural", "Bebida", 8000],
    ["Gaseosa", "Bebida", 7000],
    ["Ensalada", "Saludable", 4000]
]

# Calcular precios de los productos
def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Descuento 15% si cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * 0.85
    else:
        precio_final = precio_base

    return precio_final

# Condiciones a cumplir
categoria_objetivo = "Comida Rapida"
umbral = 18000

# Salida
print("=== MENÚ ===\n")

for producto in menu:
    nombre = producto[0]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        producto,
        categoria_objetivo,
        umbral
    )

    print("Producto:", nombre)
    print("Precio Base: $", precio_base)
    print("Precio Final: $",precio_final)
    print("---------------------------")