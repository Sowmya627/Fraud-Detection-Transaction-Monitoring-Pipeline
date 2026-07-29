import pandas as pd

df = pd.read_csv("data/fraud_predictions.csv")

total = len(df)
fraud = len(df[df["Fraud_Prediction"] == "Fraud"])
normal = len(df[df["Fraud_Prediction"] == "Normal"])

report = f"""
==============================
 DAILY FRAUD REPORT
==============================

Total Transactions : {total}
Normal Transactions: {normal}
Fraud Transactions : {fraud}

Fraud Percentage   : {(fraud/total)*100:.2f} %
"""

print(report)

with open("reports/daily_report.txt", "w") as f:
    f.write(report)

print("Report Generated Successfully!")