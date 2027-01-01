import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import accuracy_score, f1_score, recall_score

df = pd.read_csv("data/prospects.csv")
y = df["souscrit"]
X = df.drop(columns=["souscrit", "id_prospect", "statut_post_decision"])
xgb = XGBClassifier(n_estimators=250, max_depth=3, learning_rate=.05,
                    subsample=.9, colsample_bytree=.9, eval_metric="logloss",
                    random_state=42, n_jobs=2)

# TODO : prétraitement + XGBClassifier
