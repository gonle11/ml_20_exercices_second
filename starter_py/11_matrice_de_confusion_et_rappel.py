from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, recall_score

data = load_breast_cancer(as_frame=True)
X, y = data.data, data.target

# TODO : split et métriques
