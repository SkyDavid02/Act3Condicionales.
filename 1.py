tipo = input("¿Quieres convertir de pesos a dólares (P->D) o de dólares a pesos (D->P)? ")

if tipo.upper() == "P->D":
    pesos = float(input("Ingresa la cantidad en pesos: "))
    tasa = float(input("Ingresa el tipo de cambio (pesos por dólar): "))
    print("Equivalente en dólares:", round(pesos / tasa, 2))
elif tipo.upper() == "D->P":
    dolares = float(input("Ingresa la cantidad en dólares: "))
    tasa = float(input("Ingresa el tipo de cambio (pesos por dólar): "))
    print("Equivalente en pesos:", round(dolares * tasa, 2))
else:
    print("Opción inválida")