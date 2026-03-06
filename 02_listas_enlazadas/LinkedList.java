/**
 * Lista Enlazada en Java
 */

public class LinkedList {
    
    // Nodo de lista doble
    private static class Node {
        int data;
        Node prev;
        Node next;
        
        Node(int data) {
            this.data = data;
            this.prev = null;
            this.next = null;
        }
    }
    
    private Node head;
    private Node tail;
    private int size;
    
    public LinkedList() {
        head = null;
        tail = null;
        size = 0;
    }
    
    // Insertar al final - O(1)
    public void append(int data) {
        Node node = new Node(data);
        
        if (tail == null) {
            head = tail = node;
        } else {
            node.prev = tail;
            tail.next = node;
            tail = node;
        }
        size++;
    }
    
    // Insertar al inicio - O(1)
    public void prepend(int data) {
        Node node = new Node(data);
        
        if (head == null) {
            head = tail = node;
        } else {
            node.next = head;
            head.prev = node;
            head = node;
        }
        size++;
    }
    
    // Buscar - O(n)
    public Node find(int data) {
        Node current = head;
        while (current != null) {
            if (current.data == data) {
                return current;
            }
            current = current.next;
        }
        return null;
    }
    
    // Eliminar nodo - O(1) si tenemos el nodo
    public void delete(Node node) {
        if (node == null) return;
        
        if (node.prev != null) {
            node.prev.next = node.next;
        } else {
            head = node.next;
        }
        
        if (node.next != null) {
            node.next.prev = node.prev;
        } else {
            tail = node.prev;
        }
        
        size--;
    }
    
    // Tamano
    public int size() {
        return size;
    }
    
    // Imprimir
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder("NULL <-> ");
        Node current = head;
        while (current != null) {
            sb.append("[").append(current.data).append("] <-> ");
            current = current.next;
        }
        sb.append("NULL");
        return sb.toString();
    }
    
    public static void main(String[] args) {
        LinkedList list = new LinkedList();
        
        // Insertar elementos
        list.append(10);
        list.append(20);
        list.append(30);
        list.prepend(5);
        
        System.out.println("Lista: " + list);
        
        // Buscar
        LinkedList.Node found = list.find(20);
        if (found != null) {
            System.out.println("Encontrado: " + found.data);
        }
        
        // Eliminar
        list.delete(found);
        System.out.println("Despues de eliminar 20: " + list);
    }
}
