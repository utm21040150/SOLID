class Observador:
def actualizar(self, mensaje):
pass


class Sujeto:
def __init__(self):
self.observadores = []


def agregar(self, obs):
self.observadores.append(obs)


def notificar(self, mensaje):
for obs in self.observadores:
obs.actualizar(mensaje)


class Usuario(Observador):
def actualizar(self, mensaje):
print(f"Notificación recibida: {mensaje}")


# Uso
s = Sujeto()
s.agregar(Usuario())
s.notificar("Sistema actualizado")