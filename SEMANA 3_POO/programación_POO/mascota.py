# Definicion de la clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Mascota -> Nombre: {self.nombre}, Tipo: {self.especie}, Edad: {self.edad} años")

    def hacer_sonido(self):
        tipo_animal = self.especie.lower()
        if "perro" in tipo_animal:
            print(f"{self.nombre} dice: Guau guau!")
        elif "gato" in tipo_animal:
            print(f"{self.nombre} dice: Miau miau!")
        else:
            print(f"{self.nombre} hace un sonido normal de su especie.")