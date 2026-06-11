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
class Perro:

    # Método sonido.
    # Devuelve el sonido característico del perro.
    def sonido(self):

        # Retorna la palabra Guau.
        return "Guau"

# Se crea una clase llamada Gato.
class Gato:

    # Método sonido.
    # Tiene el mismo nombre que el método de la clase Perro.
    def sonido(self):

        # Retorna la palabra Miau.
        return "Miau"

# Se crea una lista llamada animales.
# Dentro de la lista se almacenan objetos de diferentes clases.
animales = [Perro(), Gato()]

# Se recorre cada objeto almacenado en la lista.
for animal in animales:

    # Se ejecuta el método sonido() de cada objeto.
    # Dependiendo del objeto, el resultado será diferente.
    print(animal.sonido())