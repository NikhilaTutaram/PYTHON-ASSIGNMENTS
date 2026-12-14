print("Day-3  Basic Level")
print("*********************")
name = input("Enter your full name: ")
city = input("Enter your city: ")
college = input("Enter your college name: ")
print("\n--- Student Information ---")
print("Full Name:", name)
print("City:", city)
print("College Name:", college)
print("\n--- Length of Strings ---")
print("Length of Name:", len(name))
print("Length of City:", len(city))
print("Length of College Name:", len(college))

print("*********************")
word = input("Enter a word: ")
print("First character:", word[0])
print("Last character:", word[-1])
print("First three characters:", word[:3])
print("Last three characters:", word[-3:])
print("Reverse order:", word[::-1])
print("Length of the string:", len(word))

print("**********************")
str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")
combined = str1 + str2
print("Joined strings:", combined)
print("Strings with space:", str1 + " " + str2)
print("First string repeated 5 times:", str1 * 5)
print("Uppercase:", combined.upper())
print("Lowercase:", combined.lower())

print("Day 3 - Medium Level")
print("************************")
name = input("Enter your full name: ")
clean_name = name.strip()
print("Cleaned Name:", clean_name)
print("Uppercase:", clean_name.upper())
print("Lowercase:", clean_name.lower())
print("Title Case:", clean_name.title())
print("Number of Characters:", len(clean_name))
names = clean_name.split()
print("First Name:", names[0])
print("Last Name:", names[-1])

print("*****************************")
sentence = input("Enter a sentence: ")
print("Total characters:", len(sentence))
words = sentence.split()
print("Total words:", len(words))
print("Total spaces:", sentence.count(" "))
vowels = 0
consonants = 0
digits = 0
sentence = sentence.lower()
for ch in sentence:
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
print("Total vowels:", vowels)
print("Total consonants:", consonants)
print("Total digits:", digits)

print("***************************")
paragraph = input("Enter a paragraph: ")
word = input("Enter the word to search: ")
if word in paragraph:
    print("Word found in the paragraph")
else:
    print("Word not found in the paragraph")
print("Position of the word:", paragraph.find(word))
print("Word count:", paragraph.count(word))
new_word = input("Enter the replacement word: ")
updated_paragraph = paragraph.replace(word, new_word)
print("Updated paragraph:", updated_paragraph)
start_word = input("Enter a word to check at the beginning: ")
print("Starts with:", paragraph.startswith(start_word))
end_word = input("Enter a word to check at the ending: ")
print("Ends with:", paragraph.endswith(end_word))
