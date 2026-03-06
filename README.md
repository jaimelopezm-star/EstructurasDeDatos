# Estructuras de Datos

## Descripción

Repositorio con implementaciones de estructuras de datos en **Python**, **C** y **Java**, parte del documento académico "Estructuras de Datos: Fundamentos, Clasificación, Implementación y Análisis Comparativo".

## Estructura del Repositorio

```
├── 01_arrays/          # Arrays y listas dinámicas
├── 02_listas_enlazadas/# Listas simple, doble y circular
├── 03_pilas/           # Stack (LIFO) y aplicaciones
├── 04_colas/           # Queue (FIFO) y cola circular
├── 05_arboles_bst/     # Árbol Binario de Búsqueda
├── 06_arboles_avl/     # Árbol AVL auto-balanceado
├── 07_grafos/          # Grafos, DFS, BFS
└── 08_tablas_hash/     # Hash Table con encadenamiento
```

Cada carpeta contiene implementaciones en 3 lenguajes:
- `*.py` - Python
- `*.c` - C
- `*.java` - Java

## Complejidades

| Estructura | Acceso | Búsqueda | Inserción | Eliminación |
|------------|--------|----------|-----------|-------------|
| Array | O(1) | O(n) | O(n) | O(n) |
| Lista Enlazada | O(n) | O(n) | O(1) | O(1) |
| Pila/Cola | O(n) | O(n) | O(1) | O(1) |
| Hash Table | N/A | O(1) | O(1) | O(1) |
| Árbol BST | O(h) | O(h) | O(h) | O(h) |
| Árbol AVL | O(log n) | O(log n) | O(log n) | O(log n) |

## Uso

### Python
```bash
cd 01_arrays
python arrays.py
```

### C
```bash
cd 01_arrays
gcc -o arrays arrays.c
./arrays
```

### Java
```bash
cd 01_arrays
javac DynamicArray.java
java DynamicArray
```

## Referencias

- Cormen, T. H., et al. (2009). *Introduction to Algorithms*. MIT Press.
- Sedgewick, R. (2011). *Algorithms*. Addison-Wesley.
- Knuth, D. E. (1997). *The Art of Computer Programming*.

## Licencia

Uso académico - Maestría en Desarrollo Seguro de Software
