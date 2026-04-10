from agregar import tareas


tareas = []



def eliminar_tarea():
    if not tareas:
        print("⚠️  No hay tareas para eliminar.\n")
        return
    try:
        indice = int(input("Ingresa el número de la tarea a eliminar: ")) - 1
        if 0 <= indice < len(tareas):
            eliminada = tareas.pop(indice)
            print(f"🗑️  Tarea '{eliminada}' eliminada.\n")
        else:
            print("❌ Número inválido.\n")
    except ValueError:
        print("❌ Ingresa un número válido.\n")