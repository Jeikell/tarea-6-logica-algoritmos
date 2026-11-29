def leer_espacios():
    matriz = []
    for numero_fila in range(1, 3):
        fila = []
        for espacio in range(1, 4):
            while True:
                valor = input(f"Fila {numero_fila}, espacio {espacio} (0 o 1): ").strip()
                if valor in ("0", "1"):
                    fila.append(int(valor))
                    break
                print("Ingrese únicamente 0 o 1.")

        matriz.append(fila)

    return matriz


def mostrar_matriz(matriz):
    print("Matriz de espacios:")
    for fila in matriz:
        print(f"{fila[0]} | {fila[1]} | {fila[2]}")


def ocupados_por_fila(matriz):
    cantidades = []
    for fila in matriz:
        cantidades.append(fila.count(1))
    return cantidades


def contar_ocupados(matriz):
    return sum(ocupados_por_fila(matriz))


def contar_disponibles(matriz):
    total = 0
    for fila in matriz:
        total += fila.count(0)
    return total


def main():
    matriz = leer_espacios()
    mostrar_matriz(matriz)
    print(f"Espacios ocupados: {contar_ocupados(matriz)}")
    print(f"Espacios disponibles: {contar_disponibles(matriz)}")

    for numero_fila, ocupados in enumerate(ocupados_por_fila(matriz), start=1):
        print(f"Espacios ocupados en la fila {numero_fila}: {ocupados}")


if __name__ == "__main__":
    main()
