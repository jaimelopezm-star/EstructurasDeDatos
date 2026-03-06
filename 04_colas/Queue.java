/**
 * Cola (Queue) en Java
 */

import java.util.NoSuchElementException;

public class Queue {
    private int[] data;
    private int front;
    private int rear;
    private int size;
    private int capacity;
    
    public Queue(int capacity) {
        this.capacity = capacity;
        this.data = new int[capacity];
        this.front = 0;
        this.rear = -1;
        this.size = 0;
    }
    
    public Queue() {
        this(100);
    }
    
    // Enqueue - O(1)
    public void enqueue(int value) {
        if (size == capacity) {
            throw new IllegalStateException("Queue overflow");
        }
        rear = (rear + 1) % capacity;
        data[rear] = value;
        size++;
    }
    
    // Dequeue - O(1)
    public int dequeue() {
        if (isEmpty()) {
            throw new NoSuchElementException("Queue underflow");
        }
        int value = data[front];
        front = (front + 1) % capacity;
        size--;
        return value;
    }
    
    // Front - O(1)
    public int front() {
        if (isEmpty()) {
            throw new NoSuchElementException("Queue vacia");
        }
        return data[front];
    }
    
    // Verificar si esta vacia - O(1)
    public boolean isEmpty() {
        return size == 0;
    }
    
    // Tamano - O(1)
    public int size() {
        return size;
    }
    
    // Imprimir cola
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder("Front -> ");
        int idx = front;
        for (int i = 0; i < size; i++) {
            sb.append("[").append(data[idx]).append("] ");
            idx = (idx + 1) % capacity;
        }
        sb.append("<- Rear");
        return sb.toString();
    }
    
    public static void main(String[] args) {
        Queue queue = new Queue();
        
        // Enqueue elementos
        queue.enqueue(10);
        queue.enqueue(20);
        queue.enqueue(30);
        queue.enqueue(40);
        
        System.out.println("Cola: " + queue);
        
        System.out.println("Front: " + queue.front());
        System.out.println("Dequeue: " + queue.dequeue());
        System.out.println("Dequeue: " + queue.dequeue());
        
        System.out.println("Cola despues de dequeue: " + queue);
        System.out.println("Tamano: " + queue.size());
    }
}
