import numpy as np

x = np.array([12, -3, 18, 0, 25, 8, -1, 34, 16, 7])

# TODO : masques, remplacement, comparaison
mask = x==0
print(np.count_nonzero(mask))

# print((x==0).count())

y = np.where(x<0, 0, x).copy()

z = np.clip(x, None, 20)
print(z)
print(y)

print(x.mean())

# Notions : booléens • indexation • where • copy • clip , count_nonzero("mask")