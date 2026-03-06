/**
 * Pila (Stack) en C
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAX_SIZE 100

typedef struct {
    int data[MAX_SIZE];
    int top;
} Stack;

// Crear pila
Stack* stack_create() {
    Stack* stack = (Stack*)malloc(sizeof(Stack));
    stack->top = -1;
    return stack;
}

// Verificar si esta vacia - O(1)
bool stack_is_empty(Stack* stack) {
    return stack->top == -1;
}

// Verificar si esta llena - O(1)
bool stack_is_full(Stack* stack) {
    return stack->top == MAX_SIZE - 1;
}

// Push - O(1)
void stack_push(Stack* stack, int value) {
    if (stack_is_full(stack)) {
        printf("Error: Stack overflow\n");
        return;
    }
    stack->data[++stack->top] = value;
}

// Pop - O(1)
int stack_pop(Stack* stack) {
    if (stack_is_empty(stack)) {
        printf("Error: Stack underflow\n");
        return -1;
    }
    return stack->data[stack->top--];
}

// Peek - O(1)
int stack_peek(Stack* stack) {
    if (stack_is_empty(stack)) {
        printf("Error: Stack vacio\n");
        return -1;
    }
    return stack->data[stack->top];
}

// Tamano - O(1)
int stack_size(Stack* stack) {
    return stack->top + 1;
}

// Liberar memoria
void stack_free(Stack* stack) {
    free(stack);
}

// Verificar parentesis balanceados
bool verificar_parentesis(const char* expresion) {
    Stack* stack = stack_create();
    
    for (int i = 0; expresion[i] != '\0'; i++) {
        char c = expresion[i];
        
        if (c == '(' || c == '{' || c == '[') {
            stack_push(stack, c);
        } else if (c == ')' || c == '}' || c == ']') {
            if (stack_is_empty(stack)) {
                stack_free(stack);
                return false;
            }
            
            char top = stack_pop(stack);
            if ((c == ')' && top != '(') ||
                (c == '}' && top != '{') ||
                (c == ']' && top != '[')) {
                stack_free(stack);
                return false;
            }
        }
    }
    
    bool result = stack_is_empty(stack);
    stack_free(stack);
    return result;
}

int main() {
    Stack* stack = stack_create();
    
    // Push elementos
    stack_push(stack, 10);
    stack_push(stack, 20);
    stack_push(stack, 30);
    
    printf("Peek: %d\n", stack_peek(stack));
    printf("Pop: %d\n", stack_pop(stack));
    printf("Pop: %d\n", stack_pop(stack));
    printf("Tamano: %d\n", stack_size(stack));
    
    // Verificar parentesis
    printf("\nVerificar parentesis:\n");
    printf("({[]}) -> %s\n", verificar_parentesis("({[]})") ? "Balanceado" : "No balanceado");
    printf("({[}) -> %s\n", verificar_parentesis("({[})") ? "Balanceado" : "No balanceado");
    
    stack_free(stack);
    return 0;
}
