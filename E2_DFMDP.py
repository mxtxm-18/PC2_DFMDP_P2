#DFMDO
#POO en Python

import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")

#Crear una clase llamada Perro
class Peroo:

    #Pass indica que la clase esta vacia
    # y que por el momento no tiene atributos
    # ni metodo definidos
    pass