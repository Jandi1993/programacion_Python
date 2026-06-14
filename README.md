# Tarea Semana 3: Comparación entre Programación Tradicional y POO en Python

*Estudiante:* [Esthela Celinda Cacoango Llangari]  
*Asignatura:* Programación Orientada a Objetos  
*Institución:* Universidad Estatal Amazónica  

---

## Descripción de los Programas
* *programacion_tradicional:* Resuelve el problema utilizando un enfoque estructurado con funciones (registrar_mascota y mostrar_informacion) que manipulan datos de forma directa mediante variables locales y diccionarios, solicitando la entrada por teclado.
* *programacion_poo:* Aborda el problema mediante la abstracción. Define una clase Mascota con atributos propios (nombre, especie, edad) y métodos específicos de comportamiento (mostrar_informacion y hacer_sonido). En el archivo main.py se crean de manera modular múltiples instancias (objetos) independientes basados en dicha clase.

---

## Reflexión sobre las diferencias encontradas

1. *Organización y Estructura:* En la programación tradicional, los datos y las funciones están separados, lo que puede dificultar el mantenimiento a gran escala. En la POO, los datos y los comportamientos que pertenecen a una entidad lógica están encapsulados juntos dentro de un objeto, haciendo el código mucho más ordenado y modular.
2. *Reutilización de Código y Escalabilidad:* Crear una nueva mascota en el enfoque tradicional requiere repetir estructuras de datos o agregar listas complejas. En la POO, la clase funciona como un molde perfecto, permitiendo instanciar de forma masiva e independiente cuantas mascotas sean necesarias sin duplicar código.
3. *Mantenimiento:* Modificar el comportamiento de una entidad en la POO se reduce a editar un único método en la clase (mascota.py), impactando instantáneamente a todos los objetos del sistema, mientras que en el paradigma estructurado puede requerir la reestructuración de múltiples funciones en cadena.