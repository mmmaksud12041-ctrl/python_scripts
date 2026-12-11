# Import pandas for DataFrame operations and dispersion calculations
import pandas as pd

# Define 12-month sales data (in thousands) and create a DataFrame
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
"Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
"Sales": [120, 135, 150, 160, 145, 155, 165, 170, 160, 175, 180, 300]
}
df = pd.DataFrame(data)
print("Monthly Sales:")
print(df)
# Calculate spread metrics: range (max - min), sample variance, and sample standard deviation
ran = df["Sales"].max() - df["Sales"].min()
var = df["Sales"].var()
std = df["Sales"].std()
print("Range:",ran)
print("Variance:",var)
print("Standard Deviation:",std)
