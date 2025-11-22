class Motor:
def encender(self):
print("Motor encendido")


class Auto:
def __init__(self, motor: Motor):
self.motor = motor # Inyección de dependencia


def arrancar(self):
self.motor.encender()


# Uso
m = Motor()
auto = Auto(m)
auto.arrancar()