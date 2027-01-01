import pandas as pd

clients = pd.read_csv("data/clients.csv")
commandes = pd.read_csv("data/commandes.csv")
print('*'*20)
# TODO : jointures et agrégations

print(clients.head())
print(commandes.head())
#----- Ajoute à commandes le montant de chaque ligne : quantite * prix_unitaire_eur.
commandes["total"] = commandes['prix_unitaire_eur']*commandes['quantite']

#----- 2 Réalise une jointure left entre commandes et clients sur client_id.
df = commandes.merge(
    clients,
    how='left',
    on="client_id"
)
print(df.head(), df.columns)
#----- 3 Compte les commandes dont l’identifiant client n’a pas de correspondance.
print(df["age"].isna().sum())

#----- 4 Calcule le montant total et le nombre de commandes par client existant.
stat = df[df["commande_id"].notna()].groupby("client_id").agg(montant_total=("total", "sum"), nb_commande=("commande_id", "nunique")) #nunique au lieu de count pour eviter de compter plusieurs fois la même commande 
print(stat)
#----- 5 Associe ces statistiques à clients pour conserver aussi les clients sans commande
clients = clients.merge(stat, on="client_id", how="left")


#----- POUR ALLER PLUS LOIN Calcule le panier moyen par région, en précisant ton dénominateur.
df = df.groupby("region").agg(montant_par_region=("total", "sum"), nb_par_region=("commande_id", "count"))
df["panier_moyen_region"] = df["montant_par_region"]/df["nb_par_region"]
print(df['panier_moyen_region'])

