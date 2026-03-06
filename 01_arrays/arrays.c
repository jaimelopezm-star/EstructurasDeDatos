/**
 * Arrays en C
 */

#include <stdio.h>
#include <stdlib.h>

// Estructura para array dinamico
typedef struct {
    int* data;
    size_t size;
    size_t capacity;
} DynamicArray;

// Crear array
DynamicArray* array_create(size_t capacity) {
    DynamicArray* arr = (DynamicArray*)malloc(sizeof(DynamicArray));
    arr->data = (int*)malloc(capacity * sizeof(int));
    arr->size = 0;
    arr->capacity = capacity;
    return arr;
}

// Redimensionar array
void array_resize(DynamicArray* arr) {
    arr->capacity *= 2;
    arr->data = (int*)realloc(arr->data, arr->capacity * sizeof(int));
}

// Insertar al final - O(1) amortizado
void array_append(DynamicArray* arr, int value) {
    if (arr->size >= arr->capacity) {
        array_resize(arr);
    }
    arr->data[arr->size++] = value;
}

// Acceso por indice - O(1)
int array_get(DynamicArray* arr, size_t index) {
    if (index >= arr->size) {
        printf("Error: Indice fuera de rango\n");
        return -1;
    }
    return arr->data[index];
}

// Busqueda lineal - O(n)
int array_find(DynamicArray* arr, int value) {
    for (size_t i = 0; i < arr->size; i++) {
        if (arr->data[i] == value) {
            return i;
        }
    }
    return -1;
}

// Eliminar por indice - O(n)
void array_remove(DynamicArray* arr, size_t index) {
    if (index >= arr->size) return;
    
    for (size_t i = index; i < arr->size - 1; i++) {
        arr->data[i] = arr->data[i + 1];
    }
    arr->size--;
}

// Imprimir array
void array_print(DynamicArray* arr) {
    printf("[");
    for (size_t i = 0; i < arr->size; i++) {
        printf("%d", arr->data[i]);
        if (i < arr->size - 1) printf(", ");
    }
    printf("]\n");
}

// Liberar memoria
void array_free(DynamicArray* arr) {
    free(arr->data);
    free(arr);
}

int main() {
    DynamicArray* arr = array_create(4);
    
    // Insertar elementos
    array_append(arr, 10);
    array_append(arr, 20);
    array_append(arr, 30);
    array_append(arr, 40);
    array_append(arr, 50);  // Trigger resize
    
    printf("Array: ");
    array_print(arr);
    
    // Acceso O(1)
    printf("Elemento en indice 2: %d\n", array_get(arr, 2));
    
    // Busqueda O(n)
    printf("Indice de 30: %d\n", array_find(arr, 30));
    
    // Eliminar
    array_remove(arr, 1);
    printf("Despues de eliminar indice 1: ");
    array_print(arr);
    
    array_free(arr);
    return 0;
}
