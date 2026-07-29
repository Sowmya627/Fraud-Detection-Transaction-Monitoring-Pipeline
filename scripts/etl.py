import pandas as pd

df = pd.read_csv("data/transactions.csv")

print(df.head())

print(df.info())

print(df.isnull().sum())

df = df.drop_duplicates()

df.to_csv("data/clean_transactions.csv", index=False)

print("Cleaning Complete")