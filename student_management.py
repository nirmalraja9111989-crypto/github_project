# Student Marks Program

# Input student details
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

# Input marks for 5 subjects
marks1 = int(input("Enter marks for Subject 1: "))
marks2 = int(input("Enter marks for Subject 2: "))
marks3 = int(input("Enter marks for Subject 3: "))
marks4 = int(input("Enter marks for Subject 4: "))
marks5 = int(input("Enter marks for Subject 5: "))

# Calculate total and average
total = marks1 + marks2 + marks3 + marks4 + marks5
average = total / 5

# Determine grade
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

# Display result
print("\n--- Student Result ---")
print("Name:", name)
print("Roll No:", roll_no)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)