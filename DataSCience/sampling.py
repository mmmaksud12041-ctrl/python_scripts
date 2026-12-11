# Import pandas (aliased as p) for DataFrame creation and sampling methods
import pandas as p

# Construct sample employee DataFrame across IT, HR, and Sales departments
data={'Employee_ID':range(1,16),
'Department':['IT','HR','Sales','IT','HR','Sales','IT','HR',
'Sales','IT','HR','Sales','IT','HR','Sales'],
'Age':[25,28,30,26,32,29,27,31,35,24,30,33,28,29,36],
'Salary':[30,35,40,32,38,42,31,36,45,29,39,43,34,37,48]}
df = pd.DataFrame(data)
# Simple random sample of 5 rows with fixed seed
print("Simple Random Sampling:")
print(df.sample(5,random_state = 1))
# Systematic sample taking every 3rd row starting from index 0
print("Systematic Sampling (every 3rd):")
print(df.iloc[::3])
# Stratified sample selecting 1 random employee per department
print("Stratified Sampling:")
print(df.groupby("Department").sample(n=1,random_state=1))
