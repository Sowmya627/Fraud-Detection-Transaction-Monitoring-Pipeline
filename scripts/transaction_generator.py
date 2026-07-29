import pandas as pd
import numpy as np
import random
import time

# Load existing data
df = pd.read_csv("data/fraud_predictions.csv")

while True:

    # Take a random existing transaction
    new_row = df.sample(1).copy()

    # Update Time
    new_row["Time"] = df["Time"].max() + random.randint(1, 5)

    # Generate a new Amount
    new_row["Amount"] = round(random.uniform(1, 5000), 2)

    # Randomly assign Fraud or Normal
    prediction = random.choice(["Normal", "Fraud"])

    new_row["Fraud_Prediction"] = prediction
    new_row["Class"] = 1 if prediction == "Fraud" else 0

    # Add the new row
    df = pd.concat([df, new_row], ignore_index=True)

    # Save updated dataset
    df.to_csv("data/fraud_predictions.csv", index=False)

    print(
        f"Added Transaction | Time={new_row['Time'].values[0]} | "
        f"Amount={new_row['Amount'].values[0]} | "
        f"{prediction}"
    )

    # Wait 2 seconds
    time.sleep(2)