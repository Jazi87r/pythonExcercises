import sys

def main():
    numeros = [1, 2, 3, 4, 5]

    try:
        # Intentamos acceder a un índice fuera del rango de la lista
        valor = numeros[10]  # Esto generará un IndexError
        print("Valor obtenido: ", valor)  # Esta línea nunca se ejecutará
    except IndexError:
        print("Excepción al acceder a la posición del arreglo")
        print("Forzando el cierre...")
        input("Presiona Enter para salir...") #Input antes de cerrar el programa para visualizar la consola
        sys.exit(0)  # Se cierra el programa
        print("Por lo que este mensaje nunca se mostrará.")

if __name__ == "__main__":
    main()