#DFMDO
# Fundamentos de POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos.
class Perro:

    # Se crea un método llamado ladrar.
    # Un método es una función que está dentro de una clase.
    # self representa al objeto que ejecutará el método.
    def ladrar(self):

        # Esta instrucción muestra un mensaje en pantalla.
        # En este caso, representa el sonido que hace el perro.
        print("Guau")