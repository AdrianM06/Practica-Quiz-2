class Profesor:
    def __init__(self, nombre, empleado_id):
        self.nombre = nombre
        self.empleado_id = empleado_id
        self.cursos_asignados = []
    
    def asignar_curso(self, curso):
        self.cursos_asignados.append(curso)
        curso.profesor = self
        return f"El prof. {self.nombre} se ha asignado al curso: {curso.titulo}"

class Curso:
    def __init__(self, codigo, titulo, creditos):
        self.codigo = codigo
        self.titulo = titulo
        self.creditos = creditos
        self.profesor = None
        self.estudiantes_inscritos = []

    def inscribir_estudiante(self, estudiante):
        self.estudiantes_inscritos.append(estudiante)
        return f"El estudiante: {estudiante.nombre} se ha inscrito en el curso: {self.titulo}"
    
    def obtener_profesor(self):
        if self.profesor:
            return f"El profesor del curso {self.titulo} es {self.profesor.nombre}"
        return f"No hay profesores asignados a este curso"

class Estudiante:
    def __init__(self, nombre, matricula, carrera):
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera
        self.cursos_inscritos = []

    def inscribir_a_curso(self, curso):
        self.cursos_inscritos.append(curso)
        curso.inscribir_estudiante(self)
        return f"El estudiante: {self.nombre} se ha inscrito en el curso: {curso.titulo}"

profe1 = Profesor("Juan Pérez", "EMP1230")
curso1 = Curso("ARQ9876", "Arquitectura de Software", 30)
est1 = Estudiante("Ana López", "MAT6543", "Ing. Civil")

print(profe1.asignar_curso(curso1))
print(est1.inscribir_a_curso(curso1))
print(curso1.obtener_profesor())
