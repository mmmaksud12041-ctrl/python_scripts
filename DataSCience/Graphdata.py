# Import NumPy for linear algebra norm and pandas for coordinate data
import numpy as np
import pandas as pd

# Build DataFrame of 2D points (X, Y)
data = {"Point":["P1","P2","P3","P4"],
        "X" : [2,5,1,7],
        "Y" : [3,7,4,9]}
df = pd.DataFrame(data)
# Extract first two points (P1 and P2) as numeric arrays
p1 = df.loc[0,["X","Y"]].values
p2 = df.loc[1,["X","Y"]].values
# Compute difference vector and Euclidean (L2) distance
difference = p2 - p1
distance = np.linalg.norm(difference)
print(df)
print("Difference Vector:",difference)
print("Euclidean Distance:",distance)
