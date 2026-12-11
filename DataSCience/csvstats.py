# Import pandas to load CSV data and compute summary statistics
import pandas as pd

# Read employees dataset and select the SALARY column
df = pd.read_csv("employees.csv")
salary = df["SALARY"]
# Print individual descriptive statistics and full describe() summary
print("Count:",salary.count())
print("Mean:",salary.mean())
print("Median:",salary.median())
print("Variance:",salary.var())
print("Standard Deviation:",salary.std())
print("Maximum:",salary.max())
print("Minimum:",salary.min())
print("Quartile 1:",salary.quantile(0.25))
print("Quartile 2:",salary.quantile(0.50))
print("Quartile 3:",salary.quantile(0.75))
print(salary.describe())
