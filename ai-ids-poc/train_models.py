import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder

# Ensure models folder exists
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/cicids2017_sample.csv")

# Separate features and label
X = df.drop("Label", axis=1, errors="ignore")
y = df["Label"]

# Encode categorical columns (convert text like "TCP" -> numbers)
for col in X.select_dtypes(include=["object"]).columns:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col].astype(str))

# Encode target labels if needed
if y.dtype == "object":
    le_target = LabelEncoder()
    y = le_target.fit_transform(y.astype(str))
    joblib.dump(le_target, "models/label_encoder.pkl")  # Save for dashboard predictions

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train models
print("✅ Training Random Forest...")
rf = RandomForestClassifier(n_estimators=50, random_state=42)
rf.fit(X_train, y_train)
joblib.dump(rf, "models/random_forest.pkl")

print("✅ Training XGBoost...")
xgb = XGBClassifier(use_label_encoder=False, eval_metric="mlogloss")
xgb.fit(X_train, y_train)
joblib.dump(xgb, "models/xgboost.pkl")

print("✅ Training Isolation Forest...")
iso = IsolationForest(n_estimators=50, contamination=0.1, random_state=42)
iso.fit(X_train)
joblib.dump(iso, "models/isolation_forest.pkl")

print("🎉 Models saved in /models/")
