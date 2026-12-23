from itertools import permutations

lettres = input("Lettres proposées : ").upper()
taille = int(input("Nombre de cases du mot : "))

combinaisons = set()
for groupe in permutations(lettres, taille):
    combinaisons.add("".join(groupe))

print(len(combinaisons), "combinaisons")
print(sorted(combinaisons))