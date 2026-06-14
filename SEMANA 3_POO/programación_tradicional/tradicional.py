# Tarea Semana 3 - Programacion Tradicional

def pedir_datos_mascota():
    print("*** REGISTRO DE NUEVA MASCOTA ***")
    nombre = input("Nombre de la mascota: ")
    especie = input("¿Que animal es?: ")
    edad = int(input("Edad de la mascota: "))
    
    datos = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return datos

def mostrar_mascota(mascota):
    print("\n-------------------------------------")
    print("        DATOS DE LA MASCOTA          ")
    print("-------------------------------------")
    print("Nombre:", mascota["nombre"])
    print("Especie:", mascota["especie"])
    print("Edad:", mascota["edad"], "años")
    print("-------------------------------------\n")

# Ejecucion del programa
info_mascota = pedir_datos_mascota()
mostrar_mascota(info_mascota)