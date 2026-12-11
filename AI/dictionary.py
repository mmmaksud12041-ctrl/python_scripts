# Map student names to their marks/percentages
stud_dict = {
   "Muskan":9.55, "Rukaiyya":8.91, "Saba":9.45,"Sumaiya":8.90}
topper_name = None
topper_marks = 0
# Iterate through students, display records, and track the highest score
for i in stud_dict:
    print(i,":",stud_dict[i],"%")
    if stud_dict[i] > topper_marks:
        topper_marks = stud_dict[i]
        topper_name = i

print("Topper Is:",topper_name,"with marks",topper_marks)
