# Import pandas to read and analyze the iris dataset CSV
import pandas as pd

# Load iris.csv and preview initial rows
df = pd.read_csv("iris.csv")
print(df.head())
# Draw a random sample of 5 records with fixed seed
print("Sample:")
print(df.sample(5,random_state = 1))
# Select numeric columns and compute maximum and minimum values
num = df.select_dtypes(include="number")
print("Maximum:",num.max())
print("Minimum:",num.min())
# Inspect column names and count records per value in column '5.1'
print("Class counts:")
print(df.columns)
print(df['5.1'].value_counts())
