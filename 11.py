personas = []
n = int(input("¿Cuántas personas quieres ingresar? "))

for i in range(n):
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    personas.append((nombre, edad))

mayores = [nombre for nombre, edad in personas if edad >= 18]

print("Personas mayores de edad:", mayores)