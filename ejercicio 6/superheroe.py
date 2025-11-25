class SuperHeroe:
    def __init__(self, nombre, anio, casa, bio):
        self.nombre = nombre
        self.anio = anio
        self.casa = casa
        self.bio = bio

    def __str__(self):
        return f"{self.nombre} | {self.anio} | {self.casa} | {self.bio}"
