# Archivo: programacion_poo/mascota.py

class Mascota:
    def _init_(self, nombre, especie, edad):
        """Constructor para inicializar los atributos de la mascota."""
        self.nombre = nombre       # Atributo
        self.especie = especie     # Atributo
        self.edad = edad           # Atributo

    def mostrar_informacion(self):
        """Método para mostrar los datos del objeto."""
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """Método abstracto simple para simular un sonido genérico."""
        print(f"{self.nombre} está haciendo un sonido característico de su especie.")