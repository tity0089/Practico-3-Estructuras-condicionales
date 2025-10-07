#introducir contraseñas de entre 8 y 14 caracteres

contraseña=input("Por favor ingrese la contraseña:")
longitud=len(contraseña)
if longitud>=8 and longitud<=16:
    print("Ha ingresado la contraseña correcta.")
else:
    print ("Por favor, ingrese una contraseña de entre 8 y 14 caracteres.")