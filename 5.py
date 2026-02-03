peso = float(input("Ingresa tu peso en kg: "))
altura = float(input("Ingresa tu estatura en metros: "))

imc = peso / (altura ** 2)
print(f"Tu índice de masa corporal es {imc:.2f}")

if imc < 18.5:
    print("Bajo peso")
elif 18.5 <= imc < 25:
    print("Peso normal")
elif 25 <= imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")