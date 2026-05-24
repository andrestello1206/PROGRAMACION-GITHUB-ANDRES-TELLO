from cliente import Cliente
from servicio import Servicio
from reserva import Reserva

print("\n========== GITHUB ANDRES TELLO ==========\n")

# Crear cliente
cliente1 = Cliente(
    "Andres",
    "1206",
    "andres@gmail.com"
)

# Crear servicios
servicio1 = Servicio(
    "Reserva Sala",
    50
)

servicio2 = Servicio(
    "Alquiler Equipo",
    80
)

# Crear reservas
reserva1 = Reserva(cliente1, servicio1, 2)
reserva2 = Reserva(cliente1, servicio2, 3)

# Mostrar reservas
reserva1.mostrar()
reserva2.mostrar()

print("\nSistema funcionando correctamente.")