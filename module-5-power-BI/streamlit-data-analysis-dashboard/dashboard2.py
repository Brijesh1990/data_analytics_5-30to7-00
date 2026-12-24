# used to create a dashboard 
import streamlit as st 
import pandas as pd 
import statistics
import plotly.express as px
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
total_count=df["Name"].count()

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
# create a KPI card
st.header("Display Data")
col1, col2, col3, col4=st.columns(4) 
with col1:
    st.metric(
        label="Total Sum Salary ₹",
        value=f"₹ {total}"
        
    )
with col2:
    st.metric(
        label="Max Salary ₹",
        value=f"₹ {max_exp}"
    )
    
with col3:
    st.metric(
        label="Min Salary ₹",
        value=f"₹ {min_exp}"
    )


with col4:
    st.metric(
        label="Total Users 👤",
        value=f"{total_count}"
    )
# create an heading 
st.header("Create Grow App Best for Analysis")
# create a metric 
st.metric(
    label="Total revnue is in ₹",
    value=f"₹{total}",
    delta="10%"
)

# divider 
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

# add tabular layout 
st.divider()
st.header("Display in table")
st.table(df)

# visualized in chart 

show_chart=px.pie(
    df,
    names="Name",
    values="price", 
    hole=0.4,
    title="Filter visualized data salary wised"
)

# show chart 
st.plotly_chart(show_chart, width="content")

