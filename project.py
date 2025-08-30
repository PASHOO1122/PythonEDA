import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("Diwali Sales Data.csv",encoding="unicode_escape")
print(df)

print("First Five\n")

print(df.head())

print(df.shape)


print("for cleaning\n\n")

df.drop(["Status","unnamed1"],axis=1,inplace=True)


df.isnull().sum()

print(df.dropna(inplace = True))

df["Amount"] = df["Amount"].astype(int)

df.info()

ax = sns.countplot(x= "Gender",data = df)
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()

sales_gen =  df.groupby (["Gender"],as_index = False)["Amount"].sum().sort_values(by="Amount",ascending = False)

print(sales_gen)

sns.barplot(x= "Gender",y= "Amount",data = sales_gen)
plt.show()

 

