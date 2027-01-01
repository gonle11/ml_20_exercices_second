import pandas as pd

df = pd.read_csv("data/clients.csv")

# TODO : filtrage, nouvelle variable et export

data = df.copy()

df = df[(df["age"] >= 40) & (df["region"] == "Sud")]
print("df modifié", df[["client_id", "age", "budget_eur", "visites_30j"]])


df["budget_par_visite"] = df["budget_eur"] / (df["visites_30j"] + 1)
print(df["budget_par_visite"])

df["categorie_age"] = pd.cut(df["age"], bins=[0, 18, 60, 120], labels=["jeune", "adult", "senior"])

print(df["categorie_age"])
