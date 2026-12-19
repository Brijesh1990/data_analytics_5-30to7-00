import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd 
import statistics 
# stores all outcome possibility in probability
# find probability to outcome two heads 

outcomes={"HH", "HT","TH","TT"}
fav=0

for result in outcomes:
    if result=="HH":
        fav +=1
probability=fav/len(outcomes)

print("Probabilty outcome result :",probability)
print("Percentage Probabilty outcome result :",probability*100)

