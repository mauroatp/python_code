
BD = {}

def registro():
    while True:

        usuario = input("Ingrese nombre de usuario: ").strip()
        if not usuario:
            print("El nombre de usuario no puede estar vacío.") 
            continue           
        else:
            if usuario in BD:
                print("El usuario ya existe. Intente con otro nombre.")
                continue
        break

    while True:
        contraseña = input("Ingrese contraseña: ").strip()
        if not contraseña:
            print("La contraseña no puede estar vacía.")
        else:
            BD[usuario] = contraseña
            print("Usuario registrado exitosamente!")
            break
            

def mostrar_registros():
    if not BD:
        print("No hay usuarios registrados.")
    else:
        for usuario, contraseña in BD.items():
            print(f"Usuario: {usuario}, Contraseña: {contraseña}") 

def login():
    while True:
        usuario = input("Ingrese nombre de usuario: ").strip()
        if not usuario:
            print("El nombre de usuario no puede estar vacío.") 
            continue           
        else:
            break
    while True:

        contraseña = input("Ingrese contraseña: ").strip()
        if not contraseña:
            print("La contraseña no puede estar vacía.")
        else:
            
            if usuario in BD and BD[usuario] == contraseña:
                print("Login exitoso!")
            else:
                print("Usuario o contraseña incorrectos.")
            break


def main():
    while True:
        print("\n--- Menú de Usuarios---")
        print("1. Registrar usuario")
        print("2. Mostrar registros")
        print("3. Login")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            registro()
        elif opcion == "2":
            mostrar_registros()
        elif opcion == "3":
            login()
        elif opcion == "4":
            break
        else:
            print("Opción no válida, intente de nuevo.")

main()            