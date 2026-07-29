import pandas as pd
from sklearn.ensemble import IsolationForest

# Load cleaned data
df = pd.read_csv("data/clean_transactions.csv")

# Remove the Class column if it exists
if "Class" in df.columns:
    X = df.drop("Class", axis=1)
else:
    X = df.copy()

# Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.02,
    random_state=42
)

model.fit(X)

# Predict anomalies
predictions = model.predict(X)

# Convert predictions
# -1 = Fraud, 1 = Normal
df["Fraud_Prediction"] = predictions
df["Fraud_Prediction"] = df["Fraud_Prediction"].replace({1: "Normal", -1: "Fraud"})

# Save results
df.to_csv("data/fraud_predictions.csv", index=False)

print("Fraud Detection Completed!")
print(df["Fraud_Prediction"].value_counts())