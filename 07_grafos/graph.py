"""
Grafos - Estructuras de Datos


Implementación de grafo con lista de adyacencia.
Incluye: DFS, BFS, Dijkstra, detección de ciclos.

Complejidades:
- DFS/BFS: O(V + E)
- Dijkstra: O((V + E) log V) con heap
"""

from collections import defaultdict, deque
import heapq


class Grafo:
    """
    Grafo dirigido con pesos usando lista de adyacencia.
    
    Representación: dict de dict
    graph[u][v] = peso de arista u -> v
    """
    
    def __init__(self, dirigido=True):
        self.adyacencia = defaultdict(dict)
        self.dirigido = dirigido
    
    def agregar_vertice(self, v):
        """Agregar vértice aislado."""
        if v not in self.adyacencia:
            self.adyacencia[v] = {}
    
    def agregar_arista(self, u, v, peso=1):
        """Agregar arista con peso (default 1)."""
        self.adyacencia[u][v] = peso
        if not self.dirigido:
            self.adyacencia[v][u] = peso
        else:
            # Asegurar que v existe en el grafo
            if v not in self.adyacencia:
                self.adyacencia[v] = {}
    
    def eliminar_arista(self, u, v):
        """Eliminar arista u -> v."""
        if u in self.adyacencia and v in self.adyacencia[u]:
            del self.adyacencia[u][v]
            if not self.dirigido:
                del self.adyacencia[v][u]
    
    def vecinos(self, v):
        """Obtener vecinos de un vértice."""
        return list(self.adyacencia[v].keys())
    
    def vertices(self):
        """Obtener todos los vértices."""
        return list(self.adyacencia.keys())
    
    def num_vertices(self):
        return len(self.adyacencia)
    
    def num_aristas(self):
        total = sum(len(vecinos) for vecinos in self.adyacencia.values())
        return total if self.dirigido else total // 2
    
    # ===========================================
    # RECORRIDOS
    # ===========================================
    
    def dfs(self, inicio):
        """
        Depth-First Search (DFS) - Recorrido en profundidad.
        
        Complejidad: O(V + E)
        
        Usa pila (implícita en recursión o explícita).
        """
        visitados = set()
        orden = []
        
        def _dfs_recursivo(v):
            visitados.add(v)
            orden.append(v)
            for vecino in self.adyacencia[v]:
                if vecino not in visitados:
                    _dfs_recursivo(vecino)
        
        _dfs_recursivo(inicio)
        return orden
    
    def dfs_iterativo(self, inicio):
        """DFS iterativo usando pila explícita."""
        visitados = set()
        orden = []
        pila = [inicio]
        
        while pila:
            v = pila.pop()
            if v not in visitados:
                visitados.add(v)
                orden.append(v)
                # Agregar vecinos en orden inverso para mantener consistencia
                for vecino in reversed(list(self.adyacencia[v].keys())):
                    if vecino not in visitados:
                        pila.append(vecino)
        
        return orden
    
    def bfs(self, inicio):
        """
        Breadth-First Search (BFS) - Recorrido en anchura.
        
        Complejidad: O(V + E)
        
        Encuentra camino más corto en grafos sin pesos.
        """
        visitados = {inicio}
        orden = []
        cola = deque([inicio])
        
        while cola:
            v = cola.popleft()
            orden.append(v)
            
            for vecino in self.adyacencia[v]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
        
        return orden
    
    def camino_bfs(self, inicio, fin):
        """
        Encontrar camino más corto usando BFS.
        
        Solo para grafos sin pesos.
        Retorna: lista de vértices del camino o None.
        """
        if inicio == fin:
            return [inicio]
        
        visitados = {inicio}
        cola = deque([(inicio, [inicio])])
        
        while cola:
            v, camino = cola.popleft()
            
            for vecino in self.adyacencia[v]:
                if vecino == fin:
                    return camino + [vecino]
                
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append((vecino, camino + [vecino]))
        
        return None  # No hay camino
    
    # ===========================================
    # DIJKSTRA
    # ===========================================
    
    def dijkstra(self, inicio):
        """
        Algoritmo de Dijkstra - Camino más corto desde un origen.
        
        Complejidad: O((V + E) log V) con heap.
        
        Retorna: (distancias, predecesores)
        """
        # Inicializar distancias como infinito
        distancias = {v: float('inf') for v in self.adyacencia}
        distancias[inicio] = 0
        
        # Predecesores para reconstruir caminos
        predecesores = {v: None for v in self.adyacencia}
        
        # Min-heap: (distancia, vértice)
        heap = [(0, inicio)]
        visitados = set()
        
        while heap:
            dist_actual, u = heapq.heappop(heap)
            
            if u in visitados:
                continue
            visitados.add(u)
            
            for v, peso in self.adyacencia[u].items():
                nueva_dist = dist_actual + peso
                
                if nueva_dist < distancias[v]:
                    distancias[v] = nueva_dist
                    predecesores[v] = u
                    heapq.heappush(heap, (nueva_dist, v))
        
        return distancias, predecesores
    
    def camino_dijkstra(self, inicio, fin):
        """Obtener camino más corto y distancia usando Dijkstra."""
        distancias, predecesores = self.dijkstra(inicio)
        
        if distancias[fin] == float('inf'):
            return None, float('inf')
        
        # Reconstruir camino
        camino = []
        actual = fin
        while actual is not None:
            camino.append(actual)
            actual = predecesores[actual]
        
        return list(reversed(camino)), distancias[fin]
    
    # ===========================================
    # DETECCIÓN DE CICLOS
    # ===========================================
    
    def tiene_ciclo(self) -> bool:
        """
        Detectar ciclos en grafo dirigido usando DFS.
        
        Estados: 0=no visitado, 1=en proceso, 2=completado
        """
        estados = {v: 0 for v in self.adyacencia}
        
        def dfs_ciclo(v):
            estados[v] = 1  # En proceso
            
            for vecino in self.adyacencia[v]:
                if estados[vecino] == 1:  # Back edge -> ciclo
                    return True
                if estados[vecino] == 0 and dfs_ciclo(vecino):
                    return True
            
            estados[v] = 2  # Completado
            return False
        
        for v in self.adyacencia:
            if estados[v] == 0:
                if dfs_ciclo(v):
                    return True
        
        return False
    
    # ===========================================
    # ORDENAMIENTO TOPOLÓGICO
    # ===========================================
    
    def ordenamiento_topologico(self):
        """
        Ordenamiento topológico (solo grafos DAG).
        
        Complejidad: O(V + E)
        
        Retorna lista ordenada o None si hay ciclo.
        """
        if self.tiene_ciclo():
            return None
        
        visitados = set()
        pila = []
        
        def dfs_topologico(v):
            visitados.add(v)
            for vecino in self.adyacencia[v]:
                if vecino not in visitados:
                    dfs_topologico(vecino)
            pila.append(v)
        
        for v in self.adyacencia:
            if v not in visitados:
                dfs_topologico(v)
        
        return list(reversed(pila))
    
    def __str__(self):
        lineas = []
        for v in self.adyacencia:
            vecinos = ", ".join(f"{u}({p})" for u, p in self.adyacencia[v].items())
            lineas.append(f"  {v} -> {vecinos}" if vecinos else f"  {v}")
        return "Grafo:\n" + "\n".join(lineas)


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Grafo con DFS y BFS")
    print("=" * 50)
    
    g = Grafo(dirigido=True)
    
    # Crear grafo de ejemplo
    aristas = [
        ('A', 'B'), ('A', 'C'),
        ('B', 'D'), ('B', 'E'),
        ('C', 'F'),
        ('E', 'F')
    ]
    
    for u, v in aristas:
        g.agregar_arista(u, v)
    
    print(g)
    print(f"\nVértices: {g.vertices()}")
    print(f"Número de aristas: {g.num_aristas()}")
    
    print(f"\nDFS desde 'A': {g.dfs('A')}")
    print(f"BFS desde 'A': {g.bfs('A')}")
    
    print(f"\nCamino A -> F (BFS): {g.camino_bfs('A', 'F')}")
    
    print("\n" + "=" * 50)
    print("DEMO: Dijkstra (Camino más corto)")
    print("=" * 50)
    
    g2 = Grafo(dirigido=False)
    
    # Grafo con pesos
    aristas_ponderadas = [
        ('A', 'B', 4), ('A', 'C', 2),
        ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10),
        ('D', 'E', 2), ('D', 'F', 6),
        ('E', 'F', 3)
    ]
    
    for u, v, peso in aristas_ponderadas:
        g2.agregar_arista(u, v, peso)
    
    print(g2)
    
    print("\nDistancias desde 'A' (Dijkstra):")
    distancias, _ = g2.dijkstra('A')
    for v, d in sorted(distancias.items()):
        print(f"  {v}: {d}")
    
    camino, distancia = g2.camino_dijkstra('A', 'F')
    print(f"\nCamino más corto A -> F: {' -> '.join(camino)}")
    print(f"Distancia total: {distancia}")
    
    print("\n" + "=" * 50)
    print("DEMO: Detección de Ciclos")
    print("=" * 50)
    
    g3 = Grafo(dirigido=True)
    g3.agregar_arista('A', 'B')
    g3.agregar_arista('B', 'C')
    g3.agregar_arista('C', 'A')  # Ciclo!
    
    print(f"Grafo con ciclo A->B->C->A: {g3.tiene_ciclo()}")
    
    g4 = Grafo(dirigido=True)
    g4.agregar_arista('A', 'B')
    g4.agregar_arista('B', 'C')
    
    print(f"Grafo sin ciclo A->B->C: {g4.tiene_ciclo()}")
    
    print("\n" + "=" * 50)
    print("DEMO: Ordenamiento Topológico")
    print("=" * 50)
    
    # Grafo de dependencias de cursos
    cursos = Grafo(dirigido=True)
    cursos.agregar_arista('Matemáticas', 'Física')
    cursos.agregar_arista('Matemáticas', 'Programación')
    cursos.agregar_arista('Física', 'Mecánica')
    cursos.agregar_arista('Programación', 'Estructuras')
    cursos.agregar_arista('Estructuras', 'Algoritmos')
    
    orden = cursos.ordenamiento_topologico()
    print("Orden de cursos (dependencias):")
    for i, curso in enumerate(orden, 1):
        print(f"  {i}. {curso}")
