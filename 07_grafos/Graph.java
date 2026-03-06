/**
 * Grafo con Lista de Adyacencia en Java
 * Incluye BFS y DFS
 */

import java.util.*;

public class Graph {
    
    private int numVertices;
    private boolean directed;
    private List<List<int[]>> adjList;  // int[0] = vertice, int[1] = peso
    
    public Graph(int vertices, boolean directed) {
        this.numVertices = vertices;
        this.directed = directed;
        this.adjList = new ArrayList<>();
        
        for (int i = 0; i < vertices; i++) {
            adjList.add(new ArrayList<>());
        }
    }
    
    // Agregar arista - O(1)
    public void addEdge(int src, int dest, int weight) {
        adjList.get(src).add(new int[]{dest, weight});
        
        if (!directed) {
            adjList.get(dest).add(new int[]{src, weight});
        }
    }
    
    public void addEdge(int src, int dest) {
        addEdge(src, dest, 1);
    }
    
    // BFS - O(V + E)
    public void bfs(int start) {
        boolean[] visited = new boolean[numVertices];
        Queue<Integer> queue = new LinkedList<>();
        
        visited[start] = true;
        queue.offer(start);
        
        System.out.print("BFS desde vertice " + start + ": ");
        
        while (!queue.isEmpty()) {
            int current = queue.poll();
            System.out.print(current + " ");
            
            for (int[] neighbor : adjList.get(current)) {
                if (!visited[neighbor[0]]) {
                    visited[neighbor[0]] = true;
                    queue.offer(neighbor[0]);
                }
            }
        }
        System.out.println();
    }
    
    // DFS recursivo
    private void dfsRecursive(int vertex, boolean[] visited) {
        visited[vertex] = true;
        System.out.print(vertex + " ");
        
        for (int[] neighbor : adjList.get(vertex)) {
            if (!visited[neighbor[0]]) {
                dfsRecursive(neighbor[0], visited);
            }
        }
    }
    
    // DFS - O(V + E)
    public void dfs(int start) {
        boolean[] visited = new boolean[numVertices];
        System.out.print("DFS desde vertice " + start + ": ");
        dfsRecursive(start, visited);
        System.out.println();
    }
    
    // DFS iterativo con Stack
    public void dfsIterative(int start) {
        boolean[] visited = new boolean[numVertices];
        Stack<Integer> stack = new Stack<>();
        
        stack.push(start);
        
        System.out.print("DFS iterativo desde " + start + ": ");
        
        while (!stack.isEmpty()) {
            int current = stack.pop();
            
            if (!visited[current]) {
                visited[current] = true;
                System.out.print(current + " ");
                
                // Agregar vecinos no visitados
                for (int[] neighbor : adjList.get(current)) {
                    if (!visited[neighbor[0]]) {
                        stack.push(neighbor[0]);
                    }
                }
            }
        }
        System.out.println();
    }
    
    // Detectar ciclo (para grafos no dirigidos)
    private boolean hasCycleUtil(int v, boolean[] visited, int parent) {
        visited[v] = true;
        
        for (int[] neighbor : adjList.get(v)) {
            if (!visited[neighbor[0]]) {
                if (hasCycleUtil(neighbor[0], visited, v))
                    return true;
            } else if (neighbor[0] != parent) {
                return true;
            }
        }
        return false;
    }
    
    public boolean hasCycle() {
        boolean[] visited = new boolean[numVertices];
        
        for (int i = 0; i < numVertices; i++) {
            if (!visited[i]) {
                if (hasCycleUtil(i, visited, -1))
                    return true;
            }
        }
        return false;
    }
    
    // Imprimir grafo
    public void printGraph() {
        System.out.println("\nGrafo (Lista de Adyacencia):");
        for (int i = 0; i < numVertices; i++) {
            System.out.print("Vertice " + i + ": ");
            for (int[] edge : adjList.get(i)) {
                System.out.print("-> " + edge[0] + "(w=" + edge[1] + ") ");
            }
            System.out.println();
        }
    }
    
    public int getNumVertices() {
        return numVertices;
    }
    
    public static void main(String[] args) {
        // Crear grafo no dirigido con 6 vertices
        Graph graph = new Graph(6, false);
        
        // Agregar aristas
        graph.addEdge(0, 1);
        graph.addEdge(0, 2);
        graph.addEdge(1, 3);
        graph.addEdge(1, 4);
        graph.addEdge(2, 4);
        graph.addEdge(3, 5);
        graph.addEdge(4, 5);
        
        graph.printGraph();
        System.out.println();
        
        // Recorridos
        graph.bfs(0);
        graph.dfs(0);
        graph.dfsIterative(0);
        
        // Detectar ciclo
        System.out.println("\nTiene ciclo: " + graph.hasCycle());
    }
}
