print("Day 1 - Basic level")
print("*******************")
print("Name : Tutaram Nikhila")
print("Age : 21")
print("Qualification : B.Tech in Information Technology")
print("College : Bapatla Engineering College")
print("City : Bapatla")


print("********************")
name = input("Enter student name: ")
s1 = int(input("Enter marks in Subject 1: "))
s2 = int(input("Enter marks in Subject 2: "))
s3 = int(input("Enter marks in Subject 3: "))
s4 = int(input("Enter marks in Subject 4: "))
s5 = int(input("Enter marks in Subject 5: "))
total = s1 + s2 + s3 + s4 + s5
average = total / 5
print("Student Name:", name)
print("Subject 1:", s1)
print("Subject 2:", s2)
print("Subject 3:", s3)
print("Subject 4:", s4)
print("Subject 5:", s5)
print("Total Marks:", total)
print("Average Marks:", average)

print("***********************")
name = input("Enter your name: ")
age = input("Enter your age: ")
qualification = input("Enter your qualification: ")
college = input("Enter your college name: ")
city = input("Enter your city: ")
email = input("Enter your email: ")
print("\n========== PERSONAL PROFILE ==========")
print("Name          : " + name)
print("Age           : " + age)
print("Qualification : " + qualification)
print("College       : " + college)
print("City          : " + city)
print("Email         : " + email)

print("Day 1 - Medium level")
print("***********************")
p1 = input("Enter first product name: ")
q1 = int(input("Enter quantity: "))
price1 = float(input("Enter price: "))
p2 = input("Enter second product name: ")
q2 = int(input("Enter quantity: "))
price2 = float(input("Enter price: "))
p3 = input("Enter third product name: ")
q3 = int(input("Enter quantity: "))
price3 = float(input("Enter price: "))
p4 = input("Enter fourth product name: ")
q4 = int(input("Enter quantity: "))
price4 = float(input("Enter price: "))
p5 = input("Enter fifth product name: ")
q5 = int(input("Enter quantity: "))
price5 = float(input("Enter price: "))
c1 = q1 * price1
c2 = q2 * price2
c3 = q3 * price3
c4 = q4 * price4
c5 = q5 * price5
total = c1 + c2 + c3 + c4 + c5
print("\n----- Shopping Bill -----")
print(p1, ":", c1)
print(p2, ":", c2)
print(p3, ":", c3)
print(p4, ":", c4)
print(p5, ":", c5)
print("Total Bill Amount:", total)

print("***********************")
emp_id = input("Enter employee ID: ")
name = input("Enter employee name: ")
department = input("Enter department: ")
salary = float(input("Enter basic salary: "))
hra = salary * 20 / 100
da = salary * 10 / 100
gross_salary = salary + hra + da
print("\n----- Employee Salary Details -----")
print("Employee ID:", emp_id)
print("Employee Name:", name)
print("Department:", department)
print("Basic Salary:", salary)
print("HRA:", hra)
print("DA:", da)
print("Gross Salary:", gross_salary)

print("***********************")
print("Procedural Programming")
def area(length, width):
    result = length * width
    return result
l = float(input("Enter length: "))
w = float(input("Enter width: "))
a = area(l, w)

print("***********************")
print("Object Oriented Programming")
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
l = float(input("Enter length: "))
w = float(input("Enter width: "))
r = Rectangle(l, w)
print("Area of Rectangle:", r.area())
print("Area of Rectangle:", a)






