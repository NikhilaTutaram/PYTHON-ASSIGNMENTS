print("Day 7 - Basic level")
print("*********************")
numbers = {10, 20, 30, 40, 50, 10, 20, 60, 30, 70}
print("Original Set:", numbers)
print("Number of Unique Elements:", len(numbers))
numbers.add(80)
print("After Adding:", numbers)
numbers.remove(40)
print("After Removing:", numbers)
if 30 in numbers:
    print("30 exists in the set")
else:
    print("30 does not exist in the set")
if 100 not in numbers:
    print("100 does not exist in the set")
print("Final Set:", numbers)

print("***********************")
group1 = {"Python", "Java", "C", "C++", "HTML"}
group2 = {"Python", "JavaScript", "C", "SQL", "HTML"}
print("Group 1:", group1)
print("Group 2:", group2)
print("\nAll Unique Languages:", group1 | group2)
print("Common Languages:", group1 & group2)
print("Languages Only in Group 1:", group1 - group2)
print("Languages Only in Group 2:", group2 - group1)
print("\nUnion:", group1.union(group2))
print("Intersection:", group1.intersection(group2))
print("Difference:", group1.difference(group2))

print("***********************")
numbers = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
print("Original Set:", numbers)
print("Maximum Number:", max(numbers))
print("Minimum Number:", min(numbers))
print("Sum of Elements:", sum(numbers))
print("Total Elements:", len(numbers))
removed = numbers.pop()
print("Removed Element:", removed)
print("After Removing:", numbers)
original_values = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
immutable_set = frozenset(original_values)
print("Immutable Set:", immutable_set)
numbers.clear()
print("After Clearing:", numbers)

print("****Medium level*******")
print("**********************")
numbers = list(map(int, input("Enter numbers: ").split()))
print("Original List:", numbers)
unique_set = set(numbers)
print("Unique Elements:", unique_set)
duplicates = len(numbers) - len(unique_set)
print("Number of Duplicates Removed:", duplicates)
unique_list = list(unique_set)
print("Unique Elements in Ascending Order:", sorted(unique_list))

print("***************************")
coding = {101, 102, 103, 104, 105}
sports = {103, 104, 106, 107}
cultural = {104, 105, 108, 109}
all_three = coding & sports & cultural
print("Students Participating in All Three Events:", all_three)
all_students = coding | sports | cultural
print("Students Participating in At Least One Event:", all_students)
only_coding = coding - sports - cultural
print("Students Participating Only in Coding:", only_coding)
coding_sports = (coding & sports) - cultural
print("Students in Coding and Sports but Not Cultural:", coding_sports)
exactly_one = {
    student for student in all_students
    if (student in coding) + (student in sports) + (student in cultural) == 1
}
print("Students Participating in Exactly One Event:", exactly_one)
all_college_students = {101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111}
not_participated = all_college_students - all_students
print("Students Who Did Not Participate in Any Event:", not_participated)

print("************************")
set1 = {10, 20, 30, 40}
set2 = {20, 30, 40, 50, 60}
print("First Set:", set1)
print("Second Set:", set2)
print("Is First Set a Subset of Second Set?", set1.issubset(set2))
print("Is Second Set a Subset of First Set?", set2.issubset(set1))
print("Is First Set a Superset of Second Set?", set1.issuperset(set2))
print("Are Both Sets Disjoint?", set1.isdisjoint(set2))
common = set1 & set2
print("Common Elements:", common)
if set1.issubset(set2):
    print("First set is a subset of second set.")
else:
    print("First set is not a subset of second set.")
if set1.isdisjoint(set2):
    print("Both sets have no common elements.")
else:
    print("Both sets have common elements.")
