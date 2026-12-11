# Import pandas for tabular data manipulation and summary statistics
import pandas as pd

# Define student records dictionary and build a DataFrame
student = {
    "student_id":[1,2,3,4,5],
    "name":["Sara","John","Rahul","Neha","Zoya"],
    "marks":[80,70,60,90,70]
}
df = pd.DataFrame(student)
print(df)
# Compute central tendency metrics (mean, median, and mode list) on marks
print("Mean:",df["marks"].mean())
print("Median:",df["marks"].median())
print("Mode:",df["marks"].mode().tolist())
