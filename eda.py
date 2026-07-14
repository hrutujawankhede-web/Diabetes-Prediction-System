import pandas as pd

df = pd.read_csv("data/diabetes.csv")

print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())