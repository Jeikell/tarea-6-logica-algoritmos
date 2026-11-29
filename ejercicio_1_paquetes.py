def leer_paquetes():
    paquetes = []
    for dia in range(1, 6):
        while True:
            try:
                cantidad = int(input(f"Paquetes del día {dia}: "))
            except ValueError:
                print("Ingrese un número entero.")
                continue

            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue

            paquetes.append(cantidad)
            break

    return paquetes


def calcular_total(paquetes):
    total = 0
    for cantidad in paquetes:
        total += cantidad
    return total


def buscar_mayor(paquetes):
    mayor = paquetes[0]
    for cantidad in paquetes:
        if cantidad > mayor:
            mayor = cantidad
    return mayor


def contar_dias_mayores(paquetes):
    dias = 0
    for cantidad in paquetes:
        if cantidad > 20:
            dias += 1
    return dias


def mostrar_resultados(paquetes, total, mayor, cantidad_dias):
    print(f"Vector de paquetes: {paquetes}")
    print(f"Total de paquetes: {total}")
    print(f"Mayor cantidad registrada: {mayor}")
    print(f"Días con más de 20 paquetes: {cantidad_dias}")


def main():
    paquetes = leer_paquetes()
    total = calcular_total(paquetes)
    mayor = buscar_mayor(paquetes)
    cantidad_dias = contar_dias_mayores(paquetes)
    mostrar_resultados(paquetes, total, mayor, cantidad_dias)


if __name__ == "__main__":
    main()
