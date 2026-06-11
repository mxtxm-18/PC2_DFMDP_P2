#DFMDO
#Fundamentos de POO en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos.
class Persona:

    # Se define un método llamado saludar.
    # self representa al objeto que ejecuta el método.
    # nombre es un parámetro que recibirá información cuando el método sea llamado.
    def saludar(self, nombre):

        # Se muestra un mensaje en pantalla.
        # La f antes de las comillas indica una f-string.
        # Permite insertar el valor de la variable nombre dentro del texto.
        print(f"Hola, {nombre}")

# Se crea un objeto llamado p a partir de la clase Persona.
p = Persona()

# El objeto p ejecuta el método saludar().
# Se envía el valor "Ana" como argumento al parámetro nombre.
p.saludar("Ana")