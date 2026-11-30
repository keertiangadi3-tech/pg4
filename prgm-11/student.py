# Student Details Application

name = input("Enter Student Name: ")
program = input("Enter Program: ")
semester = input("Enter Semester: ")

n = int(input("Enter number of courses: "))

courses = []

for i in range(n):
    course = input("Enter Course Name: ")
    marks = int(input("Enter Marks: "))
    courses.append((course, marks))

# Display Student Details

print("\n----- STUDENT DETAILS -----")

print("Name:", name)
print("Program:", program)
print("Semester:", semester)

print("\n----- COURSE DETAILS -----")

for course, marks in courses:
    print(course, ":", marks)

# Display Failed Courses

print("\n----- COURSES WITH MARKS BELOW 50 -----")

found = False

for course, marks in courses:
    if marks < 50:
        print(course, ":", marks, "- FAIL")
        found = True

if not found:
    print("No courses below 50 marks.")