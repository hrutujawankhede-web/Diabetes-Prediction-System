import pandas as pd

df = pd.read_csv("data/diabetes.csv")

cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]

for col in cols:
    df[col] = df[col].replace(0, df[col].median())

print("Zero Values After Cleaning:\n")

for col in cols:
    print(col, (df[col] == 0).sum())

df.to_csv("data/cleaned_diabetes.csv", index=False)

print("\nCleaned dataset saved successfully!")