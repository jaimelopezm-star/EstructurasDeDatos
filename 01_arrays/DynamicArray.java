/**
 * Arrays en Java
 */

import java.util.Arrays;

public class DynamicArray {
    private int[] data;
    private int size;
    private int capacity;
    
    public DynamicArray(int capacity) {
        this.capacity = capacity;
        this.data = new int[capacity];
        this.size = 0;
    }
    
    public DynamicArray() {
        this(10);
    }
    
    // Redimensionar - O(n)
    private void resize() {
        capacity *= 2;
        data = Arrays.copyOf(data, capacity);
    }
    
    // Insertar al final - O(1) amortizado
    public void append(int value) {
        if (size >= capacity) {
            resize();
        }
        data[size++] = value;
    }
    
    // Acceso por indice - O(1)
    public int get(int index) {
        if (index < 0 || index >= size) {
            throw new IndexOutOfBoundsException("Indice fuera de rango");
        }
        return data[index];
    }
    
    // Establecer valor - O(1)
    public void set(int index, int value) {
        if (index < 0 || index >= size) {
            throw new IndexOutOfBoundsException("Indice fuera de rango");
        }
        data[index] = value;
    }
    
    // Busqueda lineal - O(n)
    public int find(int value) {
        for (int i = 0; i < size; i++) {
            if (data[i] == value) {
                return i;
            }
        }
        return -1;
    }
    
    // Eliminar por indice - O(n)
    public void remove(int index) {
        if (index < 0 || index >= size) return;
        
        for (int i = index; i < size - 1; i++) {
            data[i] = data[i + 1];
        }
        size--;
    }
    
    // Tamano actual
    public int size() {
        return size;
    }
    
    // Imprimir
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder("[");
        for (int i = 0; i < size; i++) {
            sb.append(data[i]);
            if (i < size - 1) sb.append(", ");
        }
        sb.append("]");
        return sb.toString();
    }
    
    public static void main(String[] args) {
        DynamicArray arr = new DynamicArray(4);
        
        // Insertar elementos
        arr.append(10);
        arr.append(20);
        arr.append(30);
        arr.append(40);
        arr.append(50);  // Trigger resize
        
        System.out.println("Array: " + arr);
        
        // Acceso O(1)
        System.out.println("Elemento en indice 2: " + arr.get(2));
        
        // Busqueda O(n)
        System.out.println("Indice de 30: " + arr.find(30));
        
        // Eliminar
        arr.remove(1);
        System.out.println("Despues de eliminar indice 1: " + arr);
    }
}
