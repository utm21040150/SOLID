class Producto:
def crear(self):
raise NotImplementedError


class ProductoA(Producto):
def crear(self):
return "Producto A creado"


class ProductoB(Producto):
def crear(self):
return "Producto B creado"


class Creador:
def factory_method(self, tipo):
if tipo == "A":
return ProductoA()
elif tipo == "B":
return ProductoB()
else:
raise ValueError("Tipo inválido")


# Uso
creador = Creador()
producto = creador.factory_method("A")
print(producto.crear())