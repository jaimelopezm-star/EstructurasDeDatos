/**
 * Arbol Binario de Busqueda (BST) en Java
 */

public class BST {
    
    private static class Node {
        int key;
        Node left, right;
        
        Node(int key) {
            this.key = key;
            left = right = null;
        }
    }
    
    private Node root;
    private int size;
    
    public BST() {
        root = null;
        size = 0;
    }
    
    // Insertar - O(h)
    public void insert(int key) {
        root = insertRecursive(root, key);
        size++;
    }
    
    private Node insertRecursive(Node node, int key) {
        if (node == null) {
            return new Node(key);
        }
        
        if (key < node.key) {
            node.left = insertRecursive(node.left, key);
        } else if (key > node.key) {
            node.right = insertRecursive(node.right, key);
        }
        
        return node;
    }
    
    // Buscar - O(h)
    public boolean search(int key) {
        return searchRecursive(root, key) != null;
    }
    
    private Node searchRecursive(Node node, int key) {
        if (node == null || node.key == key) {
            return node;
        }
        
        if (key < node.key) {
            return searchRecursive(node.left, key);
        }
        return searchRecursive(node.right, key);
    }
    
    // Encontrar minimo
    private Node findMin(Node node) {
        while (node.left != null) {
            node = node.left;
        }
        return node;
    }
    
    // Eliminar - O(h)
    public void delete(int key) {
        root = deleteRecursive(root, key);
        size--;
    }
    
    private Node deleteRecursive(Node node, int key) {
        if (node == null) return null;
        
        if (key < node.key) {
            node.left = deleteRecursive(node.left, key);
        } else if (key > node.key) {
            node.right = deleteRecursive(node.right, key);
        } else {
            // Nodo encontrado
            if (node.left == null) {
                return node.right;
            } else if (node.right == null) {
                return node.left;
            }
            
            // Dos hijos: reemplazar con sucesor inorden
            Node successor = findMin(node.right);
            node.key = successor.key;
            node.right = deleteRecursive(node.right, successor.key);
        }
        
        return node;
    }
    
    // Recorrido inorden (ordenado)
    public void inorder() {
        inorderRecursive(root);
        System.out.println();
    }
    
    private void inorderRecursive(Node node) {
        if (node != null) {
            inorderRecursive(node.left);
            System.out.print(node.key + " ");
            inorderRecursive(node.right);
        }
    }
    
    // Recorrido preorden
    public void preorder() {
        preorderRecursive(root);
        System.out.println();
    }
    
    private void preorderRecursive(Node node) {
        if (node != null) {
            System.out.print(node.key + " ");
            preorderRecursive(node.left);
            preorderRecursive(node.right);
        }
    }
    
    public int size() {
        return size;
    }
    
    public static void main(String[] args) {
        BST tree = new BST();
        
        // Insertar elementos
        tree.insert(50);
        tree.insert(30);
        tree.insert(70);
        tree.insert(20);
        tree.insert(40);
        tree.insert(60);
        tree.insert(80);
        
        System.out.print("Inorden: ");
        tree.inorder();
        
        System.out.print("Preorden: ");
        tree.preorder();
        
        // Buscar
        System.out.println("Buscar 40: " + (tree.search(40) ? "Encontrado" : "No encontrado"));
        
        // Eliminar
        tree.delete(30);
        System.out.print("Inorden despues de eliminar 30: ");
        tree.inorder();
    }
}
