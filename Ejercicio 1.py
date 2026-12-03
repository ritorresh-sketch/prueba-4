atletas = []
opt = 0


def validar_nombre():
    nombre = input("Ingrese el nombre del atleta: ").strip()
    if not nombre:
        print("Error en el registro del nombre.")
        return None
    return nombre


def validar_edad():
    try:
        edad = int(input("Ingrese la edad del atleta: "))
        if edad > 0:
            return edad
        print("La edad tiene que ser mayor a 0.")
        return None
    except ValueError:
        print("Debe ingresar un número entero válido.")
        return None


def validar_rendimiento():
    try:
        rendimiento = float(input("Ingrese el rendimiento del atleta (0 a 10): "))
        if 0 <= rendimiento <= 10:
            return rendimiento
        print("El rendimiento debe estar entre 0 y 10.")
        return None
    except ValueError:
        print("Debe ingresar un número válido.")
        return None


def menu():
    print("\n===== MENU =====")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar un atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")


def leer_opcion():
    try:
        return int(input("Ingrese una opcion: "))
    except ValueError:
        print("Opcion no valida.")
        return 0


def agregar_atleta(lista_atletas):
    nombre = validar_nombre()
    if nombre is None:
        return

    edad = validar_edad()
    if edad is None:
        return

    rendimiento = validar_rendimiento()
    if rendimiento is None:
        return

    atleta = {
        "nombre": nombre,
        "edad": edad,
        "rendimiento": rendimiento,
    }
    lista_atletas.append(atleta)
    print("Atleta agregado con exito.")


def buscar_atleta(lista_atletas, nombre_buscado):
    for posicion, atleta in enumerate(lista_atletas):
        if atleta["nombre"].lower() == nombre_buscado.strip().lower():
            return posicion
    return -1


def eliminar_atleta(lista_atletas):
    nombre = input("Ingrese el nombre del atleta a eliminar: ")
    posicion = buscar_atleta(lista_atletas, nombre)
    if posicion != -1:
        eliminado = lista_atletas.pop(posicion)
        print(f"Atleta '{eliminado['nombre']}' eliminado.")
    else:
        print("Atleta no encontrado.")


while opt != 6:
    menu()
    opt = leer_opcion()

    if opt == 1:
        agregar_atleta(atletas)
    elif opt == 2:
        nombre_buscar = input("Ingrese el nombre del atleta a buscar: ")
        posicion = buscar_atleta(atletas, nombre_buscar)
        if posicion != -1:
            atleta_encontrado = atletas[posicion]
            print("Atleta encontrado en la posicion:", posicion)
            print("Nombre:", atleta_encontrado["nombre"])
            print("Edad:", atleta_encontrado["edad"])
            print("Rendimiento:", atleta_encontrado["rendimiento"])
        else:
            print("Atleta no registrado.")
    elif opt == 3:
        eliminar_atleta(atletas)
    elif opt == 4:
        print("Funcion 4 pendiente de implementar.")
    elif opt == 5:
        if not atletas:
            print("No hay atletas registrados.")
        else:
            for i, a in enumerate(atletas):
                print(f"{i}. {a['nombre']} | Edad: {a['edad']} | Rendimiento: {a['rendimiento']}")
    elif opt == 6:
        print("Saliendo del programa...")



