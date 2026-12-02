# Programa 3: Control de inventario y reabastecimiento

inventario = [
    ["A001", "Cuaderno", 5, 10],
    ["A002", "Lapiz", 20, 15],
    ["A003", "Borrador", 2, 8],
    ["A004", "Regla", 12, 12],
    ["A005", "Colores", 3, 20],
]

def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("=== ARTICULOS QUE NECESITAN REABASTECIMIENTO ===")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{nombre} (Codigo: {codigo}) - Cantidad a pedir: {cantidad}")

print("===============================================")
