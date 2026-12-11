# Import pandas and compute summary statistics for numerical columns
import pandas as pd
data = {
    "Marks":[80,90,75,85,95]
}
df = pd.DataFrame(data)
print(df.describe())
