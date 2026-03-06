/**
 * Arbol AVL en C
 */

#include <stdio.h>
#include <stdlib.h>

typedef struct AVLNode {
    int key;
    struct AVLNode* left;
    struct AVLNode* right;
    int height;
} AVLNode;

// Obtener altura
int get_height(AVLNode* node) {
    return node ? node->height : 0;
}

// Obtener factor de balance
int get_balance(AVLNode* node) {
    return node ? get_height(node->left) - get_height(node->right) : 0;
}

// Maximo de dos numeros
int max(int a, int b) {
    return (a > b) ? a : b;
}

// Crear nuevo nodo
AVLNode* create_node(int key) {
    AVLNode* node = (AVLNode*)malloc(sizeof(AVLNode));
    node->key = key;
    node->left = NULL;
    node->right = NULL;
    node->height = 1;
    return node;
}

// Rotacion derecha
AVLNode* rotate_right(AVLNode* y) {
    AVLNode* x = y->left;
    AVLNode* T2 = x->right;
    
    x->right = y;
    y->left = T2;
    
    y->height = max(get_height(y->left), get_height(y->right)) + 1;
    x->height = max(get_height(x->left), get_height(x->right)) + 1;
    
    return x;
}

// Rotacion izquierda
AVLNode* rotate_left(AVLNode* x) {
    AVLNode* y = x->right;
    AVLNode* T2 = y->left;
    
    y->left = x;
    x->right = T2;
    
    x->height = max(get_height(x->left), get_height(x->right)) + 1;
    y->height = max(get_height(y->left), get_height(y->right)) + 1;
    
    return y;
}

// Insertar con rebalanceo - O(log n)
AVLNode* avl_insert(AVLNode* node, int key) {
    // Insercion BST normal
    if (node == NULL)
        return create_node(key);
    
    if (key < node->key)
        node->left = avl_insert(node->left, key);
    else if (key > node->key)
        node->right = avl_insert(node->right, key);
    else
        return node;  // Duplicados no permitidos
    
    // Actualizar altura
    node->height = 1 + max(get_height(node->left), get_height(node->right));
    
    // Obtener factor de balance
    int balance = get_balance(node);
    
    // Caso Izquierda-Izquierda
    if (balance > 1 && key < node->left->key)
        return rotate_right(node);
    
    // Caso Derecha-Derecha
    if (balance < -1 && key > node->right->key)
        return rotate_left(node);
    
    // Caso Izquierda-Derecha
    if (balance > 1 && key > node->left->key) {
        node->left = rotate_left(node->left);
        return rotate_right(node);
    }
    
    // Caso Derecha-Izquierda
    if (balance < -1 && key < node->right->key) {
        node->right = rotate_right(node->right);
        return rotate_left(node);
    }
    
    return node;
}

// Encontrar nodo minimo
AVLNode* get_min_node(AVLNode* node) {
    AVLNode* current = node;
    while (current->left != NULL)
        current = current->left;
    return current;
}

// Eliminar con rebalanceo - O(log n)
AVLNode* avl_delete(AVLNode* root, int key) {
    if (root == NULL)
        return root;
    
    if (key < root->key)
        root->left = avl_delete(root->left, key);
    else if (key > root->key)
        root->right = avl_delete(root->right, key);
    else {
        // Nodo con uno o ningun hijo
        if (root->left == NULL || root->right == NULL) {
            AVLNode* temp = root->left ? root->left : root->right;
            
            if (temp == NULL) {
                temp = root;
                root = NULL;
            } else {
                *root = *temp;
            }
            free(temp);
        } else {
            // Nodo con dos hijos
            AVLNode* temp = get_min_node(root->right);
            root->key = temp->key;
            root->right = avl_delete(root->right, temp->key);
        }
    }
    
    if (root == NULL)
        return root;
    
    // Actualizar altura
    root->height = 1 + max(get_height(root->left), get_height(root->right));
    
    // Rebalancear
    int balance = get_balance(root);
    
    // Caso Izquierda-Izquierda
    if (balance > 1 && get_balance(root->left) >= 0)
        return rotate_right(root);
    
    // Caso Izquierda-Derecha
    if (balance > 1 && get_balance(root->left) < 0) {
        root->left = rotate_left(root->left);
        return rotate_right(root);
    }
    
    // Caso Derecha-Derecha
    if (balance < -1 && get_balance(root->right) <= 0)
        return rotate_left(root);
    
    // Caso Derecha-Izquierda
    if (balance < -1 && get_balance(root->right) > 0) {
        root->right = rotate_right(root->right);
        return rotate_left(root);
    }
    
    return root;
}

// Recorrido inorden
void inorder(AVLNode* root) {
    if (root != NULL) {
        inorder(root->left);
        printf("%d ", root->key);
        inorder(root->right);
    }
}

// Imprimir arbol con heights
void print_tree(AVLNode* root, int space) {
    if (root == NULL) return;
    
    space += 5;
    print_tree(root->right, space);
    
    printf("\n");
    for (int i = 5; i < space; i++)
        printf(" ");
    printf("%d(h=%d)\n", root->key, root->height);
    
    print_tree(root->left, space);
}

int main() {
    AVLNode* root = NULL;
    
    // Insertar elementos
    int keys[] = {10, 20, 30, 40, 50, 25};
    int n = sizeof(keys) / sizeof(keys[0]);
    
    printf("Insertando elementos en AVL:\n");
    for (int i = 0; i < n; i++) {
        printf("Insertando %d\n", keys[i]);
        root = avl_insert(root, keys[i]);
    }
    
    printf("\nRecorrido inorden: ");
    inorder(root);
    printf("\n");
    
    printf("\nEstructura del arbol:\n");
    print_tree(root, 0);
    
    // Eliminar un elemento
    printf("\nEliminando 30...\n");
    root = avl_delete(root, 30);
    
    printf("Recorrido inorden despues de eliminar: ");
    inorder(root);
    printf("\n");
    
    return 0;
}
