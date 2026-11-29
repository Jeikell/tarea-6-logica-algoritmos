CAPACIDAD_CAJA = 12


def leer_cantidad():
    while True:
        try:
            cantidad = int(input("Cantidad total de artículos: "))
        except ValueError:
            print("Ingrese un número entero.")
            continue

        if cantidad >= 0:
            return cantidad

        print("La cantidad no puede ser negativa.")


def calcular_cajas(cantidad):
    return cantidad // CAPACIDAD_CAJA


def calcular_sobrantes(cantidad):
    return cantidad % CAPACIDAD_CAJA


def calcular_faltantes(sobrantes):
    if sobrantes == 0:
        return 0
    return CAPACIDAD_CAJA - sobrantes


def mostrar_resultado(cajas, sobrantes, faltantes):
    print(f"Cajas completas: {cajas}")
    print(f"Artículos sin empacar: {sobrantes}")
    if sobrantes > 0:
        print(f"Artículos que faltan para completar otra caja: {faltantes}")


def main():
    cantidad = leer_cantidad()
    cajas = calcular_cajas(cantidad)
    sobrantes = calcular_sobrantes(cantidad)
    faltantes = calcular_faltantes(sobrantes)
    mostrar_resultado(cajas, sobrantes, faltantes)


if __name__ == "__main__":
    main()
