# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Hafsa Fatima
#  GitHub username : HafsaFatima002
#  Date            : 5-12-26
#
#  ⚠ BEFORE YOU START
#  Practise the Session 05 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_05.py   (no spaces)
#                    e.g. ali_raza_task_05.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2
#
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0 --> .get() method is a safe way to look up a key in a dictionary.
#                           The default value to return if the key doesn't exist: 0.
#
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: {'x': 9} --> value is mutable, key is immutable
#
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 2 --> each (key:value) pair is count as 1
#
# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3 --> set omits dupe values
#
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: [1, 2, 3] --> the pipe operator performs union btw these 2 sets and dupes are removed!
#                                  sorted() creates a brand new sorted copy & always returns a list (smallest-largest)

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print Ali's marks, add Omar with 64,
# print every name with its marks, and add 5 to a SET called
# seen. It has 4 bugs.
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"])
#     marks.append("Omar", 64)
#
#     for name, m in marks:
#         print(name, m)
#
#     seen = {}
#     seen.add(5)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
#===========================================================
# Your code goes here:
#===========================================================
marks = {
    "Ali": 72, 
    "Sara": 95
    }

print(marks["Ali"]) # python is case-sensitive 'A' should be in uppercase
marks["Omar"] = 64 # AttributeError: append method is only limited to lists.

for name, m in marks.items(): # (name=key, m=value), ValueError: use .items() to get the values alongside the keys
    print(name, m)

seen = set() # AttributeError: If we type {}, a special rule:Python creates a dictionary instead of a empty set. To make an empty set, we use set()
seen.add(5) 
print(seen)
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
# Write a program that:
#   1. Asks for a sentence
#   2. Makes it lowercase and splits it into words
#   3. Counts each word with a dictionary and .get()
#   4. Prints each word and its count
#   5. Prints how many UNIQUE words there are (use a set)
#
# Example:
#   Sentence: The cat and the hat
#   the: 2
#   cat: 1
#   and: 1
#   hat: 1
#   Unique words: 4
#
# Bonus: also print the most common word.
#
#===========================================================
# Your code goes here:
#===========================================================

sentence = input("Enter a sentence: ")
words = sentence.lower().split()

word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word, count in word_count.items():
    print(word + ":", count)

unique_words = set(words)
print("Unique words:", len(unique_words))

# Bonus: Most common word
most_common = max(word_count, key=word_count.get)
print("Most common word:", most_common)

#===========================================================
# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
# 1. Make a dictionary of 5 students and their marks.
# 2. Add a 6th student.
# 3. Update one student's marks.
# 4. Delete one student (use del or pop).
# 5. Print every student and marks using .items().
# 6. Print the topper (name and marks) and the class average.
#
# Example (last two lines):
#   Topper: Sara (95)
#   Average: 78.5   (yours will depend on your marks)
#
#===========================================================
# Your code goes here:
#===========================================================
students = {
    "Sara": 90,
    "Ali": 75,
    "Hafsa": 85,
    "Ahmed": 70,
    "Zara": 80
}

# Add 6th student
students["Ayesha"] = 95

# Update one student's marks
students["Ali"] = 88

# Delete one student
del students["Ahmed"]

# Print every student and marks
for name, marks in students.items():
    print(name, ":", marks)

# Find topper and average
topper = max(students, key=students.get)
average = sum(students.values()) / len(students)

print("Topper:", topper, "(", students[topper], ")")
print("Average:", average)
#===========================================================
# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ['a', 'b'] --> .keys() only gets the keys and it grts casted into list
#
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {'a': 1, 'b': 1} --> .get(), looks up for the key inside the dict,
#                                          if found returns the value, if not returns 0.
#                                          we add +1 to whatever it returns & thhis whoole get assigns as value to the key were tryna add
#
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True False --> when we use in keyword with dict, it only check the keys not the values
#
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 3 --> set only keep unique values
#
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: [2, 3] --> & between two sets calculates intersection,
#                               sorted() take that intersected set sorts it and returns a list
#
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80 --> fetches the 1st index of the marks(key): list (value)


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should count how many times each fruit
# appears, print the counts, and print the unique fruits
# in sorted order. It has 4 bugs.
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1
#
#     for fruit, n in count.item():
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0])
#     print(sorted(unique)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
#===========================================================
# Your code goes here:
#===========================================================
fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1 #KeyError: cant add something that doest exit in the dict so we use .get() to do it correctly
                                   # this also keep tracks of how many time a key appeared 
for fruit, n in count.items():     # dict does not have any method named item(), we use .items() to get the (key: value) pair instaed 
    print(fruit, n)

unique = set(fruits)
unique = list(unique)    # we can't get a dedicated item from a set. cuz its indexless
print(unique[0])         # we either print the whole set ot convert it to list then fetch the item
print(sorted(unique))    # missing a closing bracket


# Additional stuff (if we use a dict instead of a list)
unique = set(count.keys()) #  .values() or .keys() should be used here
uniqueList = list(count)   # we cant get a dedicated item from a set. cuz its indexless
print(uniqueList[0])       # we either print the whole set ot convert it to list then fetch the item
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
# Write a menu that repeats (while True):
#   1. Add contact     -> ask for a name and number, save it
#   2. Search contact  -> ask for a name; use .get() to print
#                         the number or "Not found"
#   3. Delete contact  -> remove it (print a message if it
#                         isn't there)
#   4. Show all        -> print every name and number
#   5. Quit            -> break
#
# Example:
#   1) Add  2) Search  3) Delete  4) Show  5) Quit
#   Choose: 1
#   Name: Ali
#   Number: 0300-1234567
#   Choose: 2
#   Name: Sara
#   Not found
#
#===========================================================
# Your code goes here:
#===========================================================

contacts = {}

while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")

    choice = input("Choose: ")

    # 1. Add contact
    if choice == "1":
        name = input("Name: ")
        number = input("Number: ")

        contacts[name] = number
        print("Contact added successfully!")

    # 2. Search contact
    elif choice == "2":
        name = input("Name: ")

        number = contacts.get(name)

        if number:
            print("Number:", number)
        else:
            print("Not found")

    # 3. Delete contact
    elif choice == "3":
        name = input("Name: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    # 4. Show all contacts
    elif choice == "4":
        if contacts:
            for name, number in contacts.items():
                print(name, ":", number)
        else:
            print("No contacts saved!")

    # 5. Quit
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")

#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using dictionaries or
# sets. Choose ONE option (or create your own):
#
#   Option A: Base counter
#     Ask for a DNA sequence. Count A, T, G and C with a
#     dictionary and print each count.
#     Example: ATGCAT -> {'A': 2, 'T': 2, 'G': 1, 'C': 1}
#
#   Option B: Compare two species lists
#     Make two sets of species found at two sites. Print the
#     species found at both sites, at only site 1, and the
#     total number of different species.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a dict or set.
#     Describe it in a comment first.
#
#===========================================================
# Your code goes here: (option A)
#===========================================================
# Option A: DNA Base Counter
# This program counts A, T, G and C bases in a DNA sequence.

sequence = input("Enter a DNA sequence: ")
sequence = sequence.upper()

base_count = {
    "A": 0,
    "T": 0,
    "G": 0,
    "C": 0
}

for base in sequence:
    if base in base_count:
        base_count[base] += 1

print("Base Counts:", base_count)

#===========================================================
