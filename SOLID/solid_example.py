class Notificador:
def enviar(self, mensaje):
raise NotImplementedError


class EmailNotificador(Notificador):
def enviar(self, mensaje):
print(f"Enviando email: {mensaje}")


class SMSNotificador(Notificador):
def enviar(self, mensaje):
print(f"Enviando SMS: {mensaje}")


class Alerta:
def __init__(self, notificador: Notificador):
self.notificador = notificador


def enviar_alerta(self, mensaje):
self.notificador.enviar(mensaje)


# Uso
a = Alerta(EmailNotificador())
a.enviar_alerta("Servidor caído")