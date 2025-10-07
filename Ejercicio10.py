# Pregunte al usuario en qué hemisferio se encuentra (N/S) y clasifique la estación
hemisferio = input("Ingrese en qué hemisferio se encuentra (N/S): ")
hemisferio = hemisferio.upper()
mes = input("Ingrese el mes (1-12): ")
dia = int(input("Ingrese el día: "))

if hemisferio == "N":
    if mes in ("12", "1", "2"):
        estacion = "Invierno"
    elif mes in ("3", "4", "5"):
        estacion = "Primavera"
    elif mes in ("6", "7", "8"):
        estacion = "Verano"
    elif mes in ("9", "10", "11"):
        estacion = "Otoño"
    else:
        estacion = "Mes inválido"

else:
    # Hemisferio sur
    if mes in ("12", "1", "2"):
        estacion = "Verano"
    elif mes in ("3", "4", "5"):
        estacion = "Otoño"
    elif mes in ("6", "7", "8"):
        estacion = "Invierno"
    elif mes in ("9", "10", "11"):
        estacion = "Primavera"
    else:
        estacion = "Mes inválido"

print(f"Usted está en la estación: {estacion}")


