# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022) - UNAD
# Problema 3: Reabastecimiento de inventario
# Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo requerido]

# Matriz de inventario con 6 artículos
inventario = [
    ["A001", "Cuaderno", 15, 30],
    ["A002", "Lapicero", 50, 40],
    ["A003", "Borrador", 8, 20],
    ["A004", "Regla", 25, 25],
    ["A005", "Marcador", 3, 15],
    ["A006", "Carpeta", 12, 10],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra la cantidad a pedir de cada artículo."""
    print("=" * 50)
    print("     REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'Código':<8}{'Artículo':<12}{'Actual':>8}{'Mínimo':>8}{'Pedir':>8}")
    print("-" * 50)

    total_pedir = 0
    articulos_a_pedir = 0

    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_pedir = total_pedir + cantidad
        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1

        print(f"{codigo:<8}{nombre:<12}{stock_actual:>8}{stock_minimo:>8}{cantidad:>8}")

    print("-" * 50)
    print(f"Artículos que necesitan reabastecimiento: {articulos_a_pedir}")
    print(f"Total de unidades a pedir: {total_pedir}")
    print("=" * 50)


# Programa principal
mostrar_reporte(inventario)
