tareas = []
 
while True:
    print("=============================")
    print("       MENÚ DE TAREAS        ")
    print("=============================")
    print("  1. Agregar tarea")
    print("  2. Modificar tarea")
    print("  3. Eliminar tarea")
    print("  4. Ver tareas")
    print("  5. Salir")
    print("=============================")
 
    opcion = input("Elige una opción: ").strip()
 
    if opcion == "1":
        nombre = input("Ingresa el nombre de la tarea: ")
        tareas.append(nombre)
        print(f"✅ Tarea '{nombre}' agregada correctamente.\n")
 
    elif opcion == "2":
        if not tareas:
            print("⚠️  No hay tareas para modificar.\n")
        else:
            print("\n📋 Lista de tareas:")
            for i, tarea in enumerate(tareas, 1):
                print(f"  {i}. {tarea}")
            print()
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
 
    elif opcion == "3":
        if not tareas:
            print("⚠️  No hay tareas para eliminar.\n")
        else:
            print("\n📋 Lista de tareas:")
            for i, tarea in enumerate(tareas, 1):
                print(f"  {i}. {tarea}")
            print()
            try:
                indice = int(input("Ingresa el número de la tarea a eliminar: ")) - 1
                if 0 <= indice < len(tareas):
                    eliminada = tareas.pop(indice)
                    print(f"🗑️  Tarea '{eliminada}' eliminada.\n")
                else:
                    print("❌ Número inválido.\n")
            except ValueError:
                print("❌ Ingresa un número válido.\n")
 
    elif opcion == "4":
        if not tareas:
            print("📋 No hay tareas registradas.\n")
        else:
            print("\n📋 Lista de tareas:")
            for i, tarea in enumerate(tareas, 1):
                print(f"  {i}. {tarea}")
            print()
 
    elif opcion == "5":
        print("👋 ¡Hasta luego!")
        break
 
    else:
        print("❌ Opción no válida, intenta de nuevo.\n")