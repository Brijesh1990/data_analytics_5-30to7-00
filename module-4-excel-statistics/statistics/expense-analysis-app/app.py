import matplotlib.pyplot as plt 
import pandas as pd 
import openpyxl
import numpy as np 
import statistics

# used dataframes 
print("======================dataframes==========================")
data=pd.read_excel("expense_data.xlsx", engine="openpyxl")
df=pd.DataFrame(data)
print(df)

# statistics calculations 
print("=================statistics calculations======================")
print("Minimum expenses :",df["price"].min())
print("Maximum expenses :",df["price"].max())
print("Total Sum of expenses :",df["price"].sum())
print("Median of expenses :",statistics.median(df["price"]))
print("Mode of expenses :",statistics.mode(df["price"]))
print("Median of expenses :",statistics.mean(df["price"]))
print("standard  of Deviations :",statistics.stdev(df["price"]))

# create a data visualization
# categories vised data visualization
print("================categories wised summary==========================")
category_wise=df.groupby("category")["price"].sum()
print("Categories wised Data summary :",category_wise)

# visualized data 
# plt.figure(figsize=(10, 7))
# category_wise.plot(
#     kind="bar",
#     title="Category-wise Data Visualization",
#     color="skyblue",
#     edgecolor="black"
# )

# plt.xlabel("Category", fontsize=12)
# plt.ylabel("Total Amount", fontsize=12)

# plt.xticks(rotation=45, ha="right", fontsize=9)
# plt.yticks(fontsize=10)

# plt.tight_layout()
# plt.figure(figsize=(10, 8))

# plt.pie(
#     df["price"],
#     labels=df["category"],
#     autopct="%1.1f%%",
#     startangle=90, 
#      labeldistance=1.15,
#     pctdistance=0.75,
#     textprops={"fontsize": 9},
#     colors=["green","orange","skyblue","lightgray","purple","yellow"]
# )


plt.figure(figsize=(10, 8))
wedges, texts, autotexts = plt.pie(
    df["price"],
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.75,
    textprops={"fontsize": 9}
)

plt.legend(
    wedges,
    df["category"],
    title="Categories",
    loc="center left",
    bbox_to_anchor=(1, 0, 0.5, 1)
)

plt.title("Category-wise Price Distribution")
plt.axis("equal")
plt.tight_layout()
plt.show()