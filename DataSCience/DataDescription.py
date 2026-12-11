# Import pandas and display descriptive statistics for the DataFrame
import pandas as pd
data = {
'Name': ['Ali', 'Sara', 'John'],
'Marks': [80, 90, 75]
}
df = pd.DataFrame(data)
print(df.describe())
