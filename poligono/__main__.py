from rich import print
from poligono import *

def main():
    q1 = Quadrado(14)
    print("Perímetro do quadrado:", q1.perimetro()) 
    print("Área do quadrado:", q1.area())  

    c = Circulo(12)

    print(f"Perímetro do circulo: {c.perimetro():.1f}") 
    print(f"Área do circulo: {c.area():.1f}")     

if __name__ == "__main__":
    main()