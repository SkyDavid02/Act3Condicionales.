tipo = input("¿Quieres convertir de pesos a dólares (P->D) o de dólares a pesos (D->P)? ")

tasa = 17.23  # Tipo de cambio fijo

if tipo.upper() == "P->D":
    pesos = float(input("Ingresa la cantidad en pesos: "))
    print("Equivalente en dólares:", round(pesos / tasa, 2))
elif tipo.upper() == "D->P":
    dolares = float(input("Ingresa la cantidad en dólares: "))
    print("Equivalente en pesos:", round(dolares * tasa, 2))
else:
    print("Opción inválida")