import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

#TASK 1: Import Dataset and Perform Basic Exploration
# Load StudentData.csv and inspect summary stats, shape, and initial rows
df = pd.read_csv("StudentData.csv")
print("Statistical Description:\n",df.describe(include = "all"))
print("\nShape of dataset:",df.shape)
print("\nFirst three rows:\n",df.head(3))

#TASK 2: Handle Missing Values with Mean
# Fill missing values in Age and Fees columns using their respective column means
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Fees"] = df["Fees"].fillna(df["Fees"].mean())

#TASK 3: Encode Categorial Data
#One-Hot Encoding for "City"
# Expand "City" into integer dummy indicator columns
df = pd.get_dummies(df,columns = ["City"],dtype = int)
#Label ENcoding for "Admitted"
# Convert categorical "Admitted" labels into integer codes
le = LabelEncoder()
df["Admitted"] = le.fit_transform(df["Admitted"])

print("\nFinal Preprocessed Dataset:\n",df)
