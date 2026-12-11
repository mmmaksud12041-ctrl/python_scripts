import pandas as pd
data = {
    "Name":["Ali","Sara","John"],
    "Marks":[80,90,75]
}
df = pd.DataFrame(data)
new_rows = [
    ["Ali",80],
    ["Sara",90],
    ["John",None],
    [None,70],
    ["Ali",None]
]
new_df = pd.DataFrame(new_rows,columns=["Name","Marks"])
# Concatenate DataFrames with a fresh sequential index
df = pd.concat([df,new_df], ignore_index=True)
df["remarks"] = None
print(df)
