
print("=== Menú de operaciones ===")
print("1. Calcular área de un círculo ")
print("2. Calcular área de un cuadrado ")
print("3. Calcular área de un triángulo ")
print("4. Salir ")

opcion = int(input("Seleccione una opción (1 al 4): "))

match opcion:
    case 1:
        print("Elegiste Círculo")
        print("Área del círculo = pi x r2")

    case 2:
        print("Elegiste Cuadrado")
        print("Área del cuadrado = lado2")
    
    case 3:
        print("Elegiste Triángulo")
        print("Área del Triángulo = (base x altura)/ 2")

    case 4:
        print("Saliendo del programa...")

    case 5:
        print("Opción inválida. Ingresa un Número del 1 al 4.")