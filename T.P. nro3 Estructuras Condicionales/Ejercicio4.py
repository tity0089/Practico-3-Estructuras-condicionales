#4:Ingrese edad y clasifique18
edad=int(input("Ingrese su edad por favor:"))

if edad<12:
    print("Categoría: Niño/a.")
elif edad>=12 and edad<18:
    print("Categoría Adolescente.")
elif edad>=18 and edad<30:
    print("Categoría Adulto/a jóven.")
elif edad>=30:
    print("Categoría Adulto/a.")  