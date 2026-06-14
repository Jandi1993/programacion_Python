# Archivo: programacion_poo/main.py
from mascota import Mascota

if _name_ == "_main_":
    print("--- Gestión de Mascotas (Programación Orientada a Objetos) ---\n")
    
    # Creación (instanciación) de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)
    
    # Ejecución de los métodos definidos para el primer objeto
    print("Datos de la primera mascota:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    print("\n------------------------------------------------\n")
    
    # Ejecución de los métodos definidos para el segundo objeto
    print("Datos de la segunda mascota:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()