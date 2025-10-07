#solicite una frase o palabra, agregar "!" si termina en vocal

palabra=input("Ingrese una palabra o frase:")
vocales=("aeiouAEIOU")

if palabra and palabra[-1] in vocales:
    print(f"{palabra}!")