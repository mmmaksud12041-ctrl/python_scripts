# Import pandas, NumPy, and SciPy stats for quantiles and Z-score computation
import pandas as pd
import numpy as np
from scipy import stats

# Create a single-column DataFrame of 25 employee salaries (in thousands)
salary = [25,30,28,35,40,32,29,45,50,38,42,36,31,
33,27,48,52,34,39,41,37,30,29,100,105]
df = pd.DataFrame({"Salary":salary})
# Compute quartiles (25th, 50th, 75th percentiles) and the 90th percentile
Q1 = df["Salary"].quantile(0.25)
Q2 = df["Salary"].quantile(0.50)
Q3 = df["Salary"].quantile(0.75)
per = df["Salary"].quantile(0.90)
# Compute Interquartile Range (IQR) and 1.5*IQR outlier fences
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers_iqr = df[(df[salary<lower_bound])|(df[salary>upper_bound])]
# Compute absolute Z-scores and flag observations exceeding threshold 3
z_scores = np.abs(stats.zscore(df["Salary"]))
ts = 3
outliers_z = df[z_scores>ts]
print("Salary:",df)
print("Q1;",Q1)
print("Q2:",Q2)
print("Q3:",Q3)
print("25th Percentile:",Q1)
print("50th Percentile:",Q2)
print("75th Percentile:",Q3)
print("90th Percentile:",per)
print("IQR outliers:",outliers_iqr)
print("Z outliers:",outliers_z)
