"""
Árbol AVL - Estructuras de Datos


Árbol BST auto-balanceado con factor de balance máximo de 1.
Inventado por Adelson-Velsky y Landis (1962).

Complejidades GARANTIZADAS:
- Búsqueda: O(log n)
- Inserción: O(log n)
- Eliminación: O(log n)
"""


class AVLNode:
    """Nodo AVL con altura almacenada."""
    __slots__ = ['valor', 'izquierdo', 'derecho', 'altura']
    
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None
        self.altura = 1  # Nodo nuevo tiene altura 1


class AVLTree:
    """Árbol AVL auto-balanceado."""
    
    def __init__(self):
        self.raiz = None
    
    def _altura(self, nodo) -> int:
        """Obtener altura de nodo (0 si None)."""
        return nodo.altura if nodo else 0
    
    def _factor_balance(self, nodo) -> int:
        """
        Calcular factor de balance.
        
        balance > 0: Pesado a la izquierda
        balance < 0: Pesado a la derecha
        """
        if nodo is None:
            return 0
        return self._altura(nodo.izquierdo) - self._altura(nodo.derecho)
    
    def _actualizar_altura(self, nodo):
        """Actualizar altura basándose en hijos."""
        nodo.altura = 1 + max(self._altura(nodo.izquierdo), 
                              self._altura(nodo.derecho))
    
    def _rotar_derecha(self, y):
        """
        Rotación a la derecha.
        
            y                x
           / \              / \
          x   T3    -->    T1  y
         / \                  / \
        T1  T2              T2  T3
        """
        x = y.izquierdo
        T2 = x.derecho
        
        # Realizar rotación
        x.derecho = y
        y.izquierdo = T2
        
        # Actualizar alturas (y primero, luego x)
        self._actualizar_altura(y)
        self._actualizar_altura(x)
        
        return x  # Nueva raíz
    
    def _rotar_izquierda(self, x):
        """
        Rotación a la izquierda.
        
          x                  y
         / \                / \
        T1  y      -->     x   T3
           / \            / \
          T2  T3        T1  T2
        """
        y = x.derecho
        T2 = y.izquierdo
        
        # Realizar rotación
        y.izquierdo = x
        x.derecho = T2
        
        # Actualizar alturas
        self._actualizar_altura(x)
        self._actualizar_altura(y)
        
        return y  # Nueva raíz
    
    def insertar(self, valor):
        """Insertar valor manteniendo balance AVL."""
        self.raiz = self._insertar(self.raiz, valor)
    
    def _insertar(self, nodo, valor):
        # 1. Inserción BST estándar
        if nodo is None:
            return AVLNode(valor)
        
        if valor < nodo.valor:
            nodo.izquierdo = self._insertar(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self._insertar(nodo.derecho, valor)
        else:
            return nodo  # Duplicados no permitidos
        
        # 2. Actualizar altura
        self._actualizar_altura(nodo)
        
        # 3. Obtener factor de balance
        balance = self._factor_balance(nodo)
        
        # 4. Rebalancear si es necesario (4 casos)
        
        # Caso Izquierda-Izquierda (LL)
        if balance > 1 and valor < nodo.izquierdo.valor:
            return self._rotar_derecha(nodo)
        
        # Caso Derecha-Derecha (RR)
        if balance < -1 and valor > nodo.derecho.valor:
            return self._rotar_izquierda(nodo)
        
        # Caso Izquierda-Derecha (LR)
        if balance > 1 and valor > nodo.izquierdo.valor:
            nodo.izquierdo = self._rotar_izquierda(nodo.izquierdo)
            return self._rotar_derecha(nodo)
        
        # Caso Derecha-Izquierda (RL)
        if balance < -1 and valor < nodo.derecho.valor:
            nodo.derecho = self._rotar_derecha(nodo.derecho)
            return self._rotar_izquierda(nodo)
        
        return nodo
    
    def eliminar(self, valor):
        """Eliminar valor manteniendo balance AVL."""
        self.raiz = self._eliminar(self.raiz, valor)
    
    def _eliminar(self, nodo, valor):
        # 1. Eliminación BST estándar
        if nodo is None:
            return None
        
        if valor < nodo.valor:
            nodo.izquierdo = self._eliminar(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self._eliminar(nodo.derecho, valor)
        else:
            # Nodo encontrado
            if nodo.izquierdo is None:
                return nodo.derecho
            elif nodo.derecho is None:
                return nodo.izquierdo
            
            # Dos hijos: obtener sucesor inorden
            sucesor = self._min_nodo(nodo.derecho)
            nodo.valor = sucesor.valor
            nodo.derecho = self._eliminar(nodo.derecho, sucesor.valor)
        
        if nodo is None:
            return None
        
        # 2. Actualizar altura
        self._actualizar_altura(nodo)
        
        # 3. Obtener factor de balance
        balance = self._factor_balance(nodo)
        
        # 4. Rebalancear si es necesario
        
        # Izquierda-Izquierda
        if balance > 1 and self._factor_balance(nodo.izquierdo) >= 0:
            return self._rotar_derecha(nodo)
        
        # Izquierda-Derecha
        if balance > 1 and self._factor_balance(nodo.izquierdo) < 0:
            nodo.izquierdo = self._rotar_izquierda(nodo.izquierdo)
            return self._rotar_derecha(nodo)
        
        # Derecha-Derecha
        if balance < -1 and self._factor_balance(nodo.derecho) <= 0:
            return self._rotar_izquierda(nodo)
        
        # Derecha-Izquierda
        if balance < -1 and self._factor_balance(nodo.derecho) > 0:
            nodo.derecho = self._rotar_derecha(nodo.derecho)
            return self._rotar_izquierda(nodo)
        
        return nodo
    
    def _min_nodo(self, nodo):
        """Encontrar nodo con valor mínimo."""
        actual = nodo
        while actual.izquierdo:
            actual = actual.izquierdo
        return actual
    
    def buscar(self, valor) -> bool:
        """Buscar valor - O(log n) garantizado."""
        return self._buscar(self.raiz, valor)
    
    def _buscar(self, nodo, valor) -> bool:
        if nodo is None:
            return False
        if valor == nodo.valor:
            return True
        elif valor < nodo.valor:
            return self._buscar(nodo.izquierdo, valor)
        else:
            return self._buscar(nodo.derecho, valor)
    
    def inorden(self):
        """Recorrido inorden - elementos ordenados."""
        resultado = []
        self._inorden(self.raiz, resultado)
        return resultado
    
    def _inorden(self, nodo, resultado):
        if nodo:
            self._inorden(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden(nodo.derecho, resultado)
    
    def altura(self) -> int:
        """Altura del árbol."""
        return self._altura(self.raiz)
    
    def esta_balanceado(self) -> bool:
        """Verificar si mantiene propiedad AVL."""
        return self._verificar_balance(self.raiz)
    
    def _verificar_balance(self, nodo) -> bool:
        if nodo is None:
            return True
        
        balance = self._factor_balance(nodo)
        if abs(balance) > 1:
            return False
        
        return (self._verificar_balance(nodo.izquierdo) and 
                self._verificar_balance(nodo.derecho))
    
    def imprimir_estructura(self):
        """Imprimir árbol con factores de balance."""
        self._imprimir(self.raiz, "", True)
    
    def _imprimir(self, nodo, prefijo, es_derecho):
        if nodo is None:
            return
        
        print(f"{prefijo}{'└── ' if es_derecho else '├── '}"
              f"{nodo.valor} (h={nodo.altura}, b={self._factor_balance(nodo)})")
        
        nuevo_prefijo = prefijo + ("    " if es_derecho else "│   ")
        self._imprimir(nodo.izquierdo, nuevo_prefijo, False)
        self._imprimir(nodo.derecho, nuevo_prefijo, True)


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Árbol AVL")
    print("=" * 50)
    
    avl = AVLTree()
    
    # Insertar valores que causarían desbalance en BST normal
    valores = [10, 20, 30, 40, 50, 25]
    print(f"Insertando (en orden): {valores}")
    print("En BST normal, esto crearía un árbol degenerado (lista).")
    print("AVL lo mantiene balanceado con rotaciones.\n")
    
    for v in valores:
        avl.insertar(v)
    
    print("Estructura del árbol AVL:")
    print("(h=altura, b=factor_balance)")
    avl.imprimir_estructura()
    
    print(f"\nRecorrido inorden: {avl.inorden()}")
    print(f"Altura del árbol: {avl.altura()}")
    print(f"¿Está balanceado?: {avl.esta_balanceado()}")
    
    print("\n" + "=" * 50)
    print("COMPARACIÓN: 7 elementos en orden")
    print("=" * 50)
    
    avl2 = AVLTree()
    for i in range(1, 8):
        avl2.insertar(i)
    
    print(f"Inserción secuencial 1-7:")
    print(f"  - BST normal tendría altura 6 (degenerado)")
    print(f"  - AVL tiene altura: {avl2.altura()}")
    
    print("\nEstructura:")
    avl2.imprimir_estructura()
    
    print("\n" + "=" * 50)
    print("ELIMINACIÓN")
    print("=" * 50)
    
    print(f"Antes de eliminar: {avl.inorden()}")
    avl.eliminar(20)
    print(f"Después de eliminar 20: {avl.inorden()}")
    print(f"¿Sigue balanceado?: {avl.esta_balanceado()}")
