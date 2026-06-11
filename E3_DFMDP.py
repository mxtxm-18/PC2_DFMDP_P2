#DFMDO
#POO en Python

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

    # Se define el constructor de la clase.
    # Este método se ejecuta automáticamente cuando se crea un objeto.
    # self representa el objeto actual.
    # nombre recibe el nombre del perro.
    # raza recibe la raza del perro.
    def __init__(self, nombre, raza):

        # Se crea el atributo nombre dentro del objeto.
        # self.nombre pertenece al objeto.
        # Se almacena el valor recibido en el parámetro nombre.
        self.nombre = nombre

        # Se crea el atributo raza dentro del objeto.
        # self.raza pertenece al objeto.
        # Se almacena el valor recibido en el parámetro raza.
        self.raza = raza