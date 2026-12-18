print("Day 8 - Basic level")
print("*******************")
name = input("Enter your full name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")
city = input("Enter your city: ")
college = input("Enter your college name: ")
course = input("Enter your course name: ")
print("\n----- Personal Information -----")
print("Full Name   :", name)
print("Age         :", age)
print("Gender      :", gender)
print("City        :", city)
print("College     :", college)
print("Course      :", course)
print("--------------------------------")

print("****************************")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)

print("******************************")
nums = list(map(int, input("Enter five numbers: ").split()))
print("Original List:", nums)
print("First Element:", nums[0])
print("Last Element:", nums[-1])
print("Sum of Elements:", sum(nums))
print("Maximum Value:", max(nums))
print("Minimum Value:", min(nums))
print("Average:", sum(nums) / len(nums))


print("****Medium level****")
print(*********************")
      name = input("Enter student name: ")
sid = int(input("Enter student ID: "))
marks = list(map(int, input("Enter five subject marks: ").split()))
attendance = float(input("Enter attendance percentage: "))
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)
print("\n----- Student Information -----")
print("Student Name:", name)
print("Student ID:", sid)
print("Subject Marks:", marks)
print("Attendance:", attendance, "%")
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

print("*************************")
nums = tuple(map(int, input("Enter ten numbers: ").split()))
print("Original Tuple:", nums)
print("First Element:", nums[0])
print("Last Element:", nums[-1])
print("Sum:", sum(nums))
print("Average:", sum(nums) / len(nums))
print("Maximum:", max(nums))
print("Minimum:", min(nums))
even = [x for x in nums if x % 2 == 0]
odd = [x for x in nums if x % 2 != 0]
print("Even Numbers:", even)
print("Odd Numbers:", odd)
search = int(input("Enter number to search: "))
if search in nums:
    print("Number Found")
else:
    print("Number Not Found")

print("******************************")
import ast
students = ast.literal_eval(input("Enter student dictionary: "))
print("Complete Dictionary:", students)
print("Student Names:", students.keys())
print("Student Marks:", students.values())
marks = list(students.values())
print("Average Marks:", sum(marks) / len(marks))
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
name = input("Enter student name to search: ")
if name in students:
    print("Student Found")
    print("Marks:", students[name])
else:
    print("Student Not Found")
print("Students Scored Above 80:")
for name, mark in students.items():
    if mark > 80:
        print(name, ":", mark)

print("************************")





      
