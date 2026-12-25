
from gestor import GestorEstudiantes

print("================================")
print(" SISTEMA DE GESTIÓN DE ESTUDIANTES")
print("================================")

# Creamos el gestor de estudiantes
gestor = GestorEstudiantes()

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiantes")
    print("4. Eliminar estudiante")
    print("5. Modificar estudiante")
    print("6. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        nombre = input("Nombre del estudiante: ")
        identificacion = input("Identificación: ")

        gestor.registrar_estudiante(nombre, identificacion)

    elif opcion == "2":

        gestor.mostrar_estudiantes()

    elif opcion == "3":

        identificacion = input("Identificación del estudiante a buscar: ")
        gestor.buscar_estudiante(identificacion)

    elif opcion == "4":

        identificacion = input("Identificación del estudiante a eliminar: ")
        gestor.eliminar_estudiante(identificacion)

    elif opcion == "5":

        identificacion = input("Identificación del estudiante a modificar: ")
        gestor.modificar_estudiante(identificacion)

    elif opcion == "6":

        print("Gracias por utilizar el sistema.")
        break

    else:

        print("Opción no válida. Intenta nuevamente.")
