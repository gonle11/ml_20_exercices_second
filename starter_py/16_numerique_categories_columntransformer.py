import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import f1_score, accuracy_score

df = pd.read_csv("data/prospects.csv")
y = df["souscrit"]
X = df.drop(columns=["souscrit", "id_prospect", "statut_post_decision"])

# TODO : split, définir cols, préprocesseur et modèle
