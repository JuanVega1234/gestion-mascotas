"""Definición de la clase Mascota."""


class Mascota:
    def __init__(self, nombre, especie, edad):
        # Cada objeto conserva sus propios datos.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n--- Mascota registrada ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad en años: {self.edad}")

    def hacer_sonido(self):
        # La clase decide el sonido a partir de la especie.
        sonidos = {"perro": "¡Guau!", "gato": "¡Miau!"}
        sonido = sonidos.get(self.especie.strip().lower(), "Sonido desconocido")
        print(f"Sonido: {sonido}")
