class Estudiante:

    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Identificación:", self.identificacion)