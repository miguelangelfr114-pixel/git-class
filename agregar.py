
tareas = []
 
def agregar_tarea():
    nombre = input("Ingresa el nombre de la tarea: ")
    tareas.append(nombre)
    print(f"✅ Tarea '{nombre}' agregada correctamente.\n")