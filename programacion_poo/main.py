"""Demostración del registro de mascotas con objetos."""

from mascota import Mascota


def main():
    # Creamos dos mascotas con datos de ejemplo.
    luna = Mascota("Luna", "Perro", 3)
    michi = Mascota("Michi", "Gato", 2)

    # Usamos los mismos métodos para mostrar los datos y el sonido de cada una.
    for mascota in (luna, michi):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
