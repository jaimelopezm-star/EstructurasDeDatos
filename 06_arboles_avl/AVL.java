/**
 * Arbol AVL en Java
 */

public class AVL {
    
    private static class Node {
        int key, height;
        Node left, right;
        
        Node(int key) {
            this.key = key;
            this.height = 1;
        }
    }
    
    private Node root;
    
    private int height(Node node) {
        return node == null ? 0 : node.height;
    }
    
    private int getBalance(Node node) {
        return node == null ? 0 : height(node.left) - height(node.right);
    }
    
    // Rotacion derecha
    private Node rotateRight(Node y) {
        Node x = y.left;
        Node T2 = x.right;
        
        x.right = y;
        y.left = T2;
        
        y.height = Math.max(height(y.left), height(y.right)) + 1;
        x.height = Math.max(height(x.left), height(x.right)) + 1;
        
        return x;
    }
    
    // Rotacion izquierda
    private Node rotateLeft(Node x) {
        Node y = x.right;
        Node T2 = y.left;
        
        y.left = x;
        x.right = T2;
        
        x.height = Math.max(height(x.left), height(x.right)) + 1;
        y.height = Math.max(height(y.left), height(y.right)) + 1;
        
        return y;
    }
    
    // Insertar - O(log n)
    public void insert(int key) {
        root = insertRecursive(root, key);
    }
    
    private Node insertRecursive(Node node, int key) {
        if (node == null) return new Node(key);
        
        if (key < node.key)
            node.left = insertRecursive(node.left, key);
        else if (key > node.key)
            node.right = insertRecursive(node.right, key);
        else
            return node;
        
        // Actualizar altura
        node.height = 1 + Math.max(height(node.left), height(node.right));
        
        // Rebalancear
        int balance = getBalance(node);
        
        // Caso Izquierda-Izquierda
        if (balance > 1 && key < node.left.key)
            return rotateRight(node);
        
        // Caso Derecha-Derecha
        if (balance < -1 && key > node.right.key)
            return rotateLeft(node);
        
        // Caso Izquierda-Derecha
        if (balance > 1 && key > node.left.key) {
            node.left = rotateLeft(node.left);
            return rotateRight(node);
        }
        
        // Caso Derecha-Izquierda
        if (balance < -1 && key < node.right.key) {
            node.right = rotateRight(node.right);
            return rotateLeft(node);
        }
        
        return node;
    }
    
    private Node minValueNode(Node node) {
        Node current = node;
        while (current.left != null)
            current = current.left;
        return current;
    }
    
    // Eliminar - O(log n)
    public void delete(int key) {
        root = deleteRecursive(root, key);
    }
    
    private Node deleteRecursive(Node root, int key) {
        if (root == null) return root;
        
        if (key < root.key)
            root.left = deleteRecursive(root.left, key);
        else if (key > root.key)
            root.right = deleteRecursive(root.right, key);
        else {
            if (root.left == null || root.right == null) {
                root = (root.left != null) ? root.left : root.right;
            } else {
                Node temp = minValueNode(root.right);
                root.key = temp.key;
                root.right = deleteRecursive(root.right, temp.key);
            }
        }
        
        if (root == null) return root;
        
        // Actualizar altura y rebalancear
        root.height = Math.max(height(root.left), height(root.right)) + 1;
        int balance = getBalance(root);
        
        if (balance > 1 && getBalance(root.left) >= 0)
            return rotateRight(root);
        
        if (balance > 1 && getBalance(root.left) < 0) {
            root.left = rotateLeft(root.left);
            return rotateRight(root);
        }
        
        if (balance < -1 && getBalance(root.right) <= 0)
            return rotateLeft(root);
        
        if (balance < -1 && getBalance(root.right) > 0) {
            root.right = rotateRight(root.right);
            return rotateLeft(root);
        }
        
        return root;
    }
    
    // Recorrido inorden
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
    
    // Imprimir estructura
    public void printTree() {
        printTreeRecursive(root, "", true);
    }
    
    private void printTreeRecursive(Node node, String prefix, boolean isLeft) {
        if (node != null) {
            System.out.println(prefix + (isLeft ? "|-- " : "\\-- ") + 
                             node.key + " (h=" + node.height + ")");
            printTreeRecursive(node.left, prefix + (isLeft ? "|   " : "    "), true);
            printTreeRecursive(node.right, prefix + (isLeft ? "|   " : "    "), false);
        }
    }
    
    public static void main(String[] args) {
        AVL tree = new AVL();
        
        // Insertar elementos
        int[] keys = {10, 20, 30, 40, 50, 25};
        
        System.out.println("Insertando elementos en AVL:");
        for (int key : keys) {
            System.out.println("Insertando " + key);
            tree.insert(key);
        }
        
        System.out.print("\nRecorrido inorden: ");
        tree.inorder();
        
        System.out.println("\nEstructura del arbol:");
        tree.printTree();
        
        // Eliminar
        System.out.println("\nEliminando 30...");
        tree.delete(30);
        
        System.out.print("Inorden despues de eliminar: ");
        tree.inorder();
    }
}
