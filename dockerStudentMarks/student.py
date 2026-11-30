name = input("Enter student name: ")
college = input("Enter student college: ")
city = input("Enter city: ")

no_ofsubjects = int(input("Enter number of subs: "))
total = 0

for i in range(0, no_ofsubjects):
    marks = int(input("Enter marks: "))
    total = total+marks

print("Total Marks: ", total)

avg = total / no_ofsubjects
print("Average is: ", avg)