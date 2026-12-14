print("Day 2 - Basic level")
print("*******************")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
floor_division = a // b
modulus = a % b
exponentiation = a ** b
print("\n----- Mathematical Operations -----")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Floor Division:", floor_division)
print("Modulus:", modulus)
print("Exponentiation:", exponentiation)

print("*******************")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("First number is greater:", a > b)
print("First number is smaller:", a < b)
print("Both numbers are equal:", a == b)

print("*******************")
a = 50
print("Initial value:", a)
a += 10
print("After += 10:", a)
a -= 5
print("After -= 5:", a)
a *= 2
print("After *= 2:", a)
a /= 5
print("After /= 5:", a)
a //= 2
print("After //= 2:", a)
a %= 3
print("After %= 3:", a)
a **= 2
print("After **= 2:", a)

print("Day 2 - Medium level")
print("*******************")
age = int(input("Enter student age: "))
percentage = float(input("Enter student percentage: "))
income = float(input("Enter family annual income: "))
if age >= 18 and age <= 25 and percentage >= 85 and income < 300000:
    print("Student is eligible for scholarship")
else:
    print("Student is not eligible for scholarship")

print("*******************")
languages = []
for i in range(5):
    lang = input("Enter a programming language: ")
    languages.append(lang)
search = input("Enter a language to search: ")
if search in languages:
    print(search, "is available in the list")
else:
    print(search, "is not available in the list")
text = "Python Programming"
print("Python" in text)
print("Java" not in text)

print("********************")
list1 = [10, 20, 30, 40]
list2 = [10, 20, 30, 40]
print(list1 == list2)
print(list1 is list2)
print(list1 is not list2)
print(id(list1))
print(id(list2))
list3 = list1
print(list1 == list3)
print(list1 is list3)
print(list1 is not list3)
print(id(list1))
print(id(list3))





