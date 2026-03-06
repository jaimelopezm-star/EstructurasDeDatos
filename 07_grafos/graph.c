/**
 * Grafo con Lista de Adyacencia en C
 * Incluye BFS y DFS
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

// Nodo de lista de adyacencia
typedef struct AdjNode {
    int vertex;
    int weight;
    struct AdjNode* next;
} AdjNode;

// Lista de adyacencia
typedef struct AdjList {
    AdjNode* head;
} AdjList;

// Grafo
typedef struct Graph {
    int num_vertices;
    bool directed;
    AdjList* array;
} Graph;

// Crear nodo de adyacencia
AdjNode* create_adj_node(int vertex, int weight) {
    AdjNode* node = (AdjNode*)malloc(sizeof(AdjNode));
    node->vertex = vertex;
    node->weight = weight;
    node->next = NULL;
    return node;
}

// Crear grafo
Graph* create_graph(int vertices, bool directed) {
    Graph* graph = (Graph*)malloc(sizeof(Graph));
    graph->num_vertices = vertices;
    graph->directed = directed;
    graph->array = (AdjList*)malloc(vertices * sizeof(AdjList));
    
    for (int i = 0; i < vertices; i++)
        graph->array[i].head = NULL;
    
    return graph;
}

// Agregar arista - O(1)
void add_edge(Graph* graph, int src, int dest, int weight) {
    // Agregar arista src -> dest
    AdjNode* node = create_adj_node(dest, weight);
    node->next = graph->array[src].head;
    graph->array[src].head = node;
    
    // Si no es dirigido, agregar dest -> src
    if (!graph->directed) {
        node = create_adj_node(src, weight);
        node->next = graph->array[dest].head;
        graph->array[dest].head = node;
    }
}

// Cola para BFS
typedef struct Queue {
    int* items;
    int front, rear, size;
} Queue;

Queue* create_queue(int capacity) {
    Queue* q = (Queue*)malloc(sizeof(Queue));
    q->items = (int*)malloc(capacity * sizeof(int));
    q->front = 0;
    q->rear = -1;
    q->size = 0;
    return q;
}

void enqueue(Queue* q, int value) {
    q->items[++q->rear] = value;
    q->size++;
}

int dequeue(Queue* q) {
    q->size--;
    return q->items[q->front++];
}

bool is_empty_queue(Queue* q) {
    return q->size == 0;
}

// BFS - O(V + E)
void bfs(Graph* graph, int start) {
    bool* visited = (bool*)calloc(graph->num_vertices, sizeof(bool));
    Queue* queue = create_queue(graph->num_vertices);
    
    visited[start] = true;
    enqueue(queue, start);
    
    printf("BFS desde vertice %d: ", start);
    
    while (!is_empty_queue(queue)) {
        int current = dequeue(queue);
        printf("%d ", current);
        
        AdjNode* temp = graph->array[current].head;
        while (temp) {
            if (!visited[temp->vertex]) {
                visited[temp->vertex] = true;
                enqueue(queue, temp->vertex);
            }
            temp = temp->next;
        }
    }
    printf("\n");
    
    free(visited);
    free(queue->items);
    free(queue);
}

// DFS recursivo
void dfs_recursive(Graph* graph, int vertex, bool* visited) {
    visited[vertex] = true;
    printf("%d ", vertex);
    
    AdjNode* temp = graph->array[vertex].head;
    while (temp) {
        if (!visited[temp->vertex]) {
            dfs_recursive(graph, temp->vertex, visited);
        }
        temp = temp->next;
    }
}

// DFS - O(V + E)
void dfs(Graph* graph, int start) {
    bool* visited = (bool*)calloc(graph->num_vertices, sizeof(bool));
    
    printf("DFS desde vertice %d: ", start);
    dfs_recursive(graph, start, visited);
    printf("\n");
    
    free(visited);
}

// Imprimir grafo
void print_graph(Graph* graph) {
    printf("\nGrafo (Lista de Adyacencia):\n");
    for (int v = 0; v < graph->num_vertices; v++) {
        printf("Vertice %d: ", v);
        AdjNode* temp = graph->array[v].head;
        while (temp) {
            printf("-> %d(w=%d) ", temp->vertex, temp->weight);
            temp = temp->next;
        }
        printf("\n");
    }
}

// Liberar memoria
void free_graph(Graph* graph) {
    for (int i = 0; i < graph->num_vertices; i++) {
        AdjNode* temp = graph->array[i].head;
        while (temp) {
            AdjNode* next = temp->next;
            free(temp);
            temp = next;
        }
    }
    free(graph->array);
    free(graph);
}

int main() {
    // Crear grafo no dirigido con 6 vertices
    Graph* graph = create_graph(6, false);
    
    // Agregar aristas
    add_edge(graph, 0, 1, 1);
    add_edge(graph, 0, 2, 1);
    add_edge(graph, 1, 3, 1);
    add_edge(graph, 1, 4, 1);
    add_edge(graph, 2, 4, 1);
    add_edge(graph, 3, 5, 1);
    add_edge(graph, 4, 5, 1);
    
    print_graph(graph);
    printf("\n");
    
    // Recorridos
    bfs(graph, 0);
    dfs(graph, 0);
    
    free_graph(graph);
    return 0;
}
