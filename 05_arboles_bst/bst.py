"""
Árbol Binario de Búsqueda (BST) - Estructuras de Datos


Complejidades (caso promedio):
- Búsqueda: O(log n)
- Inserción: O(log n)
- Eliminación: O(log n)

Peor caso (árbol degenerado): O(n)
"""


class TreeNode:
    """Nodo de árbol binario."""
    __slots__ = ['valor', 'izquierdo', 'derecho']
    
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


class BST:
    """Árbol Binario de Búsqueda."""
    
    def __init__(self):
        self.raiz = None
    
    def insertar(self, valor):
        """Insertar valor - O(log n) promedio, O(n) peor caso."""
        if self.raiz is None:
            self.raiz = TreeNode(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)
    
    def _insertar_recursivo(self, nodo, valor):
        if valor < nodo.valor:
            if nodo.izquierdo is None:
                nodo.izquierdo = TreeNode(valor)
            else:
                self._insertar_recursivo(nodo.izquierdo, valor)
        else:
            if nodo.derecho is None:
                nodo.derecho = TreeNode(valor)
            else:
                self._insertar_recursivo(nodo.derecho, valor)
    
    def buscar(self, valor) -> bool:
        """Buscar valor - O(log n) promedio."""
        return self._buscar_recursivo(self.raiz, valor)
    
    def _buscar_recursivo(self, nodo, valor) -> bool:
        if nodo is None:
            return False
        if valor == nodo.valor:
            return True
        elif valor < nodo.valor:
            return self._buscar_recursivo(nodo.izquierdo, valor)
        else:
            return self._buscar_recursivo(nodo.derecho, valor)
    
    def eliminar(self, valor):
        """Eliminar valor - O(log n) promedio."""
        self.raiz = self._eliminar_recursivo(self.raiz, valor)
    
    def _eliminar_recursivo(self, nodo, valor):
        if nodo is None:
            return None
        
        if valor < nodo.valor:
            nodo.izquierdo = self._eliminar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, valor)
        else:
            # Nodo encontrado - tres casos
            
            # Caso 1: Nodo sin hijos
            if nodo.izquierdo is None and nodo.derecho is None:
                return None
            
            # Caso 2: Un solo hijo
            if nodo.izquierdo is None:
                return nodo.derecho
            if nodo.derecho is None:
                return nodo.izquierdo
            
            # Caso 3: Dos hijos - encontrar sucesor inorden
            sucesor = self._min_nodo(nodo.derecho)
            nodo.valor = sucesor.valor
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, sucesor.valor)
        
        return nodo
    
    def _min_nodo(self, nodo):
        """Encontrar nodo con valor mínimo."""
        actual = nodo
        while actual.izquierdo:
            actual = actual.izquierdo
        return actual
    
    def minimo(self):
        """Obtener valor mínimo - O(log n)."""
        if self.raiz is None:
            raise ValueError("Árbol vacío")
        return self._min_nodo(self.raiz).valor
    
    def maximo(self):
        """Obtener valor máximo - O(log n)."""
        if self.raiz is None:
            raise ValueError("Árbol vacío")
        actual = self.raiz
        while actual.derecho:
            actual = actual.derecho
        return actual.valor
    
    # === RECORRIDOS ===
    
    def inorden(self):
        """
        Recorrido Inorden: Izquierdo -> Raíz -> Derecho
        Produce elementos ordenados en BST.
        """
        resultado = []
        self._inorden(self.raiz, resultado)
        return resultado
    
    def _inorden(self, nodo, resultado):
        if nodo:
            self._inorden(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden(nodo.derecho, resultado)
    
    def preorden(self):
        """
        Recorrido Preorden: Raíz -> Izquierdo -> Derecho
        Útil para serialización.
        """
        resultado = []
        self._preorden(self.raiz, resultado)
        return resultado
    
    def _preorden(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.valor)
            self._preorden(nodo.izquierdo, resultado)
            self._preorden(nodo.derecho, resultado)
    
    def postorden(self):
        """
        Recorrido Postorden: Izquierdo -> Derecho -> Raíz
        Útil para eliminación de árbol.
        """
        resultado = []
        self._postorden(self.raiz, resultado)
        return resultado
    
    def _postorden(self, nodo, resultado):
        if nodo:
            self._postorden(nodo.izquierdo, resultado)
            self._postorden(nodo.derecho, resultado)
            resultado.append(nodo.valor)
    
    def por_niveles(self):
        """
        Recorrido por niveles (BFS).
        Visita nodos nivel por nivel.
        """
        if self.raiz is None:
            return []
        
        from collections import deque
        resultado = []
        cola = deque([self.raiz])
        
        while cola:
            nodo = cola.popleft()
            resultado.append(nodo.valor)
            
            if nodo.izquierdo:
                cola.append(nodo.izquierdo)
            if nodo.derecho:
                cola.append(nodo.derecho)
        
        return resultado
    
    def altura(self) -> int:
        """Calcular altura del árbol - O(n)."""
        return self._altura(self.raiz)
    
    def _altura(self, nodo) -> int:
        if nodo is None:
            return -1
        return 1 + max(self._altura(nodo.izquierdo), self._altura(nodo.derecho))
    
    def es_valido(self) -> bool:
        """Verificar si el árbol cumple propiedad BST."""
        return self._es_valido(self.raiz, float('-inf'), float('inf'))
    
    def _es_valido(self, nodo, minimo, maximo) -> bool:
        if nodo is None:
            return True
        
        if nodo.valor <= minimo or nodo.valor >= maximo:
            return False
        
        return (self._es_valido(nodo.izquierdo, minimo, nodo.valor) and
                self._es_valido(nodo.derecho, nodo.valor, maximo))
    
    def __len__(self):
        return self._contar(self.raiz)
    
    def _contar(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._contar(nodo.izquierdo) + self._contar(nodo.derecho)


def construir_bst_balanceado(lista_ordenada):
    """
    Construir BST balanceado desde lista ordenada.
    
    Complejidad: O(n)
    """
    def construir(inicio, fin):
        if inicio > fin:
            return None
        
        medio = (inicio + fin) // 2
        nodo = TreeNode(lista_ordenada[medio])
        nodo.izquierdo = construir(inicio, medio - 1)
        nodo.derecho = construir(medio + 1, fin)
        return nodo
    
    arbol = BST()
    arbol.raiz = construir(0, len(lista_ordenada) - 1)
    return arbol


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Árbol Binario de Búsqueda (BST)")
    print("=" * 50)
    
    bst = BST()
    valores = [50, 30, 70, 20, 40, 60, 80]
    
    print(f"Insertando: {valores}")
    for v in valores:
        bst.insertar(v)
    
    print(f"\n{'Estructura del árbol:'}")
    print("""
           50
         /    \\
       30      70
      /  \\    /  \\
    20   40  60   80
    """)
    
    print("=" * 50)
    print("RECORRIDOS")
    print("=" * 50)
    
    print(f"Inorden (ordenado):    {bst.inorden()}")
    print(f"Preorden (raíz primero): {bst.preorden()}")
    print(f"Postorden (raíz último): {bst.postorden()}")
    print(f"Por niveles (BFS):     {bst.por_niveles()}")
    
    print("\n" + "=" * 50)
    print("OPERACIONES")
    print("=" * 50)
    
    print(f"Buscar 40: {bst.buscar(40)}")
    print(f"Buscar 45: {bst.buscar(45)}")
    print(f"Mínimo: {bst.minimo()}")
    print(f"Máximo: {bst.maximo()}")
    print(f"Altura: {bst.altura()}")
    print(f"Elementos: {len(bst)}")
    print(f"Es BST válido: {bst.es_valido()}")
    
    print("\n" + "=" * 50)
    print("ELIMINACIÓN")
    print("=" * 50)
    
    print("Eliminando 30 (nodo con dos hijos)...")
    bst.eliminar(30)
    print(f"Inorden después de eliminar 30: {bst.inorden()}")
    
    print("\n" + "=" * 50)
    print("BST BALANCEADO DESDE LISTA")
    print("=" * 50)
    
    lista = [1, 2, 3, 4, 5, 6, 7]
    bst_balanceado = construir_bst_balanceado(lista)
    print(f"Lista ordenada: {lista}")
    print(f"Altura del árbol balanceado: {bst_balanceado.altura()}")
    print(f"Recorrido inorden: {bst_balanceado.inorden()}")
