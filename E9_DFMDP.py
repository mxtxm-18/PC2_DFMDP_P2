#DFMDO
#Fundamentos de POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos de tipo Perro.
class Perro:

    # Se define un método llamado ladra.
    # Un método es una función que pertenece a una clase.
    # self representa al objeto que ejecutará el método.
    def ladra(self):

        # Muestra en pantalla el sonido que hace el perro.
        print("Guau")

# Se crea un objeto llamado mi_perro
# a partir de la clase Perro.
mi_perro = Perro()

# El objeto mi_perro ejecuta el método ladra().
# Al ejecutarse, se mostrará el mensaje "Guau".
mi_perro.ladra()