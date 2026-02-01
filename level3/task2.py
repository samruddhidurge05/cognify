#Task: Create a Data Visualization Tool

import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv("data.csv", sep=r"\s+")

plt.plot(data["Year"], data["growth_rate"])


plt.xlabel("Year")
plt.ylabel("growth_rate")
plt.title("Company growth rate Over the Years")


plt.show()