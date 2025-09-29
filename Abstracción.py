# Ejercicio 1
from abc import ABC, abstractmethod

class Figura(ABC):
    @abstractmethod
    def area(self):

        pass

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        
        return self.lado * self.lado

cuadrado = Cuadrado(4)
print(f"Área del cuadrado: {cuadrado.area()}") 


# Ejercicio 2 

class Animal(ABC):
    @abstractmethod
    def hacer_sonido(self):

        pass

class Perro(Animal):
    def hacer_sonido(self):

        return "Guau!"

perro = Perro()
print(f"El perro dice: {perro.hacer_sonido()}")  
