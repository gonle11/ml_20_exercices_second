import pandas as pd

df = pd.read_csv("data/clients.csv")
# print(df.head())

# TODO : exploration

print(df[:5], df[-5:])
# print(df.head(5))
# print(df.tail(5))

print(f"{'Columns':-<20} {df.columns}")
print("Dimensions ", df.shape)
print("Types", df.dtypes)

df.info(), df
print("desciption", df.describe())


actifs = df["actif"] == 1
print("valeursactives : ", actifs.sum())
print(df["client_id"].is_unique)



top_client = df.sort_values(by="budget_eur", ascending=False).head(10)
##### top_client.to_csv("top_client.csv", index=False) cellule pour faire un fichier, ne pas le relancer