class Jedi:
    def __init__(self, nombre, maestros, colores_sable, especie):
        self.nombre = nombre
        self.maestros = maestros          # lista de maestros
        self.colores_sable = colores_sable  # lista de colores
        self.especie = especie

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Maestros: {', '.join(self.maestros)}\n"
            f"Sables: {', '.join(self.colores_sable)}\n"
            f"Especie: {self.especie}\n"
        )
