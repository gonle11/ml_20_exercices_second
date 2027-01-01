import numpy as np

a = np.arange(1, 13)

# 1. Explorer le tableau
# TODO

print(a.dtype, a.ndim, a.size)


# 2. reshape et sélection
# TODO
a = a.reshape(3, 4)
print(a.shape)
print(a)


# Calcule la somme de la dernière ligne et la moyenne de tous les éléments.
som = np.sum(a, axis=0)
print(som)

# Affiche la matrice transposée, puis explique ce qui a changé.
print(f"reversed {a.T}")
# les lignes deviennent les colonnes et vice versa

# inverser l'ordre des colonnes

inverse = a[:,::-1] # copy() autrement, les deux tableaux sont dependants
inverse[:, 1] = 2

print(a, inverse)
