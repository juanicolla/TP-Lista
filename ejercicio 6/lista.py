from nodo import Nodo

class Lista:
    def __init__(self):
        self.head = None

    def insert(self, data):
        nodo = Nodo(data)
        nodo.next = self.head
        self.head = nodo

    def delete(self, nombre):
        prev = None
        actual = self.head

        while actual:
            if actual.data.nombre == nombre:
                if prev:
                    prev.next = actual.next
                else:
                    self.head = actual.next
                return True
            prev = actual
            actual = actual.next
        return False

    def search(self, nombre):
        actual = self.head
        while actual:
            if actual.data.nombre == nombre:
                return actual.data
            actual = actual.next
        return None

    def traverse(self):
        actual = self.head
        while actual:
            yield actual.data
            actual = actual.next
