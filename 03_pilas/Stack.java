/**
 * Pila (Stack) en Java
 */

import java.util.EmptyStackException;

public class Stack {
    private int[] data;
    private int top;
    private int capacity;
    
    public Stack(int capacity) {
        this.capacity = capacity;
        this.data = new int[capacity];
        this.top = -1;
    }
    
    public Stack() {
        this(100);
    }
    
    // Push - O(1)
    public void push(int value) {
        if (top == capacity - 1) {
            throw new StackOverflowError("Stack overflow");
        }
        data[++top] = value;
    }
    
    // Pop - O(1)
    public int pop() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return data[top--];
    }
    
    // Peek - O(1)
    public int peek() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return data[top];
    }
    
    // Verificar si esta vacia - O(1)
    public boolean isEmpty() {
        return top == -1;
    }
    
    // Tamano - O(1)
    public int size() {
        return top + 1;
    }
    
    // Verificar parentesis balanceados
    public static boolean verificarParentesis(String expresion) {
        Stack stack = new Stack();
        
        for (char c : expresion.toCharArray()) {
            if (c == '(' || c == '{' || c == '[') {
                stack.push(c);
            } else if (c == ')' || c == '}' || c == ']') {
                if (stack.isEmpty()) {
                    return false;
                }
                
                char top = (char) stack.pop();
                if ((c == ')' && top != '(') ||
                    (c == '}' && top != '{') ||
                    (c == ']' && top != '[')) {
                    return false;
                }
            }
        }
        
        return stack.isEmpty();
    }
    
    public static void main(String[] args) {
        Stack stack = new Stack();
        
        // Push elementos
        stack.push(10);
        stack.push(20);
        stack.push(30);
        
        System.out.println("Peek: " + stack.peek());
        System.out.println("Pop: " + stack.pop());
        System.out.println("Pop: " + stack.pop());
        System.out.println("Tamano: " + stack.size());
        
        // Verificar parentesis
        System.out.println("\nVerificar parentesis:");
        System.out.println("({[]}) -> " + (verificarParentesis("({[]})") ? "Balanceado" : "No balanceado"));
        System.out.println("({[}) -> " + (verificarParentesis("({[})") ? "Balanceado" : "No balanceado"));
    }
}
