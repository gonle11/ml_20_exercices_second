import pandas as pd

df = pd.read_csv("data/clients.csv")
data = df.copy()
# TODO : groupby et agrégations
# print(df.columns)
# print(df['canal'].unique())


# # 1 Calcule le budget moyen par région ; présente les résultats du plus grand au plus petit.

# print(df["budget_eur"].groupby(df["region"]).mean())


# # 2 Pour chaque canal, compte les clients et calcule le budget moyen et médian.

# print(df.groupby(df["canal"]).size()) # size() au lieu de count() : nous avons le nombre de valeur dans les autres colonnes, commnet faire pour simplemenet avoir le nombre de valeur y compris potentiel Nan
# print(df.groupby(df["canal"])["budget_eur"].median()) # devient ce qu'il y a en bas
print(df.groupby(df["canal"])["budget_eur"].agg(["mean", "median"]))


# # 3 Groupe simultanément par region et canal ; produis un tableau avec le nombre de clients et les visites
# # moyennes.

df = df.groupby(["canal", "region"]).agg(mean=('visites_30j', 'mean'), nb=("canal", "size"))

# print(df.groupby(["canal", "region"]).agg({"mean" : [visites_30j, 'mean'])}))

# # 4 Remets les groupes sous forme de colonnes classiques avec reset_index().
df.reset_index()

# # 5 Détermine le canal avec la plus forte proportion de clients actifs, puis justifie ton calcul.
print(df[data.groupby("canal")["actif"]==1].count())



# groupby fait des index selon type 
# agg() utiliser en creant de nouvelles colonnes ou de nouvels index avec un methdoe similaire a celle de la création de tableau
# reset_index ,set_index() et la nuance entre index et colonnes
# iloc