#de nros_aleatorios calcule su moda, su mediana y su media y las compare
import random
import statistics
nrosAleatorios=[random.randint(1,100) for i in range(50)]
media= statistics.mean(nrosAleatorios)
median= statistics.median(nrosAleatorios)
mode= statistics.mode(nrosAleatorios)

print(f"Números aleatorios:")
print(f"Media:{media}")
print(f"Mediana:{median}")
print(f"Moda:{mode}")

if media>median>mode:
    print("Hay sesgo positivo.")
elif mode>median>media:
    print("Hay sesgo negativo.")
else:
    print("No hay sesgo.")    