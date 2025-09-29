class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años."

class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):

        super().__init__(nombre, edad)
        self.carrera = carrera

    def presentarse(self):

        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

persona1 = Persona("Carlos", 40)
print(persona1.presentarse()) 

estudiante1 = Estudiante("Lucía", 21, "Ingeniería")
print(estudiante1.presentarse()) 
