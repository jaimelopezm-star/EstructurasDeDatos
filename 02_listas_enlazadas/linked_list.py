"""
Listas Enlazadas - Estructuras de Datos

Complejidades:
- Acceso: O(n)
- Búsqueda: O(n)
- Inserción: O(1) con referencia al nodo
- Eliminación: O(1) con referencia al nodo
"""


class Node:
    """Nodo para lista doblemente enlazada."""
    __slots__ = ['data', 'prev', 'next']  # Optimización de memoria
    
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Lista doblemente enlazada con operaciones O(1) en extremos."""
    
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
    
    def __len__(self):
        return self._size
    
    def append(self, data):
        """Insertar al final - O(1)"""
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1
    
    def prepend(self, data):
        """Insertar al inicio - O(1)"""
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self._size += 1
    
    def delete(self, node):
        """Eliminar nodo dado - O(1)"""
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        
        self._size -= 1
    
    def find(self, data):
        """Buscar elemento - O(n)"""
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None
    
    def __iter__(self):
        """Iterador para recorrer la lista"""
        current = self.head
        while current:
            yield current.data
            current = current.next
    
    def reverse_iter(self):
        """Iterador reverso (ventaja de lista doble)"""
        current = self.tail
        while current:
            yield current.data
            current = current.prev
    
    def to_list(self):
        """Convertir a lista de Python"""
        return list(self)
    
    def __str__(self):
        return " <-> ".join(str(x) for x in self)


# Lista Simple (para comparación)
class SimpleNode:
    """Nodo para lista simple."""
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    """Lista simplemente enlazada."""
    
    def __init__(self):
        self.head = None
        self._size = 0
    
    def __len__(self):
        return self._size
    
    def append(self, data):
        """Insertar al final - O(n)"""
        new_node = SimpleNode(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
    
    def prepend(self, data):
        """Insertar al inicio - O(1)"""
        new_node = SimpleNode(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1
    
    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next
    
    def __str__(self):
        return " -> ".join(str(x) for x in self) + " -> NULL"


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Lista Doblemente Enlazada")
    print("=" * 50)
    
    dll = DoublyLinkedList()
    
    # Insertar elementos
    dll.append(10)
    dll.append(20)
    dll.append(30)
    dll.prepend(5)
    
    print(f"Lista: {dll}")
    print(f"Tamaño: {len(dll)}")
    
    # Buscar y eliminar
    nodo = dll.find(20)
    if nodo:
        print(f"Encontrado: {nodo.data}")
        dll.delete(nodo)
        print(f"Después de eliminar 20: {dll}")
    
    # Recorrido reverso
    print(f"Reverso: {list(dll.reverse_iter())}")
    
    print("\n" + "=" * 50)
    print("DEMO: Lista Simple")
    print("=" * 50)
    
    sll = SinglyLinkedList()
    sll.append(1)
    sll.append(2)
    sll.append(3)
    sll.prepend(0)
    
    print(f"Lista: {sll}")
    print(f"Tamaño: {len(sll)}")
