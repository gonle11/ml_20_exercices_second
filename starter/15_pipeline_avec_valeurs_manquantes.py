import numpy as np
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

data = load_wine(as_frame=True)
X, y = data.data.copy(), data.target
rng = np.random.default_rng(42)
X = X.mask(rng.random(X.shape) < 0.05)

# TODO : split puis pipeline
