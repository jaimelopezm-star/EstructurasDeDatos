"""
Colas (Queues) - Estructuras de Datos


Estructura FIFO (First In, First Out)

Complejidades:
- Enqueue: O(1)
- Dequeue: O(1)
- Peek: O(1)
"""

from collections import deque


class Queue:
    """Cola simple usando deque."""
    
    def __init__(self):
        self._data = deque()
    
    def enqueue(self, item):
        """Agregar al final - O(1)"""
        self._data.append(item)
    
    def dequeue(self):
        """Remover del frente - O(1)"""
        if self.is_empty():
            raise IndexError("Dequeue de cola vacía")
        return self._data.popleft()
    
    def front(self):
        """Ver frente sin remover - O(1)"""
        if self.is_empty():
            raise IndexError("Front de cola vacía")
        return self._data[0]
    
    def is_empty(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)
    
    def __str__(self):
        return f"Queue({list(self._data)})"


class CircularQueue:
    """
    Cola circular con buffer fijo.
    
    Útil cuando se conoce el tamaño máximo y se requiere
    memoria predecible (ej: sistemas embebidos).
    """
    
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._data = [None] * capacity
        self._front = 0
        self._rear = -1
        self._size = 0
    
    def enqueue(self, item):
        """Agregar elemento - O(1)"""
        if self.is_full():
            raise OverflowError("Cola circular llena")
        self._rear = (self._rear + 1) % self._capacity
        self._data[self._rear] = item
        self._size += 1
    
    def dequeue(self):
        """Remover elemento - O(1)"""
        if self.is_empty():
            raise IndexError("Dequeue de cola vacía")
        item = self._data[self._front]
        self._data[self._front] = None  # Limpiar referencia
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return item
    
    def front(self):
        """Ver frente - O(1)"""
        if self.is_empty():
            raise IndexError("Cola vacía")
        return self._data[self._front]
    
    def is_empty(self):
        return self._size == 0
    
    def is_full(self):
        return self._size == self._capacity
    
    def __len__(self):
        return self._size
    
    def __str__(self):
        if self.is_empty():
            return "CircularQueue([])"
        elementos = []
        for i in range(self._size):
            idx = (self._front + i) % self._capacity
            elementos.append(self._data[idx])
        return f"CircularQueue({elementos})"


class Deque:
    """
    Deque (Double-Ended Queue) - Cola de doble extremo.
    
    Permite inserción y eliminación en ambos extremos en O(1).
    """
    
    def __init__(self):
        self._data = deque()
    
    def add_front(self, item):
        """Agregar al frente - O(1)"""
        self._data.appendleft(item)
    
    def add_rear(self, item):
        """Agregar al final - O(1)"""
        self._data.append(item)
    
    def remove_front(self):
        """Remover del frente - O(1)"""
        if self.is_empty():
            raise IndexError("Deque vacío")
        return self._data.popleft()
    
    def remove_rear(self):
        """Remover del final - O(1)"""
        if self.is_empty():
            raise IndexError("Deque vacío")
        return self._data.pop()
    
    def front(self):
        """Ver frente - O(1)"""
        if self.is_empty():
            raise IndexError("Deque vacío")
        return self._data[0]
    
    def rear(self):
        """Ver final - O(1)"""
        if self.is_empty():
            raise IndexError("Deque vacío")
        return self._data[-1]
    
    def is_empty(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)
    
    def __str__(self):
        return f"Deque({list(self._data)})"


class PriorityQueue:
    """
    Cola de prioridad usando lista ordenada.
    
    Nota: Para producción, usar heapq o queue.PriorityQueue.
    Esta implementación es didáctica.
    """
    
    def __init__(self):
        self._data = []
    
    def enqueue(self, item, priority: int):
        """Agregar con prioridad (menor número = mayor prioridad) - O(n)"""
        entry = (priority, item)
        # Encontrar posición para mantener orden
        for i, (p, _) in enumerate(self._data):
            if priority < p:
                self._data.insert(i, entry)
                return
        self._data.append(entry)
    
    def dequeue(self):
        """Remover elemento de mayor prioridad - O(1)"""
        if self.is_empty():
            raise IndexError("Cola vacía")
        return self._data.pop(0)[1]
    
    def peek(self):
        """Ver elemento de mayor prioridad - O(1)"""
        if self.is_empty():
            raise IndexError("Cola vacía")
        return self._data[0][1]
    
    def is_empty(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Cola Simple (Queue)")
    print("=" * 50)
    
    cola = Queue()
    
    cola.enqueue("A")
    cola.enqueue("B")
    cola.enqueue("C")
    print(f"Después de enqueue A,B,C: {cola}")
    print(f"Front: {cola.front()}")
    print(f"Dequeue: {cola.dequeue()}")
    print(f"Después de dequeue: {cola}")
    
    print("\n" + "=" * 50)
    print("DEMO: Cola Circular")
    print("=" * 50)
    
    circular = CircularQueue(5)
    
    for i in range(1, 5):
        circular.enqueue(i * 10)
    print(f"Cola circular (capacidad 5): {circular}")
    
    circular.dequeue()
    circular.dequeue()
    print(f"Después de 2 dequeue: {circular}")
    
    circular.enqueue(50)
    circular.enqueue(60)
    print(f"Después de enqueue 50, 60: {circular}")
    
    print("\n" + "=" * 50)
    print("DEMO: Deque (Cola de Doble Extremo)")
    print("=" * 50)
    
    deq = Deque()
    
    deq.add_rear(1)
    deq.add_rear(2)
    deq.add_front(0)
    print(f"Después de add_rear(1,2), add_front(0): {deq}")
    
    print(f"Remove front: {deq.remove_front()}")
    print(f"Remove rear: {deq.remove_rear()}")
    print(f"Estado final: {deq}")
    
    print("\n" + "=" * 50)
    print("DEMO: Cola de Prioridad")
    print("=" * 50)
    
    pq = PriorityQueue()
    
    pq.enqueue("Tarea normal", 3)
    pq.enqueue("Urgente", 1)
    pq.enqueue("Baja prioridad", 5)
    pq.enqueue("Alta prioridad", 2)
    
    print("Procesando en orden de prioridad:")
    while not pq.is_empty():
        print(f"  -> {pq.dequeue()}")
