import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/diabetes.csv")

sns.boxplot(x="Outcome", y="Age", data=df)

plt.title("Age vs Diabetes")

plt.show()