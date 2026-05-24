class Servicio:

    def __init__(self, nombre, costo):

        self.nombre = nombre
        self.costo = costo

    def mostrar(self):

        print(f"Servicio: {self.nombre}")
        print(f"Costo por hora: {self.costo}")