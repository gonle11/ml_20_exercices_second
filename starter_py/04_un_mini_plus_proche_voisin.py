import numpy as np

X = np.array([[1,1], [2,3], [4,1], [6,5], [0,4]])
y = np.array([0,1,1,0,0])
q = np.array([3,3])

# TODO : distances et vote

X = X-q
A = np.sqrt(X[:, 0]**2 + X[:, 1]**2) #np.linalg.norm(X-q, axis=1)

order = A.argsort()
print(A, order)    

iszero = y[order[:3]]
print(iszero)
nearONe = np.count_nonzero(iszero)
print(f"there is {1- nearONe/len(iszero)} chance it's a 0")

if (1- nearONe/len(iszero)) > 0.5:
    cat = 0
else:
    cat = 1

print(f"il est de catégorie {cat}")

# linalg.norm, binsort, count_nonzero, 
# np.unique(X, return_counts=True) renvoie les étiquettes distinctes et leur nombre d’occurrences. 

"""
distances = np.linalg.norm(X - q, axis=1)

indices_proches = np.argsort(distances)[:3]
etiquettes_proches = y[indices_proches]

etiquettes, comptes = np.unique(etiquettes_proches, return_counts=True)
etiquette_votee = etiquettes[np.argmax(comptes)]

print("Indices des voisins :", indices_proches)
print("Étiquettes des voisins :", etiquettes_proches)
print("Étiquette majoritaire :", etiquette_votee)

"""