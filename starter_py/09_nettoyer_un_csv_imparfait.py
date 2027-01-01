import pandas as pd

df = pd.read_csv("data/clients_bruit.csv")
print(df.isna().sum()) # il y a 20 NaN dans region; c'est la seule ligne problematique

# TODO : audit et nettoyage, sans modifier le fichier source

#----- Observe X.head(), la taille du dataset et les trois classes de y.
print(df.describe(), df.info(), df.sample(5)) # on voit que des clients on plus de 95 ans
print(df['client_id'].count() - df['client_id'].nunique()) # il y a quatre doublons


#----- 2 Sépare les données : 75 % entraînement / 25 % test, avec random_state=42 et stratify=y.
#----- 3 Entraîne KNeighborsClassifier(n_neighbors=3) sur le train.
#----- 4 Prédit les étiquettes sur le test puis calcule accuracy_score.
#----- 5 Affiche cinq exemples : vraie classe vs classe prédite. Explique le rôle du jeu de test.