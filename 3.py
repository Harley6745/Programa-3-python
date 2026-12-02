# Programa 3: Control de inventario y reabastecimiento
# Formato matriz: [Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]

# Matriz con 5 articulos
inventario = [
    ["A001", "Cuaderno", 5, 10],
    ["A002", "Lapiz", 20, 15],
    ["A003", "Borrador", 2, 8],
    ["A004", "Regla", 12, 12],
    ["A005", "Colores", 3, 20],
]

def cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para cada articulo.
    Si el stock actual es menor que el minimo, se pide la diferencia.
    Si es mayor o igual, se pide cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Salida: Mostrar lista con el nombre de cada articulo y la cantidad exacta a solicitar
print("=== ARTICULOS QUE NECESITAN REABASTECIMIENTO ===")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{nombre} (Codigo: {codigo}) - Cantidad a pedir: {cantidad}")

print("===============================================")
