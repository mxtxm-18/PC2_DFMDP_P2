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
# La clase servirá como plantilla para crear objetos.
class Carro:

    # Se crea un atributo de clase llamado ruedas.
    # Este atributo pertenece a la clase Carro.
    # Todos los objetos creados a partir de esta clase
    # compartirán este mismo valor.
    ruedas = 4

# Se muestra el valor del atributo de clase ruedas.
# No es necesario crear un objeto para acceder a él.
# Se accede directamente utilizando el nombre de la clase.
print(Carro.ruedas)