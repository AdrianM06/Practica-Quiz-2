class Dispositivo:
    def __init__(self, nombre):
        self.nombre = nombre

class Conectable:
    def __init__(self):
        self._conectado = False
    
    def conectar(self):
        self._conectado = True
        return "Se ha conectado"
    
    def desconectar(self):
        self._conectado = False
        return "Se ha desconectado"

class Bateria:
    def __init__(self):
        self._nivel_carga = 100
    
    def cargar(self):
        self._nivel_carga = 100
        return "Batería cargada al 100%"

class Smartphone(Dispositivo, Conectable, Bateria):
    def __init__(self, nombre):
        super().__init__(nombre)
        Conectable.__init__(self)
        Bateria.__init__(self)


mi_telefono = Smartphone("Xiaomi")
print(mi_telefono.conectar())
print(mi_telefono.cargar())
print(mi_telefono.nombre)
