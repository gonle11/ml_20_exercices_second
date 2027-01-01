from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score, f1_score, average_precision_score

X, y = make_classification(n_samples=1800, n_features=15, n_informative=5,
                            weights=[0.94, 0.06], flip_y=0.01, random_state=42)

# TODO : évaluer une baseline puis 2 modèles
