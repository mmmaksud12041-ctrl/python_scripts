# Import pandas and inspect DataFrame dimensions, element count, and column data types
import pandas as pd
data = {
    "Name":["Ali","John","Sara"],
    "Marks":[80,90,75]
}
df = pd.DataFrame(data)

print("Shapes:",df.shape)
print("Size:",df.size)
print("Datafrrame:")
print(df.dtypes)
