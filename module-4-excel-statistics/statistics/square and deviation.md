# Square Deviation and Variance in Statistics

## 1. Given Dataset

```python
data = [2, 4, 6, 8, 10]
```

## 2. Calculate Mean

Formula:

\[
Mean = \frac{\sum X}{N}
\]

Calculation:

\[
Mean = \frac{2+4+6+8+10}{5}
\]

\[
Mean = \frac{30}{5} = 6
\]

**Mean = 6**

## 3. Calculate Square Deviation

Formula:

\[
(x-\bar{x})^2
\]

| X | Mean | X - Mean | Square Deviation |
|---:|---:|---:|---:|
| 2 | 6 | -4 | 16 |
| 4 | 6 | -2 | 4 |
| 6 | 6 | 0 | 0 |
| 8 | 6 | 2 | 4 |
| 10 | 6 | 4 | 16 |
| **Total** | | | **40** |

**Total Square Deviation = 40**

## 4. Calculate Population Variance

Formula:

\[
\sigma^2 = \frac{\sum (x-\mu)^2}{N}
\]

Calculation:

\[
Variance = \frac{40}{5}
\]

**Population Variance = 8**

## 5. Calculate Standard Deviation

Formula:

\[
SD = \sqrt{Variance}
\]

Calculation:

\[
SD = \sqrt{8}
\]

**Standard Deviation = 2.828**

## 6. Python Implementation

```python
import statistics

data = [2, 4, 6, 8, 10]

# Calculate Mean
mean = statistics.mean(data)

# Calculate Square Deviation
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
```

## 7. Output

```text
Dataset: [2, 4, 6, 8, 10]
Mean: 6
Square Deviation: [16, 4, 0, 4, 16]
Total Square Deviation: 40
Population Variance: 8
Standard Deviation: 2.8284271247461903
```

## 8. Important Formulas Summary

| Statistical Concept | Formula | Result |
|---|---|---:|
| Mean | Sum of values / N | 6 |
| Square Deviation | (X - Mean)² | 16, 4, 0, 4, 16 |
| Total Square Deviation | Sum of squared deviations | 40 |
| Population Variance | Total / N | 8 |
| Standard Deviation | √Variance | 2.828 |

## 9. Real-World Applications in Data Analytics

1. **Student Performance:** Measure variation in student marks.
2. **Sales Analysis:** Identify fluctuations in monthly sales.
3. **Finance:** Measure variability in investment returns.
4. **Customer Analysis:** Understand differences in customer spending.
5. **Quality Control:** Measure consistency in product measurements.

**Conclusion:** Square deviation measures the squared difference between each data value and its mean. Variance calculates the average squared deviation, while standard deviation represents the spread in the original unit.