/**
 * Lista Enlazada en C
 */

#include <stdio.h>
#include <stdlib.h>

// Nodo de lista doble
typedef struct Node {
    int data;
    struct Node* prev;
    struct Node* next;
} Node;

// Lista doble enlazada
typedef struct {
    Node* head;
    Node* tail;
    size_t size;
} DoublyLinkedList;

// Crear nodo - O(1)
Node* create_node(int data) {
    Node* node = (Node*)malloc(sizeof(Node));
    node->data = data;
    node->prev = NULL;
    node->next = NULL;
    return node;
}

// Crear lista
DoublyLinkedList* list_create() {
    DoublyLinkedList* list = (DoublyLinkedList*)malloc(sizeof(DoublyLinkedList));
    list->head = NULL;
    list->tail = NULL;
    list->size = 0;
    return list;
}

// Insertar al final - O(1)
void list_append(DoublyLinkedList* list, int data) {
    Node* node = create_node(data);
    
    if (list->tail == NULL) {
        list->head = list->tail = node;
    } else {
        node->prev = list->tail;
        list->tail->next = node;
        list->tail = node;
    }
    list->size++;
}

// Insertar al inicio - O(1)
void list_prepend(DoublyLinkedList* list, int data) {
    Node* node = create_node(data);
    
    if (list->head == NULL) {
        list->head = list->tail = node;
    } else {
        node->next = list->head;
        list->head->prev = node;
        list->head = node;
    }
    list->size++;
}

// Buscar - O(n)
Node* list_find(DoublyLinkedList* list, int data) {
    Node* current = list->head;
    while (current != NULL) {
        if (current->data == data) {
            return current;
        }
        current = current->next;
    }
    return NULL;
}

// Eliminar nodo - O(1) si tenemos el nodo
void list_delete_node(DoublyLinkedList* list, Node* node) {
    if (node == NULL) return;
    
    if (node->prev) {
        node->prev->next = node->next;
    } else {
        list->head = node->next;
    }
    
    if (node->next) {
        node->next->prev = node->prev;
    } else {
        list->tail = node->prev;
    }
    
    free(node);
    list->size--;
}

// Imprimir lista
void list_print(DoublyLinkedList* list) {
    printf("NULL <-> ");
    Node* current = list->head;
    while (current != NULL) {
        printf("[%d] <-> ", current->data);
        current = current->next;
    }
    printf("NULL\n");
}

// Liberar memoria
void list_free(DoublyLinkedList* list) {
    Node* current = list->head;
    while (current != NULL) {
        Node* next = current->next;
        free(current);
        current = next;
    }
    free(list);
}

int main() {
    DoublyLinkedList* list = list_create();
    
    // Insertar elementos
    list_append(list, 10);
    list_append(list, 20);
    list_append(list, 30);
    list_prepend(list, 5);
    
    printf("Lista: ");
    list_print(list);
    
    // Buscar
    Node* found = list_find(list, 20);
    if (found) {
        printf("Encontrado: %d\n", found->data);
    }
    
    // Eliminar
    list_delete_node(list, found);
    printf("Despues de eliminar 20: ");
    list_print(list);
    
    list_free(list);
    return 0;
}
