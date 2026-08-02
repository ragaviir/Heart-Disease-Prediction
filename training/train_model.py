import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score

# ==========================================
# Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "heart.csv"

MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

# ==========================================
# Load Dataset
# ==========================================

print("Loading dataset...")

df = pd.read_csv(DATA_PATH)

print("Columns:")
print(df.columns.tolist())

# ==========================================
# Remove unwanted columns
# ==========================================

df = df.drop(columns=["id", "dataset"])

# ==========================================
# Encode categorical columns
# ==========================================

df["sex"] = df["sex"].map({
    "Male": 1,
    "Female": 0
})

df["cp"] = df["cp"].astype("category").cat.codes

df["fbs"] = df["fbs"].astype("category").cat.codes

df["exang"] = df["exang"].astype("category").cat.codes

# ==========================================
# Convert target
# num = 0  -> No Disease
# num > 0  -> Disease
# ==========================================

df["num"] = (df["num"] > 0).astype(int)

# ==========================================
# Select ONLY 8 Features
# ==========================================

features = [

    "age",

    "sex",

    "cp",

    "trestbps",

    "chol",

    "fbs",

    "thalch",

    "exang"

]

X = df[features]

y = df["num"]

# ==========================================
# Fill Missing Values
# ==========================================

imputer = SimpleImputer(strategy="median")

X = imputer.fit_transform(X)

# ==========================================
# Train Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

# ==========================================
# Scale Data
# ==========================================

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)

# ==========================================
# Train Model
# ==========================================

print("Training Model...")

model = RandomForestClassifier(

    n_estimators=200,

    random_state=42

)

model.fit(X_train, y_train)

# ==========================================
# Evaluate
# ==========================================

pred = model.predict(X_test)

accuracy = accuracy_score(y_test, pred)

print(f"\nAccuracy : {accuracy:.4f}")

# ==========================================
# Save Model
# ==========================================

joblib.dump(

    model,

    MODEL_DIR / "heart_model.pkl"

)

joblib.dump(

    scaler,

    MODEL_DIR / "scaler.pkl"

)

print("\nModel Saved Successfully!")

print("Model :", MODEL_DIR / "heart_model.pkl")

print("Scaler:", MODEL_DIR / "scaler.pkl")