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
sentences = input("Sentence: ").strip()
sentences = sentences.lower()
words = sentences.split(" ")

dictionary = {}

for word in words:

    # dictionary[word] = : get the word as key for the dict. Also if 'word' didn't exist, this creates it. If it did, it updates it.
    # dictionary.get(word, 0): checks the dictionary for the word (key). If found, it returns the current count (value). If NOT found, it returns 0 (value)
    # +1: takes whatever number the .get() just returned and adds 1 to it. Every time the loop sees this word, it adds a tally mark. it counts the numer of times that key appeared
  
    dictionary[word] = dictionary.get(word, 0) + 1

for key, value in dictionary.items():
    print(f"{key}: {value}")

# convert list to set, to find the unique values cuz set take repeatative values on the 1st time only
uniqueWords = set(words)
print(f"Unique Word Count: {len(uniqueWords)}")


# assume this is what our dict looks like --> dictionary = {"the": 2, "cat": 1, "and": 1, "hat": 1}
# The keys are the words. The values are the counts.
# We can use the max(dict, key=dict.get) method to find the highest value in the dict to get the most common word, cuz 
# the word that appears the most often is exactly the one with the highest count number (value)

commonWords = max(dictionary, key=dictionary.get)
commonWordValue =  dictionary[commonWords]
print(f"Most common word: {commonWords} --> {commonWordValue} times")

# I noticed something that if 2 words have same no. count (value) then the "1st come, 1st serve" rule is followed
# lets make something that gives all the words that are most common not just once.

highestValue = max(dictionary.values()) # gets the highest value from the values
for key, value in dictionary.items():

    if value == highestValue:
        print(f"{key} --> {value} times")
#===========================================================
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
    "Ali": 77,
    "Adeel": 88,
    "Sameer": 66
}

while True:

    print("\n=== Student Dictionary ===")
    print(f"1. add a student\n2. remove a student\n3. update student marks\n4. show all\n5. show class average\n6. show topper\n7. Quit")
    choice = input("Enter your choice: ")


    if choice == "1":

        studentName = input("Enter student name: ")
        studentMarks = int(input("Enter student marks: "))

        students[studentName] = studentMarks
        print(f"Added {studentName}! to the list.")


    elif choice == "2":

        name = input("Enter student name: ")

        if name in students:
            del students[name]
            print(f"{name} has been deleted!")
        else:
            print("Student doesnt exits in the dictionary.")
            

    elif choice == "3":

        name = input("Enter the name you want to update: ")

        if name in students:
            marks = int(input("Enter updated marks: "))
            students[name] = marks
            print(f"{name} has been updated!")
        else:
            print("Student doesnt exits in the dictionary.", end="\n")


    elif choice == "4":

        if len(students.items()) != 0:
            print("\n===== Student Data =====")

            for name, marks in students.items():
                print(f"{name}: {marks}")
        else:
            print("No data found. The records is empty")


    elif choice == "5":

        if len(students.items()) != 0:
            average = sum(students.values())/len(students)
            print(f"Average: {average}")
        else:
            print("No data found. To calculate average.")

    elif choice == "6":

        if len(students.items()) != 0:
            topperName = max(students, key=students.get)
            topperMarks = students[topperName]
            print(f"Topper: {topperName}: {topperMarks}")
        else:
            print("Student doesnt exits in the dictionary.")

    else:
        print("Bye!")
        break
#===========================================================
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

phoneBook = {}

while True:

    print("1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choose = input("Choose: ")

    if choose == "1":

        name = input("Name: ")
        number = int(input("Number: "))

        phoneBook[name] = number
        print(f"{name} Added to the Phone Book!")


    elif choose == "2":

        name = input("Name to search: ")

        search = phoneBook.get(name, "Not found!")
        print(f"{name}: {search}")

        # for key, value in phoneBook.items():
        #     if key == name:
        #         print(f"{name}: {value}")
        #     else:
        #         print("Not found!")


    elif choose == "3":

        name = input("Enter the name you want to delete: ")

        for key in list(phoneBook.keys()): # was facing a runtime error with --> for key in phoneBook:
            if key == name:
                del phoneBook[key]
                print(f"{key} has been deleted!")
                break
        else:                                       # this else is with for loop, not with the if statement
                print("Not found, cannot delete.")


    elif choose == "4":

        if len(phoneBook) != 0:
            
            count = 1
            for key, value in phoneBook.items():
                print(f"{count}. {key}: {value}")
                count +=1
        else:
                print("the Phone Book is empty!")

    elif choose == "5":
        print("Bye!")
        break
else:
    print("Please enter number between (1-5).")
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
# Your code goes here: (Option: B)
#===========================================================
# Both data lists are generated with AI.
# Data: Species found at Site 1
site1 = [
    "Red Fox", 
    "Gray Wolf", 
    "White-tailed Deer", 
    "Eastern Cottontail", 
    "Raccoon", 
    "American Black Bear"
]

# Data: Species found at Site 2
site2 = [
    "Gray Wolf", 
    "Moose", 
    "Eastern Cottontail", 
    "Beaver", 
    "Raccoon", 
    "Snowshoe Hare"
]
#===========================================================
#===========================================================
