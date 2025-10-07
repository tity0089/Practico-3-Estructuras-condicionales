#su nombre y el número 1, 2 o 3 dependiendo de la opción que desee

nombre=input("Ingrese su nombre:")
opcion=input("Ingrese opción 1(Mayúsulas);opción 2(Minúsculas);opción 3(Inicial en mayúsculas):")

if opcion== "1":
    nombreMod=nombre.upper()
    print(f"El nombre modificado es:", nombreMod)
elif opcion=="2":
    nombreMod=nombre.lower()
    print(f"El nombre modificado es:", nombreMod)

elif opcion=="3":
    nombreMod=nombre.title()
    print(f"El nombre modificado es:", nombreMod)
     
 