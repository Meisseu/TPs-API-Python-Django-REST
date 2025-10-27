# Exercice 8: Programme FizzBuzz pour les entiers de 1 à 50

for x in range(1, 51):
    if x % 3 == 0 and x % 5 == 0:
        print("fizzbuzz")
    elif x % 3 == 0:
        print("fizz")
    elif x % 5 == 0:
        print("buzz")
    else:
        print(x)
