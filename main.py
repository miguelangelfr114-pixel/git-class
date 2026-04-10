from agregar import agregar_tarea
from eliminar import eliminar_tarea
from modificar import modificar_tarea
 

def menu():
    while True:
        print("=============================")
        print("       MENÚ DE TAREAS        ")
        print("=============================")
        print("  1. Agregar tarea")
        print("  2. Modificar tarea")
        print("  3. Eliminar tarea")
        print("  4. Salir")
        print("=============================")
 
        opcion = input("Elige una opción: ").strip()
 
        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            modificar_tarea()
        elif opcion == "3":
            eliminar_tarea()
        elif opcion == "4":
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida, intenta de nuevo.\n")
 
menu()