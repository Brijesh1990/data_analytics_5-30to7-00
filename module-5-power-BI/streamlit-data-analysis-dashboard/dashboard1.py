# used to create a dashboard 
import streamlit as st 
import pandas as pd 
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
    value="₹ 500000.00",
    delta="10%"
)