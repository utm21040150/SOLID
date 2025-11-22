class Estrategia:
def ejecutar(self, a, b):
pass


class Suma(Estrategia):
def ejecutar(self, a, b):
return a + b


class Resta(Estrategia):
def ejecutar(self, a, b):
return a - b


class Calculadora:
def __init__(self, estrategia: Estrategia):
self.estrategia = estrategia


def operar(self, a, b):
return self.estrategia.ejecutar(a, b)


# Uso
calc = Calculadora(Suma())
print(calc.operar(3, 2))