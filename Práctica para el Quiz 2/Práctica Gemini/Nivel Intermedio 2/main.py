class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self._salario = salario

    def obtener_salario(self):
        return self._salario

    def establecer_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self._salario = nuevo_salario
            print(f"El salrio nuevo es {nuevo_salario}")
        else:
            print(f"Error, el salario es menor a 0")

mi_empleado1 = Empleado("Juan", 1200)
print(mi_empleado1.obtener_salario())
mi_empleado1.establecer_salario(1500)
mi_empleado1.establecer_salario(0)
mi_empleado1.establecer_salario(-3500)
