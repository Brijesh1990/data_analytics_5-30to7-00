import statistics
data=[2,4,8,10]
# Calculate Mean
print("Mean is :",statistics.mean(data))
# Calculate Square Deviation
mean = statistics.mean(data)
square_deviation = [(x - mean)**2 for x in data]
# Calculate Total Square Deviation
total = sum(square_deviation)
# Calculate Population Variance
variance = statistics.pvariance(data)
# Calculate Standard Deviation
std_dev = statistics.pstdev(data)

print("Dataset:", data)
print("Mean:", mean)
print("Square Deviation:", square_deviation)
print("Total Square Deviation:", total)
print("Population Variance:", variance)
print("Standard Deviation:", std_dev)