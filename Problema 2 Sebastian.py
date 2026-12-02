# Solución Problema 2 - Fase 5 Evaluación Final POA
# Curso: Fundamentos de Programación - Código 213022
# Estudiante: Juan Sebastián Quintero Sánchez
# Grupo: 213022_365

# Definición de constantes de la promoción
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 15000
DESCUENTO = 0.15

# Matriz (lista de listas) con al menos 6 productos de diferentes categorías
# Formato: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Jugo natural", "Bebidas", 18000],
    ["Agua embotellada", "Bebidas", 8000],
    ["Hamburguesa", "Platos fuertes", 22000],
    ["Ensalada César", "Platos fuertes", 16000],
    ["Brownie", "Postres", 12000],
    ["Café americano", "Bebidas", 7000],
    ["Pizza personal", "Platos fuertes", 19000]
]

def calcular_precio_final(categoria, precio_base):
    """
    Función que calcula el precio final de un producto.
    Aplica 15% de descuento solo si pertenece a la categoría objetivo
    y el precio base es mayor al umbral establecido.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final

# Encabezado del informe
print("=" * 60)
print("INFORME DE MENÚ CON PROMOCIÓN")
print("=" * 60)
print(f"{'Producto':<25} {'Precio Base':>15} {'Precio Final':>15}")
print("-" * 60)

# Recorrido de la matriz y cálculo del precio final
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print(f"{nombre:<25} {precio_base:>15,.0f} {precio_final:>15,.0f}")

print("=" * 60)
print("Fin del informe")