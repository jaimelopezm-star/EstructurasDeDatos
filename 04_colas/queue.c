/**
 * Cola (Queue) en C
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAX_SIZE 100

// Cola circular
typedef struct {
    int data[MAX_SIZE];
    int front;
    int rear;
    int size;
} Queue;

// Crear cola
Queue* queue_create() {
    Queue* queue = (Queue*)malloc(sizeof(Queue));
    queue->front = 0;
    queue->rear = -1;
    queue->size = 0;
    return queue;
}

// Verificar si esta vacia - O(1)
bool queue_is_empty(Queue* queue) {
    return queue->size == 0;
}

// Verificar si esta llena - O(1)
bool queue_is_full(Queue* queue) {
    return queue->size == MAX_SIZE;
}

// Enqueue - O(1)
void queue_enqueue(Queue* queue, int value) {
    if (queue_is_full(queue)) {
        printf("Error: Queue overflow\n");
        return;
    }
    queue->rear = (queue->rear + 1) % MAX_SIZE;
    queue->data[queue->rear] = value;
    queue->size++;
}

// Dequeue - O(1)
int queue_dequeue(Queue* queue) {
    if (queue_is_empty(queue)) {
        printf("Error: Queue underflow\n");
        return -1;
    }
    int value = queue->data[queue->front];
    queue->front = (queue->front + 1) % MAX_SIZE;
    queue->size--;
    return value;
}

// Front - O(1)
int queue_front(Queue* queue) {
    if (queue_is_empty(queue)) {
        printf("Error: Queue vacia\n");
        return -1;
    }
    return queue->data[queue->front];
}

// Tamano - O(1)
int queue_size(Queue* queue) {
    return queue->size;
}

// Imprimir cola
void queue_print(Queue* queue) {
    printf("Front -> ");
    int idx = queue->front;
    for (int i = 0; i < queue->size; i++) {
        printf("[%d] ", queue->data[idx]);
        idx = (idx + 1) % MAX_SIZE;
    }
    printf("<- Rear\n");
}

// Liberar memoria
void queue_free(Queue* queue) {
    free(queue);
}

int main() {
    Queue* queue = queue_create();
    
    // Enqueue elementos
    queue_enqueue(queue, 10);
    queue_enqueue(queue, 20);
    queue_enqueue(queue, 30);
    queue_enqueue(queue, 40);
    
    printf("Cola: ");
    queue_print(queue);
    
    printf("Front: %d\n", queue_front(queue));
    printf("Dequeue: %d\n", queue_dequeue(queue));
    printf("Dequeue: %d\n", queue_dequeue(queue));
    
    printf("Cola despues de dequeue: ");
    queue_print(queue);
    
    printf("Tamano: %d\n", queue_size(queue));
    
    queue_free(queue);
    return 0;
}
