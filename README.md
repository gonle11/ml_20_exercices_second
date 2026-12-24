# Kit des 20 exercices de Machine Learning

Ce kit accompagne `20_exercices_machine_learning_progressifs.pdf`.

## Installation (Python 3.10 ou plus recent)

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# Windows PowerShell : .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Lance tes scripts **depuis le dossier `ml_20_exercices`**, pour que les chemins `data/...` fonctionnent.

```bash
python starter/05_lire_son_premier_fichier_csv.py
```

## Datasets

- `data/clients.csv` : 600 clients, exploration et groupby.
- `data/commandes.csv` : 1 600 commandes, jointures.
- `data/clients_bruit.csv` : erreurs ajoutees pour l'exercice de nettoyage.
- `data/prospects.csv` : 1 500 prospects, cible `souscrit` (0/1), donnees mixtes et valeurs manquantes.
- `data/habitat.csv` : 1 400 logements, cible `prix_eur`.

Tous les CSV de ce kit sont **entierement synthetiques** : ils servent a l'apprentissage et non a une analyse reelle.
Iris, Wine, Breast Cancer et Diabetes sont fournis **directement par scikit-learn** (pas de telechargement necessaire).

**Attention** : dans `prospects.csv`, `statut_post_decision` est volontairement une variable qui n'existe qu'apres le resultat. L'inclure dans les caracteristiques est une fuite de donnees (data leakage). Il faut aussi retirer `id_prospect`.

## Methode de travail

1. Lire un seul exercice PDF.
2. Ouvrir son script `starter/XX_...py`.
3. Remplir les TODO sans essayer de resoudre tous les exercices en une fois.
4. Consulter un indice uniquement apres avoir tente seul.
5. Expliquer par ecrit chaque metrique, pas seulement afficher un score.

Les scripts de depart contiennent du code de mise en place, **pas de solutions**.
