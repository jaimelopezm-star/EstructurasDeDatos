"""
Arrays - Estructuras de Datos

Complejidades:
- Acceso: O(1)
- Búsqueda: O(n)
- Inserción: O(n)
- Eliminación: O(n)
"""

# Python utiliza listas como arreglos dinámicos
# Internamente: PyObject array con over-allocation

def demo_arrays():
    """Demostración de operaciones con arrays en Python."""
    
    # Crear array
    arr = [1, 2, 3, 4, 5]
    print(f"Array inicial: {arr}")
    
    # Acceso O(1)
    elemento = arr[2]
    print(f"Elemento en índice 2: {elemento}")  # 3
    
    # Inserción al final O(1) amortizado
    arr.append(6)
    print(f"Después de append(6): {arr}")
    
    # Inserción intermedia O(n)
    arr.insert(2, 99)
    print(f"Después de insert(2, 99): {arr}")  # [1, 2, 99, 3, 4, 5, 6]
    
    # Slicing (crea nueva lista) O(k) donde k es tamaño del slice
    sub = arr[1:4]
    print(f"Slice [1:4]: {sub}")  # [2, 99, 3]
    
    # Búsqueda O(n)
    if 99 in arr:
        indice = arr.index(99)
        print(f"99 encontrado en índice: {indice}")
    
    # Eliminación O(n)
    arr.remove(99)
    print(f"Después de remove(99): {arr}")
    
    # Eliminar por índice
    del arr[0]
    print(f"Después de del arr[0]: {arr}")
    
    return arr


def busqueda_binaria(arr, objetivo):
    """
    Búsqueda binaria en array ordenado.
    Complejidad: O(log n)
    
    Args:
        arr: Lista ordenada
        objetivo: Elemento a buscar
    
    Returns:
        Índice del elemento o -1 si no existe
    """
    izq, der = 0, len(arr) - 1
    
    while izq <= der:
        medio = (izq + der) // 2
        
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    
    return -1


def merge_sort(arr):
    """
    Ordenamiento Merge Sort.
    Complejidad: O(n log n)
    """
    if len(arr) <= 1:
        return arr
    
    medio = len(arr) // 2
    izq = merge_sort(arr[:medio])
    der = merge_sort(arr[medio:])
    
    return merge(izq, der)


def merge(izq, der):
    """Combinar dos arrays ordenados."""
    resultado = []
    i = j = 0
    
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Arrays en Python")
    print("=" * 50)
    
    demo_arrays()
    
    print("\n" + "=" * 50)
    print("DEMO: Búsqueda Binaria")
    print("=" * 50)
    
    arr_ordenado = [1, 3, 5, 7, 9, 11, 13, 15]
    print(f"Array ordenado: {arr_ordenado}")
    
    objetivo = 7
    indice = busqueda_binaria(arr_ordenado, objetivo)
    print(f"Buscar {objetivo}: índice {indice}")
    
    objetivo = 6
    indice = busqueda_binaria(arr_ordenado, objetivo)
    print(f"Buscar {objetivo}: índice {indice} (no encontrado)")
    
    print("\n" + "=" * 50)
    print("DEMO: Merge Sort")
    print("=" * 50)
    
    arr_desordenado = [64, 34, 25, 12, 22, 11, 90]
    print(f"Array original: {arr_desordenado}")
    arr_ordenado = merge_sort(arr_desordenado)
    print(f"Array ordenado: {arr_ordenado}")
