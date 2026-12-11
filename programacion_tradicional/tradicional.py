"""Registro de una mascota mediante variables y funciones."""


def registrar_mascota():
    # Solicitamos los datos de la mascota por teclado.
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()

    # Repetimos la pregunta si la edad no es un entero válido.
    while True:
        try:
            edad = int(input("Edad en años cumplidos: "))
            if edad >= 0:
                break
        except ValueError:
            pass
        print("Ingresa un número entero mayor o igual a cero.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print("\n--- Mascota registrada ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad en años: {edad}")


if __name__ == "__main__":
    print("Registro de mascota")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)
