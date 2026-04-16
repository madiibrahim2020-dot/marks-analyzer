print("Study Mark Analysis")

no_subjects = int(input("How many subjects do you have ? "))

subject_array = [None] * (no_subjects) #creating an array to store the subjects
marks_array = [None] * (no_subjects) #creating an array to store the

for i in range(no_subjects):
    subject_array[i] = str(input("Enter Your Subject name: ").upper())
    marks_array[i] = float(input(f"Enter your marks for {subject_array[i]}: "))
    mark = marks_array[i]
    subject = subject_array[i]

    if mark >= 80:
        level = "Strong"
    elif mark >= 60:
        level = "Moderate"
    else:
        level = "Weak"

    print(f"{subject}: {mark} ({level})")
    
total_marks = sum(marks_array)
average_marks = total_marks / no_subjects
highest_marks = max(marks_array)
lowest_marks = min(marks_array)

highest_subject = subject_array[marks_array.index(highest_marks)]
lowest_subject = subject_array[marks_array.index(lowest_marks)]

print(f"Total Marks: {total_marks:.2f}")
print(f"Average Marks: {average_marks:.2f}")        
print(f"Highest Marks: {highest_marks:.2f} in {highest_subject}")
print(f"Lowest Marks: {lowest_marks:.2f} in {lowest_subject}")

if average_marks >= 80:
    print("Performance Excellent")
elif average_marks >= 60:
    print("Performance Good")
elif average_marks >= 40:
    print("Performance Average")
else:
    print("Performance Needs Improvement")