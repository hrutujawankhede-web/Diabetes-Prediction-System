import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/diabetes.csv")

sns.boxplot(x="Outcome", y="BMI", data=df)

plt.title("BMI vs Diabetes")

plt.show()
