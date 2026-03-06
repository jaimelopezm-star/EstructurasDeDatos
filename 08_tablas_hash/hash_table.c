/**
 * Tabla Hash con Encadenamiento en C
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

#define TABLE_SIZE 10

// Nodo para encadenamiento
typedef struct HashNode {
    char* key;
    int value;
    struct HashNode* next;
} HashNode;

// Tabla Hash
typedef struct HashTable {
    HashNode** buckets;
    int size;
    int count;
} HashTable;

// Funcion hash (djb2)
unsigned long hash_function(const char* str) {
    unsigned long hash = 5381;
    int c;
    
    while ((c = *str++))
        hash = ((hash << 5) + hash) + c;
    
    return hash;
}

// Crear nodo
HashNode* create_hash_node(const char* key, int value) {
    HashNode* node = (HashNode*)malloc(sizeof(HashNode));
    node->key = strdup(key);
    node->value = value;
    node->next = NULL;
    return node;
}

// Crear tabla hash
HashTable* create_hash_table(int size) {
    HashTable* table = (HashTable*)malloc(sizeof(HashTable));
    table->size = size;
    table->count = 0;
    table->buckets = (HashNode**)calloc(size, sizeof(HashNode*));
    return table;
}

// Insertar - O(1) promedio
void hash_insert(HashTable* table, const char* key, int value) {
    unsigned long index = hash_function(key) % table->size;
    
    // Buscar si la clave ya existe
    HashNode* current = table->buckets[index];
    while (current) {
        if (strcmp(current->key, key) == 0) {
            current->value = value;  // Actualizar
            return;
        }
        current = current->next;
    }
    
    // Insertar nuevo nodo al inicio
    HashNode* node = create_hash_node(key, value);
    node->next = table->buckets[index];
    table->buckets[index] = node;
    table->count++;
}

// Buscar - O(1) promedio
int hash_search(HashTable* table, const char* key, bool* found) {
    unsigned long index = hash_function(key) % table->size;
    
    HashNode* current = table->buckets[index];
    while (current) {
        if (strcmp(current->key, key) == 0) {
            *found = true;
            return current->value;
        }
        current = current->next;
    }
    
    *found = false;
    return -1;
}

// Eliminar - O(1) promedio
bool hash_delete(HashTable* table, const char* key) {
    unsigned long index = hash_function(key) % table->size;
    
    HashNode* current = table->buckets[index];
    HashNode* prev = NULL;
    
    while (current) {
        if (strcmp(current->key, key) == 0) {
            if (prev)
                prev->next = current->next;
            else
                table->buckets[index] = current->next;
            
            free(current->key);
            free(current);
            table->count--;
            return true;
        }
        prev = current;
        current = current->next;
    }
    
    return false;
}

// Imprimir tabla
void print_hash_table(HashTable* table) {
    printf("\nTabla Hash (Encadenamiento):\n");
    printf("Tamano: %d, Elementos: %d\n", table->size, table->count);
    printf("Factor de carga: %.2f\n\n", (float)table->count / table->size);
    
    for (int i = 0; i < table->size; i++) {
        printf("Bucket[%d]: ", i);
        HashNode* current = table->buckets[i];
        
        if (!current) {
            printf("(vacio)");
        }
        
        while (current) {
            printf("[\"%s\": %d]", current->key, current->value);
            if (current->next) printf(" -> ");
            current = current->next;
        }
        printf("\n");
    }
}

// Liberar memoria
void free_hash_table(HashTable* table) {
    for (int i = 0; i < table->size; i++) {
        HashNode* current = table->buckets[i];
        while (current) {
            HashNode* next = current->next;
            free(current->key);
            free(current);
            current = next;
        }
    }
    free(table->buckets);
    free(table);
}

int main() {
    HashTable* table = create_hash_table(TABLE_SIZE);
    
    // Insertar elementos
    hash_insert(table, "manzana", 10);
    hash_insert(table, "banana", 20);
    hash_insert(table, "cereza", 30);
    hash_insert(table, "durazno", 40);
    hash_insert(table, "uva", 50);
    hash_insert(table, "fresa", 60);
    hash_insert(table, "naranja", 70);
    
    print_hash_table(table);
    
    // Buscar
    bool found;
    int value = hash_search(table, "banana", &found);
    if (found)
        printf("\n\"banana\" encontrado: %d\n", value);
    
    value = hash_search(table, "kiwi", &found);
    if (!found)
        printf("\"kiwi\" no encontrado\n");
    
    // Eliminar
    printf("\nEliminando \"cereza\"...\n");
    hash_delete(table, "cereza");
    
    print_hash_table(table);
    
    free_hash_table(table);
    return 0;
}
