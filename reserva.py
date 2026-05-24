class Reserva:

    def __init__(self, cliente, servicio, horas):

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas

    def calcular_total(self):

        return self.servicio.costo * self.horas

    def mostrar(self):

        print("\n========== RESERVA ==========")

        self.cliente.mostrar()

        self.servicio.mostrar()

        print(f"Horas: {self.horas}")
        print(f"Total: {self.calcular_total()}")