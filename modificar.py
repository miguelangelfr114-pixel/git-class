from agregar import tareas

tareas = []

def modificar_tarea():
    if not tareas:
        print("⚠️  No hay tareas para modificar.\n")
        return
    try:
        indice = int(input("Ingresa el número de la tarea a modificar: ")) - 1
        if 0 <= indice < len(tareas):
            nuevo_nombre = input(f"Nuevo nombre para '{tareas[indice]}': ")
            tareas[indice] = nuevo_nombre
            print(f"✏️  Tarea actualizada a '{nuevo_nombre}'.\n")
        else:
            print("❌ Número inválido.\n")
    except ValueError:
        print("❌ Ingresa un número válido.\n")