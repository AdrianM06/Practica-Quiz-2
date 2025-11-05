import math

class Figurageometrica:
    def __init__(self, color):
        self.color = color
    
    def calcular_area(self):
        raise NotImplementedError
    
class Circulo(Figurageometrica):
    def __init__(self, color, radio):
        super().__init__(color)
        self.radio = radio
    
    def calcular_area(self):
        return math.pi * self.radio**2

class Rectangulo(Figurageometrica):
    def __init__(self, color, ancho, alto):
        super().__init__(color)
        self.ancho = ancho
        self.alto = alto
    
    def calcular_area(self):
        return self.ancho * self.alto

def imprimir_area_y_color(figura):
    return f"{figura.calcular_area()}, {figura.color}"

circulo1 = Circulo("azul", 3)
rectangulo2 = Rectangulo("amarillo", 4, 3)

print(imprimir_area_y_color(circulo1))
print(imprimir_area_y_color(rectangulo2))
