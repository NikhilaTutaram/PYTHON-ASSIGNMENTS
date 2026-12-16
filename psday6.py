print("Day-6 - Basic level")
print("*******************")
student = {
    "student_id": 101,
    "name": "Nikhila",
    "age": 22,
    "course": "B.Tech IT",
    "college": "Bapatla Engineering College"
}
print("Student Details:", student)
print("Student ID:", student["student_id"])
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
print("College:", student["college"])
print("Dictionary Keys:", student.keys())
print("Dictionary Values:", student.values())
print("Total Elements:", len(student))


print("**********************")
languages = {
    "Python": "Guido van Rossum",
    "Java": "James Gosling",
    "C": "Dennis Ritchie",
    "C++": "Bjarne Stroustrup",
    "JavaScript": "Brendan Eich"
}
print("Complete Dictionary:", languages)
print("Python Creator:", languages["Python"])
languages["Ruby"] = "Yukihiro Matsumoto"
print("After Adding:", languages)
languages.update({"Java": "James Gosling (Updated)"})
print("After Updating:", languages)
languages.pop("C")
print("After Removing:", languages)
if "Python" in languages:
    print("Python exists in the dictionary")
else:
    print("Python does not exist in the dictionary")
if "PHP" not in languages:
    print("PHP does not exist in the dictionary")
print("Final Dictionary:", languages)


print("**********************")
products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Headphones": 1500,
    "Keyboard": 1000,
    "Mouse": 500
}
print("Product Names:")
for name in products.keys():
    print(name)
print("\nProduct Prices:")
for price in products.values():
    print(price)
print("\nProduct Details:")
for key, value in products.items():
    print(key, ":", value)
print("\nTotal Products:", len(products))
copied_products = products.copy()
print("\nCopied Dictionary:", copied_products)
copied_products.clear()
print("\nOriginal Dictionary:", products)
print("Copied Dictionary:", copied_products)

print("****Meedium level****")
employees = {
    101: 25000,
    102: 30000,
    103: 35000,
    104: 20000,
    105: 40000
}
print("Employee Details:", employees)
emp_id = 103
if emp_id in employees:
    print("Employee Salary:", employees.get(emp_id))
else:
    print("Employee Not Found")
employees.update({103: 45000})
print("After Updating:", employees)
employees.pop(102)
print("After Removing:", employees)
print("\nEmployee ID and Salary:")
for emp_id, salary in employees.items():
    print("Employee ID:", emp_id, "Salary:", salary)
total_salary = sum(employees.values())
print("\nTotal Salary:", total_salary)
highest_salary = max(employees.values())
print("Highest Salary:", highest_salary)
lowest_salary = min(employees.values())
print("Lowest Salary:", lowest_salary)

print("************************")


