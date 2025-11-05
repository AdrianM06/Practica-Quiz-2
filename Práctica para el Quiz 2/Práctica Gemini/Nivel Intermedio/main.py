class Libro:
    def __init__(self, titulo, autor, año):
        self.titulo = titulo
        self.autor = autor
        self.año = año
    
    def __str__(self):
        return f"--Titulo: {self.titulo}, --Autor: {self.autor}, --Año: {self.año}"
    
class Biblioteca:
    def __init__(self):
        self.catalogo = []
    
    def agregar_libro(self, libro):
        self.catalogo.append(libro)
        print(f"Libro agregado : {libro.titulo}")
    
    def buscar_por_titulo(self, titulo):
        for libro in self.catalogo:
            if libro.titulo.lower() == titulo.lower():
                return libro
        else:
            return None

mi_libro = Libro("Crónica de una muerte anunciada", "Gabriel García Marquez", 1928)
mi_biblioteca = Biblioteca()

print(mi_biblioteca.agregar_libro(mi_libro))
libro_encontrado1 = mi_biblioteca.buscar_por_titulo(mi_libro.titulo)
print(libro_encontrado1)
libro_encontrado2 = mi_biblioteca.buscar_por_titulo("Cien años de soledad")
print(libro_encontrado2)