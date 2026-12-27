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
# %% 1. Stratified train/test split
x_train, x_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y
)

# %% 2. Build the scaled pipeline
pipeline_Scaler = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler()),
    ('regresser', LogisticRegression(max_iter=2000))
])

# %% 3. Train and evaluate
pipeline_Scaler.fit(x_train, y_train)

y_pred = pipeline_Scaler.predict(x_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Macro-F1:", f1_score(y_test, y_pred, average="macro"))

# %% 4. Inspect parameters
pipeline_Scaler.get_params()

# %% 5. Pipeline without scaling
pipeline_No_Scaler = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('regresser', LogisticRegression(max_iter=2000))
])

pipeline_No_Scaler.fit(x_train, y_train)

y_pred_no_scaler = pipeline_No_Scaler.predict(x_test)

print("Accuracy:", accuracy_score(y_test, y_pred_no_scaler))
print("Macro-F1:", f1_score(y_test, y_pred_no_scaler, average="macro"))