/**
 * Arbol Binario de Busqueda (BST) en C
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

typedef struct BSTNode {
    int key;
    struct BSTNode* left;
    struct BSTNode* right;
} BSTNode;

typedef struct {
    BSTNode* root;
    size_t size;
} BST;

// Crear nodo
BSTNode* bst_create_node(int key) {
    BSTNode* node = (BSTNode*)malloc(sizeof(BSTNode));
    node->key = key;
    node->left = NULL;
    node->right = NULL;
    return node;
}

// Crear arbol
BST* bst_create() {
    BST* tree = (BST*)malloc(sizeof(BST));
    tree->root = NULL;
    tree->size = 0;
    return tree;
}

// Insertar - O(h)
BSTNode* bst_insert_recursive(BSTNode* node, int key) {
    if (node == NULL) {
        return bst_create_node(key);
    }
    
    if (key < node->key) {
        node->left = bst_insert_recursive(node->left, key);
    } else if (key > node->key) {
        node->right = bst_insert_recursive(node->right, key);
    }
    
    return node;
}

void bst_insert(BST* tree, int key) {
    tree->root = bst_insert_recursive(tree->root, key);
    tree->size++;
}

// Buscar - O(h)
BSTNode* bst_search(BSTNode* node, int key) {
    if (node == NULL || node->key == key) {
        return node;
    }
    
    if (key < node->key) {
        return bst_search(node->left, key);
    }
    return bst_search(node->right, key);
}

// Encontrar minimo
BSTNode* bst_min(BSTNode* node) {
    while (node->left != NULL) {
        node = node->left;
    }
    return node;
}

// Eliminar - O(h)
BSTNode* bst_delete_recursive(BSTNode* node, int key) {
    if (node == NULL) return NULL;
    
    if (key < node->key) {
        node->left = bst_delete_recursive(node->left, key);
    } else if (key > node->key) {
        node->right = bst_delete_recursive(node->right, key);
    } else {
        // Nodo encontrado
        if (node->left == NULL) {
            BSTNode* temp = node->right;
            free(node);
            return temp;
        } else if (node->right == NULL) {
            BSTNode* temp = node->left;
            free(node);
            return temp;
        }
        
        // Dos hijos: reemplazar con sucesor inorden
        BSTNode* successor = bst_min(node->right);
        node->key = successor->key;
        node->right = bst_delete_recursive(node->right, successor->key);
    }
    
    return node;
}

void bst_delete(BST* tree, int key) {
    tree->root = bst_delete_recursive(tree->root, key);
    tree->size--;
}

// Recorrido inorden (ordenado)
void bst_inorder(BSTNode* node) {
    if (node != NULL) {
        bst_inorder(node->left);
        printf("%d ", node->key);
        bst_inorder(node->right);
    }
}

// Recorrido preorden
void bst_preorder(BSTNode* node) {
    if (node != NULL) {
        printf("%d ", node->key);
        bst_preorder(node->left);
        bst_preorder(node->right);
    }
}

// Liberar memoria
void bst_free_recursive(BSTNode* node) {
    if (node != NULL) {
        bst_free_recursive(node->left);
        bst_free_recursive(node->right);
        free(node);
    }
}

void bst_free(BST* tree) {
    bst_free_recursive(tree->root);
    free(tree);
}

int main() {
    BST* tree = bst_create();
    
    // Insertar elementos
    bst_insert(tree, 50);
    bst_insert(tree, 30);
    bst_insert(tree, 70);
    bst_insert(tree, 20);
    bst_insert(tree, 40);
    bst_insert(tree, 60);
    bst_insert(tree, 80);
    
    printf("Inorden: ");
    bst_inorder(tree->root);
    printf("\n");
    
    printf("Preorden: ");
    bst_preorder(tree->root);
    printf("\n");
    
    // Buscar
    BSTNode* found = bst_search(tree->root, 40);
    printf("Buscar 40: %s\n", found ? "Encontrado" : "No encontrado");
    
    // Eliminar
    bst_delete(tree, 30);
    printf("Inorden despues de eliminar 30: ");
    bst_inorder(tree->root);
    printf("\n");
    
    bst_free(tree);
    return 0;
}
