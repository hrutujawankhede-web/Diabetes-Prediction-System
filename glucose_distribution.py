import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/diabetes.csv")

plt.hist(df["Glucose"], bins=20)

plt.title("Glucose Distribution")
plt.xlabel("Glucose Level")
plt.ylabel("Number of Patients")

plt.show()