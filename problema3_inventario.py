
# Programa para identificar los articulos que necesitan reabastecimiento

# Funcion para calcular la cantidad que se debe solicitar
def calcular_cantidad(stock_minimo, stock_actual):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz con la informacion de los cinco articulos
# [Codigo, Nombre, Stock actual, Stock minimo requerido]

inventario = [
    [101, "Cuadernos", 20, 30],
    [102, "Lapices", 50, 40],
    [103, "Borradores", 10, 25],
    [104, "Reglas", 15, 15],
    [105, "Marcadores", 8, 20]
]


# Recorrer la matriz y mostrar los resultados

print("======================================")
print("          REPORTE DE INVENTARIO")
print("======================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_solicitar = calcular_cantidad(
        stock_minimo, stock_actual
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_solicitar)

print("--------------------------------------")
print("Fin del reporte de inventario.")
