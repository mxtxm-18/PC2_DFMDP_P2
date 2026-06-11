#DFMDO
#Fundamentos de POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Se crea una clase.
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase.
class NombreClase:

    # Se define el método constructor.
    # __init__ se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # atributo1 y atributo2 son parámetros que recibirá el constructor.
    def __init__(self, atributo1, atributo2):

        # Se crea el atributo atributo1 dentro del objeto.
        # Se almacena el valor recibido en el parámetro atributo1.
        self.atributo1 = atributo1

        # Se crea el atributo atributo2 dentro del objeto.
        # Se almacena el valor recibido en el parámetro atributo2.
        self.atributo2 = atributo2