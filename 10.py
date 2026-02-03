apellido = input("Ingresa tu apellido paterno: ")
sexo = input("Ingresa tu sexo (M/F): ")

if (sexo.upper() == "F" and apellido[0].upper() < "M") or (sexo.upper() == "M" and apellido[0].upper() > "N"):
    print("Grupo A")
else:
    print("Grupo B")