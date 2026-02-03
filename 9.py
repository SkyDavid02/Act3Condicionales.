clave_guardada = "Secreta123"
clave_usuario = input("Ingresa la contraseña: ")

if clave_usuario.lower() == clave_guardada.lower():
    print("Contraseña correcta")
else:
    print("Contraseña incorrecta")