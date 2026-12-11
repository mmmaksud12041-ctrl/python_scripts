# Import pandas to read and inspect the UCI student performance CSV file
import pandas as pd

# Load student-por.csv into a DataFrame and preview the first few rows
df = pd.read_csv("student-por.csv")
print(df.head())
# Display summary statistics, numeric column means, and missing value counts per column
print("Description:")
print(df.describe())
print("Mean of numeric attributes:")
print(df.mean(numeric_only=True))
print("Missing values:")
print(df.isnull().sum())
