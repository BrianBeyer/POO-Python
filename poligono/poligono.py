from abc import ABC, abstractmethod
class Poligono(ABC):
    def __init__(self, qtd_lados = 0):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro():
        pass
    @abstractmethod
    def area():
        pass
    
class Quadrado(Poligono):
    def __init__(self, lado=1):
        super().__init__(4)
        self.lado = lado
    def perimetro(self):
        return 4* self.lado
    def area(self):
        return self.lado ** 2
    
class Circulo(Poligono):
    def __init__(self, raio=1):
        super().__init__(qtd_lados=0)
        self.raio = raio
    def perimetro(self):
        return 2 * 3.14 * self.raio
    def area(self):
        return 3.14 * (self.raio ** 2)
        
        