#DFMDO
#Fundamentos de POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Se crea una clase llamada Carro.
# La clase sirve como plantilla para crear objetos.
class Carro:

    # Se define el constructor de la clase.
    # Este método se ejecuta automáticamente cuando se crea un objeto.
    # self representa al objeto actual.
    # color es un dato que recibirá el objeto.
    def __init__(self, color):

        # Se crea un atributo de instancia llamado color.
        # El atributo pertenece únicamente al objeto que se está creando.
        # Se almacena el valor recibido en el parámetro color.
        self.color = color