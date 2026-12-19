import matplotlib.pyplot as plt
import pandas as pd 
import numpy as np 
import seaborn as snb 
import openpyxl 
import statistics
# read all content of Excel 
print("======================read excel data========================")
df=pd.read_excel("expense.xlsx", engine="openpyxl", sheet_name="expense")
print(df)
# calculations 
print("===================Normal Calculations==================")
print("Total Count of Users :",df["ID"].count())
print("Total Sum  of Expense  :",df["Amount"].sum())
print("Max Expense Data  :",df["Amount"].max())
print("Min Expense Data  :",df["Amount"].min())
print("Average Expense Data  :",df["Amount"].mean())

# statistical calculations 
print("===================statistics calculations==================")
print("Mean expense of Data :",statistics.mean(df["Amount"]))
print("Median expense of Data :",statistics.median(df["Amount"]))
print("Mode expense of Data :",statistics.mode(df["Amount"]))
print("Standard derivation of Data :",statistics.stdev(df["Amount"]))

# data visualizations 
plt.title("Data visualization of Expense")
plt.bar(
      df["Amount"],
      df["Name"], 
    color='skyblue',
    edgecolor='black',
    linewidth=2,
    alpha=0.8,
    align='center',
    label='Name'
)
plt.xlabel('Name')
plt.ylabel('Amount')
plt.legend()
plt.show()

