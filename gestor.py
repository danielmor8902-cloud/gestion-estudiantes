import json
from estudiante import Estudiante


class GestorEstudiantes:

    def __init__(self):
        self.estudiantes = []
        self.cargar_estudiantes()

    def guardar_estudiantes(self):
        datos = []

        for estudiante in self.estudiantes:
            datos.append({
                "nombre": estudiante.nombre,
                "identificacion": estudiante.identificacion
            })

        with open("estudiantes.json", "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

    def cargar_estudiantes(self):
        try:
            with open("estudiantes.json", "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

                for dato in datos:
                    estudiante = Estudiante(
                        dato["nombre"],
                        dato["identificacion"]
                    )
                    self.estudiantes.append(estudiante)

        except FileNotFoundError:
            self.estudiantes = []

    def registrar_estudiante(self, nombre, identificacion):

        for estudiante in self.estudiantes:
            if estudiante.identificacion == identificacion:
                print("Error: ya existe un estudiante con esa identificación.")
                return

        nuevo_estudiante = Estudiante(nombre, identificacion)

        self.estudiantes.append(nuevo_estudiante)

        self.guardar_estudiantes()

        print("Estudiante registrado correctamente.")

    def mostrar_estudiantes(self):

        print("\n--- LISTA DE ESTUDIANTES ---")

        if len(self.estudiantes) == 0:
            print("No hay estudiantes registrados.")

        else:
            for estudiante in self.estudiantes:
                print("Nombre:", estudiante.nombre)
                print("Identificación:", estudiante.identificacion)
                print("--------------------------")

    def buscar_estudiante(self, identificacion):

        encontrado = False

        for estudiante in self.estudiantes:

            if estudiante.identificacion == identificacion:

                print("\nEstudiante encontrado:")
                print("Nombre:", estudiante.nombre)
                print("Identificación:", estudiante.identificacion)

                encontrado = True
                break

        if encontrado == False:
            print("No se encontró ningún estudiante.")

    def eliminar_estudiante(self, identificacion):

        eliminado = False

        for estudiante in self.estudiantes:

            if estudiante.identificacion == identificacion:

                self.estudiantes.remove(estudiante)

                self.guardar_estudiantes()

                print("Estudiante eliminado correctamente.")

                eliminado = True
                break

        if eliminado == False:
            print("No se encontró ningún estudiante con esa identificación.")

    def modificar_estudiante(self, identificacion):

        encontrado = False

        for estudiante in self.estudiantes:

            if estudiante.identificacion == identificacion:

                print("\nEstudiante encontrado.")
                print("Nombre actual:", estudiante.nombre)

                nuevo_nombre = input("Ingresa el nuevo nombre: ")

                estudiante.nombre = nuevo_nombre

                self.guardar_estudiantes()

                print("Estudiante modificado correctamente.")

                encontrado = True
                break

        if encontrado == False:
            print("No se encontró ningún estudiante con esa identificación.")