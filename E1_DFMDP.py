#DFMDO
#POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")

# Se crea una clase llamada Carro
class Carro:

    # Constructor de la clase
    # Se ejecuta automáticamente al crear un objeto
    def __init__(self, marca, modelo):

        # Se crea el atributo marca
        # y se guarda el valor recibido en el parámetro marca
        self.marca = marca

        # Se crea el atributo modelo
        # y se guarda el valor recibido en el parámetro modelo
        self.modelo = modelo

# Se crea un objeto llamado mi_carro
# La marca será Toyota y el modelo será Corolla
mi_carro = Carro("Toyota", "Corolla")

# Se imprime el atributo marca del objeto mi_carro
print(mi_carro.marca)  # Resultado: Toyota