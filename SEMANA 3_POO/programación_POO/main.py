# Archivo principal para ejecutar los objetos
# Como estan en la misma carpeta, la importacion es directa y limpia
from mascota import Mascota

def iniciar_programa():
    print("*** PROGRAMA CON ORIENTACION A OBJETOS ***\n")
    
    # Creamos las dos instancias de mascotas
    animal1 = Mascota("Toby", "Perro", 4)
    animal2 = Mascota("Michi", "Gato", 1)
    
    print("-> Mostrando Mascota 1:")
    animal1.mostrar_informacion()
    animal1.hacer_sonido()
    
    print("\n-> Mostrando Mascota 2:")
    animal2.mostrar_informacion()
    animal2.hacer_sonido()

iniciar_programa()