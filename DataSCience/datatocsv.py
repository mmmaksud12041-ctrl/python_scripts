# Import standard I/O, NumPy, and pandas modules
import io
import numpy as np
import pandas as pd

# Define sample CSV string containing student records with some "-" placeholders
data = """City,Age,Fees,Admitted
Mumbai,18,35000,Yes
Pune,19,42000,No
Nagpur,20,39000,Yes
Mumbai,21,-,Yes
Pune,-,41000,No
Nagpur,22,45000,Yes
Mumbai,23,48000,No
Pune,24,52000,Yes
Nagpur,25,56000,No
Mumbai,26,60000,Yes"""

# Write the CSV data to StudentData.csv on disk
with open("StudentData.csv","w") as f:
    f.write(data)
