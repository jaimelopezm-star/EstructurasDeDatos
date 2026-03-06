/**
 * Tabla Hash con Encadenamiento en Java
 */

import java.util.*;

public class HashTable<K, V> {
    
    private static class Entry<K, V> {
        K key;
        V value;
        Entry<K, V> next;
        
        Entry(K key, V value) {
            this.key = key;
            this.value = value;
            this.next = null;
        }
    }
    
    private Entry<K, V>[] buckets;
    private int size;
    private int count;
    private static final double LOAD_FACTOR_THRESHOLD = 0.75;
    
    @SuppressWarnings("unchecked")
    public HashTable(int initialCapacity) {
        this.size = initialCapacity;
        this.count = 0;
        this.buckets = new Entry[initialCapacity];
    }
    
    public HashTable() {
        this(16);
    }
    
    // Funcion hash
    private int hash(K key) {
        return Math.abs(key.hashCode()) % size;
    }
    
    // Insertar - O(1) promedio
    public void put(K key, V value) {
        // Redimensionar si es necesario
        if ((double) count / size >= LOAD_FACTOR_THRESHOLD) {
            resize();
        }
        
        int index = hash(key);
        Entry<K, V> current = buckets[index];
        
        // Buscar si la clave ya existe
        while (current != null) {
            if (current.key.equals(key)) {
                current.value = value;  // Actualizar
                return;
            }
            current = current.next;
        }
        
        // Insertar nuevo nodo al inicio
        Entry<K, V> newEntry = new Entry<>(key, value);
        newEntry.next = buckets[index];
        buckets[index] = newEntry;
        count++;
    }
    
    // Buscar - O(1) promedio
    public V get(K key) {
        int index = hash(key);
        Entry<K, V> current = buckets[index];
        
        while (current != null) {
            if (current.key.equals(key)) {
                return current.value;
            }
            current = current.next;
        }
        
        return null;
    }
    
    // Verificar si contiene clave
    public boolean containsKey(K key) {
        return get(key) != null;
    }
    
    // Eliminar - O(1) promedio
    public V remove(K key) {
        int index = hash(key);
        Entry<K, V> current = buckets[index];
        Entry<K, V> prev = null;
        
        while (current != null) {
            if (current.key.equals(key)) {
                if (prev != null) {
                    prev.next = current.next;
                } else {
                    buckets[index] = current.next;
                }
                count--;
                return current.value;
            }
            prev = current;
            current = current.next;
        }
        
        return null;
    }
    
    // Redimensionar tabla
    @SuppressWarnings("unchecked")
    private void resize() {
        int newSize = size * 2;
        Entry<K, V>[] oldBuckets = buckets;
        buckets = new Entry[newSize];
        size = newSize;
        count = 0;
        
        // Reinsertar todos los elementos
        for (Entry<K, V> head : oldBuckets) {
            Entry<K, V> current = head;
            while (current != null) {
                put(current.key, current.value);
                current = current.next;
            }
        }
    }
    
    // Obtener todas las claves
    public List<K> keys() {
        List<K> keyList = new ArrayList<>();
        for (Entry<K, V> bucket : buckets) {
            Entry<K, V> current = bucket;
            while (current != null) {
                keyList.add(current.key);
                current = current.next;
            }
        }
        return keyList;
    }
    
    public int size() {
        return count;
    }
    
    public boolean isEmpty() {
        return count == 0;
    }
    
    public double loadFactor() {
        return (double) count / size;
    }
    
    // Imprimir tabla
    public void printTable() {
        System.out.println("\nTabla Hash (Encadenamiento):");
        System.out.println("Tamano: " + size + ", Elementos: " + count);
        System.out.printf("Factor de carga: %.2f%n%n", loadFactor());
        
        for (int i = 0; i < size; i++) {
            System.out.print("Bucket[" + i + "]: ");
            Entry<K, V> current = buckets[i];
            
            if (current == null) {
                System.out.print("(vacio)");
            }
            
            while (current != null) {
                System.out.print("[" + current.key + ": " + current.value + "]");
                if (current.next != null) System.out.print(" -> ");
                current = current.next;
            }
            System.out.println();
        }
    }
    
    public static void main(String[] args) {
        HashTable<String, Integer> table = new HashTable<>(10);
        
        // Insertar elementos
        table.put("manzana", 10);
        table.put("banana", 20);
        table.put("cereza", 30);
        table.put("durazno", 40);
        table.put("uva", 50);
        table.put("fresa", 60);
        table.put("naranja", 70);
        
        table.printTable();
        
        // Buscar
        System.out.println("\n\"banana\": " + table.get("banana"));
        System.out.println("\"kiwi\": " + table.get("kiwi"));
        
        // Verificar existencia
        System.out.println("Contiene \"uva\": " + table.containsKey("uva"));
        
        // Eliminar
        System.out.println("\nEliminando \"cereza\"...");
        table.remove("cereza");
        
        table.printTable();
        
        // Listar claves
        System.out.println("\nClaves: " + table.keys());
    }
}
