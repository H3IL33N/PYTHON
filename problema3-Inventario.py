# Programa: Gestion de inventario y reabastecimiento

# Matriz con la informacion de los articulos
inventario = [
    ["A001", "Arroz", 5, 20],
    ["A002", "Aceite", 12, 10],
    ["A003", "Azucar", 3, 15],
    ["A004", "Leche", 8, 20],
    ["A005", "Cafe", 18, 15]
]

# Funcion para calcular la cantidad a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Mostrar los resultados
print("======================================")
print("  SISTEMA DE GESTION DE INVENTARIO")
print("======================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Producto:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)

print("--------------------------------------")
print("Proceso finalizado.")
