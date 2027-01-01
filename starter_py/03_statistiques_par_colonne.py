import numpy as np

X = np.array([[10,1,100], [14,2,120], [18,4,90],
              [13,5,110], [17,3,130], [20,6,150]], dtype=float)

# TODO : stats et standardisation
print(X.shape, X.mean(axis=0), X.std(axis=0),X.max(axis=0) ,X.min(axis=0) ) 

Z = (X-X.mean(axis=0)+10**-10)/X.std(axis=0)
print(np.round(Z.std(axis=0), 2), )
#print(Z)