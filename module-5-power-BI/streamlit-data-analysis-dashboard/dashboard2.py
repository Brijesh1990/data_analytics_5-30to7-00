# used to create a dashboard 
import streamlit as st 
import pandas as pd 
import statistics
# create a dataframes 

data={
    "Name":["divesh","krish","brijesh","het","hetvi","nimesh"],
    "Qty":[10,2,15,35,17,18],
    "price":[1500,12500,35500,17500,18500,17800]
}

df=pd.DataFrame(data) 
total=df["price"].sum()
max_exp=df["price"].max()
min_exp=df["price"].min()
avg_exp=df["price"].mean()

# statistics calculations 
median_exp=statistics.median(df["price"])
mode_exp=statistics.mode(df["price"])
deviation_exp=statistics.stdev(df["price"])

# create your app dashboard
st.title("Groww App 🚀🌎⚡")
# create text 
st.write("Groww app provides 100 percentage best result")
# create a success messages 
st.success("✔ Your Dashboard created Successfully !!!!")
# create an heading 
st.header("Create Grow App Best for Analysis")
# create a metric 
st.metric(
    label="Total revnue is in ₹",
    value=f"₹{total}",
    delta="10%"
)

# diveder 
st.divider()
st.header("Summary for Expense Analysis ⚡🚀")
st.write(f"Total Sum of Expense :{total}")
st.write(f"Max Expense  :{max_exp}")
st.write(f"Min  Expense :{min_exp}")
st.write(f"Average   of Expense :{avg_exp}")

# devider 
st.divider()
st.header("Summary for Expense statistics Analysis ⚡🚀")
st.write(f"Median of Expense :{median_exp}")
st.write(f"Mode of  Expense  :{mode_exp}")
st.write(f"Standard Deviation of  Expense :{deviation_exp}")
