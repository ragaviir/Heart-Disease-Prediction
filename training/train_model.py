import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

print("Loading Dataset...")

df = pd.read_csv("data/heart.csv")

# Remove missing values
df = df.dropna()

# Convert categorical columns
for col in df.columns:

    if not pd.api.types.is_numeric_dtype(df[col]):

        df[col] = pd.Categorical(df[col]).codes

# REMOVE dataset column
X = df.drop(
    ["id", "dataset", "num"],
    axis=1
)

# Binary target
y = (df["num"] > 0).astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

joblib.dump(
    model,
    "models/heart_model.pkl"
)

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

print("Model Saved Successfully!")