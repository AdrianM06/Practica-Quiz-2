class Producto:
    def __init__(self, nombre, precio, cantidad_stock):
        self.nombre = nombre
        self.precio = precio
        self.cantidad_stock = cantidad_stock
    
    def obtener_informacion(self):
        return f"--{self.nombre}, --Precio: {self.precio}, --Cantidad: {self.cantidad_stock}"
    
    def vender(self, cantidad):
        if cantidad <= self.cantidad_stock:
            self.cantidad_stock -= cantidad
            return f"Se han vendido {cantidad} item(s) de {self.nombre}"
        else:
            return f"Error, hay menos de {cantidad} item(s) de {self.nombre}"

camiseta = Producto("Gucci", 15.50, 20)
pantalon = Producto("Prada", 20.50, 13)

print(camiseta.obtener_informacion())
print(pantalon.obtener_informacion())

print(camiseta.vender(5))
print(pantalon.vender(15))
