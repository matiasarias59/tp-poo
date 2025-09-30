""" ----------------- Utils ----------------- """

def strInput(msj : str) -> str:
    while True:
        try:
            txt = input(msj).strip()

            if txt:
                return txt 
            else: 
                raise ValueError("No se puede ingresar texto vacío")
        except ValueError as e:
            print(f"Ocurrió un error: {e}") 

""" ----------------------------------------- """

class Curso:
    def __init__(self, nombre: str, codigo: str, profesor: str, capacidad: int):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__profesor = profesor 
        self.__capacidad = capacidad
        self.__estudiantesInscriptos=[]
    def getCodigo (self):
        return  self.__codigo

    def agregarEstudiante(self,estudiante):
        if self.cuposDisponibles() and estudiante not in self.__estudiantesInscriptos :
            self.__estudiantesInscriptos.append(estudiante)
            return True
        else: 
            return False

    def bajaEstudiante(self, estudiante):
        if estudiante in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.remove(estudiante)
            return True
        else: 
            return False         
    
    def cuposDisponibles(self):
        if self.__capacidad > len(self.__estudiantesInscriptos):
            return True
        else: 
            return False   
    
    def getEstudiantes(self):
        return self.__estudiantesInscriptos
    
    def getCapacidad(self):
        return self.__capacidad
    
    def __str__(self):
        return f"{self.__codigo} - {self.__nombre} - Profesor: {self.__profesor}"

class Estudiante:
    def __init__ (self, nombre : str, apellido : str, matricula : str, carrera : str):
        self.__nombre= nombre    
        self.__apellido= apellido    
        self.__matricula= matricula    
        self.__carrera= carrera  
        self.__cursos= []

    def getMatricula(self) -> str:
        return self.__matricula
    
    def inscribeCurso(self, curso : Curso):
        if curso.agregarEstudiante(self):
            self.__cursos.append(curso)
    
    def bajaCurso(self, curso: Curso):
        if curso.bajaEstudiante(self):
            self.__cursos.remove(curso)
    
    def getCursos(self):
        return self.__cursos

    def __str__(self):
        return f"{self.__nombre} {self.__apellido} - {self.__matricula} - {self.__carrera}"


class Facultad:
    def __init__(self ):
        self.__estudiantes=[Estudiante("Agustin","Gomez","39000123","Lic. Economia"),
                            Estudiante("Leonel","Zapata","41234516","Lic. Quimica"),
                            Estudiante("Joana","Ezquivel","41159753","Ing. Electrica"),
                            Estudiante("Mauro","Lopez","30456123","Lic. Sistemas"),
            
        ]
        self.__cursos=[Curso("Matematica","01","Juan Guzman",25),
                       Curso("Estadistica","02","Lorena Fazi",20),
                       Curso("Literatura","03","Pedro Gallegos",30)]
    
    def altaCurso(self, nombre, codigo, profesor, capacidad):
        nuevoCurso = Curso(nombre, codigo, profesor, capacidad)
        self.__cursos.append(nuevoCurso)
        print("Curso agregado correctamente")

    def bajaCurso(self, codigo):
        curso = self.getCurso(codigo)
        if curso:
            self.__cursos.remove(curso)
            for estudiante in self.__estudiantes:
                estudiante.bajaCurso(curso)
            print("Curso eliminado correctamente")
        else:
            print("Curso no encontrado")
        
    def altaEstudiante(self, nombre: str, apellido: str, matricula: str, carrera: str):

        nuevoEstudiante= Estudiante (nombre, apellido, matricula, carrera)
        
        if nuevoEstudiante not in self.__estudiantes:
            self.__estudiantes.append(nuevoEstudiante)
            print("Estudiante agregado exitosamente")

        else: 
            print("Estudiante ya existe")

    def bajaEstudiante(self, matricula: str):

        hayEstudiantes, estudiante = self.getEstudiante(matricula)

        if hayEstudiantes == True :  
            self.__estudiantes.remove (estudiante)
            print("\nAlumno eliminado con exito")

    def getEstudiante(self, matricula: str):        
        for estudiante in self.__estudiantes:
            if estudiante.getMatricula() == matricula: 
                return True, estudiante
    
        return False, None
            
    def getCurso(self, codigo: str):
        for curso in self.__cursos: 
            if curso.getCodigo() == codigo:
                return curso
        
    def inscribeEstudianteCurso(self,matricula,codigo):
        hayEstudiante, estudiante= self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        
        if hayEstudiante: estudiante.inscribeCurso(curso)
        print("Alumno agregado correctamente")
           
    def bajaEstudianteCurso(self, matricula: str, codigoCurso: str):

        curso = self.getCurso(codigoCurso)

        hayEstudiante, estudiante = self.getEstudiante(matricula)


        if hayEstudiante and curso in estudiante.getCursos():
            estudiante.bajaCurso(curso)
            print("Alumno eliminado correctamente")
            


    def mostrarListaCursos(self, muestraCupos = False):


        for curso in self.__cursos:
            if muestraCupos: 
                cuposDisponibles = curso.getCapacidad() - len(curso.getEstudiantes())

                print(f"{curso} | Cupos Disponibles: {cuposDisponibles}\n")    

            else: 
                print(curso)    

    def mostrarListaAlumnos(self):
        for estudiante in self.__estudiantes:
            cursosEstudiante = estudiante.getCursos()
            print(estudiante)
            for curso in cursosEstudiante:
                print(curso)
            print("-"*15)

    def mostrarListaAlumnosCurso(self, codigo):
        curso = self.getCurso(codigo)
        if curso:
            print(curso)
            for estudiante in curso.getEstudiantes():
                print(f"\n{estudiante}")
        
        
           
# #############################   

facultad = Facultad()

opcion = 0
 

while opcion != 10 :
    print("\nBienvenido\n")    
    print("1. Crear un alumno.")
    print("2. Dar de baja alumno del sistema.")
    print("3. Inscribir un alumno a un curso.")
    print("4. Dar de baja un alumno de un curso.")
    print("5. Consultar alumnos.")
    print("6. Consultar alumnos dentro de un curso.")
    print("7. Agregar un curso nuevo.")
    print("8. Eliminar un curso.")
    print("9. Consultar cursos.")
    print("10. Salir del sistema.")
    
    
    opcion = int(input("\nIngrese la opcion que desea ejecutar: "))
   
    if opcion == 1:
        print("Agregar nuevo alumno\n")
        nombre= strInput("Ingrese su nombre: ")
        apellido= strInput("Ingrese su apellido: ")
        matricula= strInput("Ingrese su matricula: ")
        carrera= strInput("Ingrese su carrera: ")
        
        
        facultad.altaEstudiante(nombre, apellido, matricula, carrera)
    
    elif opcion == 2:
        print("Dar de baja alumno.\n")
        matricula= strInput("Ingrese su matricula: ")
        
        facultad.bajaEstudiante(matricula)
    
    elif opcion == 3:
        print("Inscribir alumno a curso\n")
        matricula= input("Ingrese su matricula: ")

        hayEstudiante, estudiante = facultad.getEstudiante(matricula)
        if hayEstudiante: 
            print(estudiante)
        else: 
            print("Alumno no encontrado\n")
            continue

        facultad.mostrarListaCursos()
        
        codigo= strInput("Ingrese codigo de curso: ")
     
        facultad.inscribeEstudianteCurso(matricula,codigo)

    elif opcion == 4:
        print("Eliminar alumno de curso\n")
        matricula= strInput("Ingrese su matricula: ")

        codigoCurso = strInput("Ingrese codigo de curso:  ")
        
        facultad.bajaEstudianteCurso(matricula, codigoCurso)
    
    elif opcion == 5:
        print("Lista de alumnos\n")
        facultad.mostrarListaAlumnos()

    elif opcion == 6: 
        print("Lista de alumnos por curso\n")
        codigo= strInput("Ingrese codigo de curso: ")

        facultad.mostrarListaAlumnosCurso(codigo)
    
    elif opcion == 7:
        print("Agregar nuevo curso\n") 

        nombre= strInput("Ingrese nombre de curso: ")
        codigo= strInput("Ingrese codigo de curso: ")
        profesor= strInput("Ingrese profersor de curso: ")
        capacidad = int(input("Ingrese capacidad de curso: "))

        facultad.altaCurso(nombre, codigo, profesor, capacidad)

    elif opcion == 8:
        print("Eliminar curso\n")

        facultad.mostrarListaCursos()

        codigo= strInput("\nIngrese codigo de curso: ")

        facultad.bajaCurso(codigo) 

    elif opcion == 9:
        print("Listado de cursos\n")

        facultad.mostrarListaCursos(True)


    elif opcion == 10:
        exit()