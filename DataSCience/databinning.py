# Import pandas for reading tabular data and binning continuous values
import pandas as pd
#Load Student Marks Dataset
# Reference URL for Student Marks dataset and load local CSV into DataFrame
url_marks = "https://raw.githubusercontent.com/selva86/datasets/master/Student_Marks.csv"
df_marks = pd.read_csv("dummy_students.csv")

#Display First 5 Rows
print("---First Five Rows---")
print(df_marks.head(5))

#Discretize Marks column into 5 categories
# Bin numeric Marks into 5 equal-width intervals labeled by performance level
labels = ["Poor","Below_Average","Average","Above_Average","Excellent"]
df_marks["Performance_level"] = pd.cut(df_marks["Marks"],bins = 5,labels=labels)

#Display First 10 Rows of updated dataset
print("\n---First Ten Rows after Discretization---")
print(df_marks.head(10))
