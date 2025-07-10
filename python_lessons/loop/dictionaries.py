
# Dictionaries are used to store data values in key:value pairs.
# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
# Dictionaries are written with curly brackets, and have keys and values:

info = {
  "Name": "Junaid",
  "Age": 36,
  "Gender": "Male"
}
print(info)

# Dictionary items are presented in key:value pairs, and can be referred to by using the key name.
# Print the "Name" value of the dictionary:

print(info["Name"]) # It will return Junaid

# Create a student marks dictionary
# Keys: student names ("Ali", "Sara", "John", "Amina")

# Values: marks out of 100 (85, 92, 78, 88)


student_marks = {
    "Ali" : 85, "Sara": 92,
    "John":78, "Amina":88 }
# Task A: Print each student’s name and marks
# Use a for loop to print:
for name in student_marks:
    print(name,":",student_marks[name])

print()

# Task B: Calculate the average marks
# Using a for loop (not sum()), calculate and print the average marks of the students.
student = {
    "Ali" : 85, "Sara": 92,
    "John":78, "Amina":88 }
total = 0
for name in student:
 total = total + student[name]
count = len(student)
average = total / count
print("Avereage marks of students:", average)

print("."*60)
student = {
    "Ali" : 85, "Sara": 92,
    "John":78, "Amina":88 }
max_marks = 0
topper = ""

for name in student:
 if max_marks < student[name]:
    max_marks = student[name]
    topper = name
print(topper,"is having highest mark",max_marks)
