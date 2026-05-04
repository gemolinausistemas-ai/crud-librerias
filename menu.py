from libreria_crud import datos, crear, leer, actualizar, eliminar
def main():
 while True:
    print("Bienvenidos al Menú, seleccione una opción")
    print("1 - Crear")
    print("2 - Leer")
    print("3 - Actualizar")
    print("4 - Eliminar")
    print("5 - Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        # Crear - agregar nuevo nombre
        nombre = input("Ingrese un nombre: ")
        mensaje = crear(nombre)
        print(mensaje)

    elif opcion == "2":
        # Leer - mostrar la lista
        if datos:
            print("--- Lista de datos ---")
            for i, item in enumerate(leer(), 1):
                print(f"{i}. {item}")
        else:
            print("La lista está vacía.")
    elif opcion == "3":
        # Actualizar - modificar un elemento existente
        if not datos:
            print("La lista está vacía, no hay nada para actualizar.")
            continue

        # Mostrar lista actual para que el usuario elija
        print("--- Lista actual ---")
        for i, item in enumerate(datos, 1):
            print(f"{i}. {item}")

        try:
            indice = int(input("Número del elemento a actualizar: ")) - 1
            nuevo_nombre = input("Nuevo nombre: ")
            mensaje = actualizar(indice, nuevo_nombre)
            print(mensaje)
        except ValueError:
            print("Por favor, ingrese un número válido.")
        except IndexError:
            print("Número inválido (fuera de rango).")
    elif opcion == "4":
        # Eliminar
        if not datos:
            print("La lista está vacía, no hay nada para eliminar.")
            continue

        print("--- Lista actual ---")
        for i, item in enumerate(datos, 1):
            print(f"{i}. {item}")

        try:
            indice = int(input("Número del elemento a eliminar: ")) - 1
            mensaje = eliminar(indice)
            print(mensaje)
        except ValueError:
            print("Por favor, ingrese un número válido.")
        except IndexError:
            print("Número inválido (fuera de rango).")
    elif opcion == "5":
        print("Hasta luego")
        break
    else:
        print("Opción no válida.")
        
        
main()