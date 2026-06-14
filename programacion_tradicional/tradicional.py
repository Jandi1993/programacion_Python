# Archivo: programacion_tradicional/tradicional.py

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los devuelve en un diccionario."""
    print("--- Registro de Mascota (Programación Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    edad = int(input("Ingrese la edad de la mascota: "))
    
    # Guardamos la información en una estructura de datos simple (diccionario)
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota

def mostrar_informacion(mascota):
    """Muestra la información registrada de la mascota de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("---------------------------------")

# Flujo principal del programa
if _name_ == "_main_":
    # Registramos la mascota
    nueva_mascota = registrar_mascota()
    # Mostramos su información
    mostrar_informacion(nueva_mascota)