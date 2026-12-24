import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

df = pd.read_csv("data/prospects.csv")
y = df["souscrit"]
X = df.drop(columns=["souscrit", "id_prospect", "statut_post_decision"])
param_grid = {"model__C": [0.05, 0.5, 5.0],
              "model__class_weight": [None, "balanced"]}

# TODO : pipeline complète et GridSearchCV
