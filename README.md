# Sistema de gestión de mascotas

**Estudiante:** Juan Jose Vega Andaluz

## Programación tradicional

El programa solicita por teclado el nombre, la especie y la edad en años cumplidos de una mascota. La función `registrar_mascota()` devuelve esos tres valores y `mostrar_informacion()` los presenta en pantalla.

## Programación orientada a objetos

La clase `Mascota` guarda el nombre, la especie y la edad como atributos. El archivo `main.py` crea dos mascotas de ejemplo y llama a `mostrar_informacion()` y `hacer_sonido()` para cada una.

## Cómo ejecutar los programas

Abre una terminal en la carpeta del proyecto. Con Python 3 instalado, ejecuta el comando del programa que quieras probar.

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

Si tu equipo usa `python3`, reemplaza `python` por `python3` en ambos comandos.

## Reflexión

En la solución tradicional, los datos se guardan en variables y se pasan a la función que los muestra. Este enfoque resulta sencillo cuando el programa solo registra una mascota. En el enfoque orientado a objetos, cada mascota reúne sus datos y comportamientos. Eso permite crear varias mascotas y llamar a los mismos métodos para cada una.

La abstracción se aprecia en `hacer_sonido()`. Desde `main.py` basta con llamar al método y la clase se encarga de elegir el sonido según la especie.
