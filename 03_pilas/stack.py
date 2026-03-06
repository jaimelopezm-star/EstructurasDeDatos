"""
Pilas (Stacks) - Estructuras de Datos


Estructura LIFO (Last In, First Out)

Complejidades:
- Push: O(1)
- Pop: O(1)
- Peek: O(1)
"""

from collections import deque


class Stack:
    """Implementación eficiente de pila usando deque."""
    
    def __init__(self):
        self._data = deque()
    
    def push(self, item):
        """Agregar elemento al tope - O(1)"""
        self._data.append(item)
    
    def pop(self):
        """Remover y retornar elemento del tope - O(1)"""
        if self.is_empty():
            raise IndexError("Pop de pila vacía")
        return self._data.pop()
    
    def peek(self):
        """Ver elemento del tope sin remover - O(1)"""
        if self.is_empty():
            raise IndexError("Peek de pila vacía")
        return self._data[-1]
    
    def is_empty(self):
        """Verificar si está vacía - O(1)"""
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)
    
    def __str__(self):
        return f"Stack({list(self._data)})"


def verificar_parentesis(expresion: str) -> bool:
    """
    Verifica si los paréntesis están balanceados.
    
    Complejidad: O(n) tiempo, O(n) espacio
    
    Ejemplos:
        "({[]})" -> True
        "({[})"  -> False
        "(()"    -> False
    """
    pila = Stack()
    parejas = {')': '(', '}': '{', ']': '['}
    
    for c in expresion:
        if c in '({[':
            pila.push(c)
        elif c in ')}]':
            if pila.is_empty() or pila.pop() != parejas[c]:
                return False
    
    return pila.is_empty()


def evaluar_postfija(expresion: str) -> float:
    """
    Evalúa expresión en notación polaca inversa (RPN).
    
    Ejemplo: "3 4 + 2 *" = (3 + 4) * 2 = 14
    
    Complejidad: O(n)
    """
    pila = Stack()
    operadores = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b,
    }
    
    for token in expresion.split():
        if token in operadores:
            b = pila.pop()
            a = pila.pop()
            resultado = operadores[token](a, b)
            pila.push(resultado)
        else:
            pila.push(float(token))
    
    return pila.pop()


def invertir_cadena(cadena: str) -> str:
    """Invertir cadena usando pila."""
    pila = Stack()
    for char in cadena:
        pila.push(char)
    
    resultado = ""
    while not pila.is_empty():
        resultado += pila.pop()
    
    return resultado


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Pila (Stack)")
    print("=" * 50)
    
    pila = Stack()
    
    # Push
    pila.push(10)
    pila.push(20)
    pila.push(30)
    print(f"Después de push(10,20,30): {pila}")
    
    # Peek
    print(f"Peek: {pila.peek()}")
    
    # Pop
    print(f"Pop: {pila.pop()}")
    print(f"Después de pop: {pila}")
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Verificar Paréntesis")
    print("=" * 50)
    
    expresiones = ["({[]})", "({[})", "(())", "(()", "{[()]}", ""]
    for exp in expresiones:
        resultado = verificar_parentesis(exp)
        print(f'"{exp}" -> {"Balanceado" if resultado else "No balanceado"}')
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Evaluar Notación Polaca Inversa")
    print("=" * 50)
    
    expresiones_rpn = [
        ("3 4 +", "3 + 4"),
        ("3 4 + 2 *", "(3 + 4) * 2"),
        ("5 1 2 + 4 * + 3 -", "5 + ((1 + 2) * 4) - 3"),
    ]
    
    for rpn, infija in expresiones_rpn:
        resultado = evaluar_postfija(rpn)
        print(f'RPN: "{rpn}" = {infija} = {resultado}')
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Invertir Cadena")
    print("=" * 50)
    
    texto = "Hola Mundo"
    print(f'Original: "{texto}"')
    print(f'Invertida: "{invertir_cadena(texto)}"')
