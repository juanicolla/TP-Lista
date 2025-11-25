from nodo import Nodo

class Lista:
    def __init__(self):
        self.head = None

    def insert(self, data):
        nodo = Nodo(data)
        nodo.next = self.head
        self.head = nodo

    def traverse(self):
        actual = self.head
        while actual:
            yield actual.data
            actual = actual.next

    def search(self, nombre):
        actual = self.head
        while actual:
            if actual.data.nombre == nombre:
                return actual.data
            actual = actual.next
        return None
