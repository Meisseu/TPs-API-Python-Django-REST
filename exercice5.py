# Exercice 5: Trouver les nombres divisibles par 7 et multiples de 5 entre 1500 et 2700

print("Nombres divisibles par 7 et multiples de 5 entre 1500 et 2700:")
print("=" * 60)

# Méthode 1: Utilisation d'une boucle for
resultats = []
for x in range(1500, 2701):
    if x % 7 == 0 and x % 5 == 0:
        resultats.append(x)

print("Résultats:", end=" ")
print(*resultats, sep=",")

print(f"\nNombre total de nombres trouvés: {len(resultats)}")