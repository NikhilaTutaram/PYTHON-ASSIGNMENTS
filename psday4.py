print("Day 4 - Basic Level")
print("*********************")
marks = [85, 90, 78, 95, 88]
print("Marks List:", marks)
print("First Subject Mark:", marks[0])
print("Last Subject Mark:", marks[-1])
total = sum(marks)
print("Total Marks:", total)
average = total / len(marks)
print("Average Marks:", average)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

print("************************")
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print("Complete List:", numbers)
print("First five elements:", numbers[:5])
print("Last five elements:", numbers[-5:])
print("Elements from index 2 to 6:", numbers[2:7])
print("Reverse order:", numbers[::-1])
print("Even index elements:", numbers[::2])
print("Odd index elements:", numbers[1::2])
print("Length of list:", len(numbers))

print("*************************")
list1 = ["Python", "Java", "C", "C++", "JavaScript"]
list2 = ["HTML", "CSS", "SQL", "PHP", "Ruby"]
combined = list1 + list2
print("Combined List:", combined)
repeated = list1 * 3
print("Repeated List:", repeated)
print("Is Python available?", "Python" in list1)
print("Is Python not available in list2?", "Python" not in list2)
print("Total elements in list1:", len(list1))
print("Total elements in list2:", len(list2))
print("Total elements in combined list:", len(combined))
list1[1] = "C#"
print("Updated First List:", list1)
print("Second List:", list2)

print("Day 4 - Medium Level")
print("***********************")
list1 = ["Python", "Java", "C", "C++", "JavaScript"]
list2 = ["HTML", "CSS", "SQL", "PHP", "Ruby"]
combined = list1 + list2
print("Combined List:", combined)
repeated = list1 * 3
print("Repeated List:", repeated)
print("Is Python available?", "Python" in list1)
print("Is Python not available in list2?", "Python" not in list2)
print("Total elements in list1:", len(list1))
print("Total elements in list2:", len(list2))
print("Total elements in combined list:", len(combined))
list1[1] = "C#"
print("Updated First List:", list1)
print("Second List:", list2)

print("***************************")
cart = ["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse"]
print("Initial Shopping Cart:", cart)
cart.append("Charger")
print("After adding one product:", cart)
cart.extend(["USB Cable"])
print("After adding another product:", cart)
cart.remove("Keyboard")
print("After removing a product:", cart)
cart[1] = "Smart Watch"
print("After updating a product:", cart)
cart.insert(2, "Tablet")
print("After inserting a product:", cart)
cart.pop()
print("After using pop():", cart)
print("Final Shopping Cart:", cart)
print("Total number of products:", len(cart))

print("****************************")
numbers = []
for i in range(10):
    n = int(input("Enter a number: "))
    numbers.append(n)
print("Original List:", numbers)
numbers.sort()
print("Ascending Order:", numbers)
numbers.sort(reverse=True)
print("Descending Order:", numbers)
even = []
for n in numbers:
    if n % 2 == 0:
        even.append(n)
print("Even Numbers:", even)
odd = []
for n in numbers:
    if n % 2 != 0:
        odd.append(n)
print("Odd Numbers:", odd)
unique_numbers = sorted(set(numbers))
if len(unique_numbers) >= 2:
    print("Second Largest Number:", unique_numbers[-2])
else:
    print("Second largest number does not exist")
if len(unique_numbers) >= 2:
    print("Second Smallest Number:", unique_numbers[1])
else:
    print("Second smallest number does not exist")

    




