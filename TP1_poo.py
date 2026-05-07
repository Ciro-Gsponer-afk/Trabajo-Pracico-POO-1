class Alumno:
    def __init__(self,Nombre,Apellido,Edad,Curso):
        self.Nombre = Nombre 
        self.Apellido = Apellido
        self.Edad = Edad
        self.Curso = Curso
        
    def Programar(self):
        print(f"El Alumno {self.Nombre} esta programando")
        
Ciro = Alumno("Ciro","Gsponer",14,"6toP")

Ciro.Programar()
    