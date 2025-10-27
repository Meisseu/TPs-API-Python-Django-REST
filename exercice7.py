# Exercice 7: Compter le nombre de nombres pairs et impairs dans une série

numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)

pairs = 0
impairs = 0

for num in numbers:
    if num % 2 == 0:
        pairs += 1
    else:
        impairs += 1

print(f"Nombre de nombres pairs : {pairs}")
print(f"Nombre de nombres impairs : {impairs}")
