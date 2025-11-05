class Carpeta:
    def __init__(self, nombre):
        self.nombre = nombre
        self.archivos = []
        self.subcarpetas = []

    def agregar_archivo(self, tamaño_mb):
        self.archivos.append(tamaño_mb)

    def agregar_subcarpeta(self, carpeta_hija):
        self.subcarpetas.append(carpeta_hija)

    def calcular_tamaño_total(self):
        tamaño_directo = sum(self.archivos)
        tamaño_subcarpetas = 0
        for subcarpeta in self.subcarpetas:
            tamaño_subcarpetas += subcarpeta.calcular_tamaño_total()
        tamaño_total = tamaño_directo + tamaño_subcarpetas
        return tamaño_total

proyecto = Carpeta("Proyecto")
proyecto.agregar_archivo(10)

docs = Carpeta("Documentos")
docs.agregar_archivo(30)
proyecto.agregar_subcarpeta(docs)

imagenes = Carpeta("Imagenes")
imagenes.agregar_archivo(5)
imagenes.agregar_archivo(8)
docs.agregar_subcarpeta(imagenes)

codigo = Carpeta("Codigo")
codigo.agregar_archivo(2)
codigo.agregar_archivo(1)
proyecto.agregar_subcarpeta(codigo)

print(f"Calculando tamaño total de '{proyecto.nombre}'...")
tamaño_final = proyecto.calcular_tamaño_total()
print(f"El tamaño total del proyecto es: {tamaño_final} MB")