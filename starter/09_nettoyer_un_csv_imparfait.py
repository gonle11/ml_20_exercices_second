import pandas as pd

df = pd.read_csv("data/clients_bruit.csv")
print(df.isna().sum())

# TODO : audit et nettoyage, sans modifier le fichier source
