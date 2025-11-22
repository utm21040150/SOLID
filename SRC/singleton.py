class Configuracion:
_instancia = None


def __new__(cls):
if cls._instancia is None:
cls._instancia = super().__new__(cls)
cls._instancia.valor = "Configuración inicial"
return cls._instancia


# Uso
c1 = Configuracion()
c2 = Configuracion()
print(c1 is c2) # True