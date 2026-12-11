import pandas as pd
data = {
    "Name" : ["Ali","Sara","John"],
    "Marks" : [80,90,75]
}
df = pd.DataFrame(data)
print(df.loc[0])
print(df.loc[1])
