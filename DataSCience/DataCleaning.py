# Import pandas and check total row count and missing (null) values per column
import pandas as pd
data = {
    "Name":["Ali","Sara","John"],
    "Marks":[80,90,None]
}
df = pd.DataFrame(data)
print("Number of observation:",len(df))
print("Missing values:")
print(df.isnull().sum())
