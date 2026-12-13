# ============================================================
#  BioSkillz CodeStart - Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Hafsa Fatima
#  GitHub username : HafsaFatima022
#  Date            : 13-12-26
#
#  Rename to: yourname_task_07.py before uploading.
#  Keep students.csv in the SAME folder as this file.
# ============================================================

import numpy as np
import pandas as pd

# ############################################################
#  PART A: SESSION EXERCISES
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1) print(np.array([1, 2, 3]) * 2)
#    My prediction: [2 4 6]  (NumPy multiplies every element)
#
# 2) print([1, 2, 3] * 2)
#    My prediction: [1, 2, 3, 1, 2, 3]  (a plain list repeats)
#
# 3) a = np.array([4, 8, 6]); print(a.mean())
#    My prediction: 6.0
#
# 4) a = np.array([5, 12, 8]); print(a[a > 6])
#    My prediction: [12  8]
#
# 5) df = pd.read_csv("students.csv"); print(df.shape)
#    My prediction: (6, 5)  (6 rows, 5 columns)
#
# 6) print(df["python"].max())
#    My prediction: 95  (Sara's mark)

print("--- Exercise 1 (check) ---")
# 1)
print(np.array([1, 2, 3]) * 2)
# 2)
print([1, 2, 3] * 2)
# 3)
a = np.array([4, 8, 6])
print(a.mean())
# 4)
a = np.array([5, 12, 8])
print(a[a > 6])
# 5)
df = pd.read_csv("students.csv")
print(df.shape)
# 6)
print(df["python"].max())

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head)
#
#     print(df["Python"].mean())
#
#     top = df[df["python"] >= 80 and df["group"] == "B"]
#     ranked = df.sort_values("python", ascending=false)
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.


print("\n--- Exercise 2 (fixed) ---")
df = pd.read_csv("students.csv")
print(df.head())  # Bug 1: df.head needs () - without it, it prints the method, no error

print(df["python"].mean())  # Bug 2: column name is lowercase "python", not "Python"

# Bug 3: "and" does not work on columns; use & with brackets around each condition
top = df[(df["python"] >= 80) & (df["group"] == "B")]
# Bug 4: it is False (capital F), not false
ranked = df.sort_values("python", ascending=False)
print(top)
print(ranked)

# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# Write your code below:

print("\n--- Exercise 3 ---")
df = pd.read_csv("students.csv")

# 1. Average attendance, 2 decimals
print("Average attendance:", round(df["attendance"].mean(), 2))

# 2. Students with attendance below 80
print(df[df["attendance"] < 80][["name", "attendance"]])

# 3. New column "passed"
df["passed"] = df["python"] >= 50

# 4. Save everything
df.to_csv("results.csv", index=False)
print("Saved results.csv")

# Bonus: average attendance of each group
print(df.groupby("group")["attendance"].mean())


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Write your code below:

marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])

print("Mean:", marks.mean(), " Max:", marks.max(), " Min:", marks.min())
print("Above mean:", marks[marks > marks.mean()])
print("80 or more:", (marks >= 80).sum())
print("With bonus:", marks + 5)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1) print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#    My prediction: [11 22 33]  (added element by element)
#
# 2) a = np.array([4, 7, 9, 2]); print(a[a % 2 == 0])
#    My prediction: [4 2]  (only the even numbers)
#
# 3) print(np.arange(1, 6))
#    My prediction: [1 2 3 4 5]  (stop value 6 is not included)
#
# 4) df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]}); print(df.shape)
#    My prediction: (3, 2)
#
# 5) print(df["y"].sum())
#    My prediction: 15
#
# 6) print(len(df[df["x"] > 1]))
#    My prediction: 2  (x = 2 and x = 3)

print("\n--- Task 2 (check) ---")
# 1)
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
# 2)
a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])
# 3)
print(np.arange(1, 6))
# 4)
small = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(small.shape)
# 5)
print(small["y"].sum())
# 6)
print(len(small[small["x"] > 1]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape())
#
#     avg = df["python"].mean
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60]
#     good.to_csv("good.csv", index=false)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

print("\n--- Task 3 (fixed) ---")
df = pd.read_csv("students.csv")
print(df.shape)  # Bug 1: shape is an attribute, not a function - no ()

avg = df["python"].mean()  # Bug 2: mean needs () to actually run
print("Average:", avg)

# Bug 3: & is evaluated before > and <, so each condition needs its own brackets
good = df[(df["attendance"] > 80) & (df["python"] > 60)]
good.to_csv("good.csv", index=False)  # Bug 4: False needs a capital F


# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Write your code below:

print("\n--- Task 4 ---")
df = pd.read_csv("students.csv")

# get_grade() from Task 06 (re-written here so this file runs on its own;
# replace with your own version if it was different)
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# 1. Rows and columns, first 3 rows
print(df.shape)
print(df.head(3))

# 2. Topper in python
topper = df.loc[df["python"].idxmax()]
print("Topper:", topper["name"], topper["python"])

# 3. Averages of python and biology
print("Python average:", df["python"].mean())
print("Biology average:", df["biology"].mean())

# 4. Missing values in each column
print(df.isnull().sum())

# 5. Average python mark of each group
print(df.groupby("group")["python"].mean())

# 6. Grade column using apply
df["grade"] = df["python"].apply(get_grade)

# 7. Sort by python (highest first) and save to Excel
df = df.sort_values("python", ascending=False)
df.to_excel("class_report.xlsx", index=False)
print("Saved class_report.xlsx")


# ------------------------------------------------------------
# Task 5: Your field (lab readings)
# ------------------------------------------------------------
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Write your code below:
print("\n--- Task 5 ---")
lab = pd.DataFrame({
    "sample": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"],
    "site": ["River", "River", "Lake", "Lake", "Well", "Well", "River", "Lake"],
    "temperature": [22.5, 23.1, 19.8, 20.4, 17.2, 16.9, 24.0, 20.1],
    "pH": [7.2, 7.4, 6.8, 6.9, 7.8, 7.6, 7.1, 6.7],
})

# Step 1: first rows and summary statistics (count, mean, min, max...)
print(lab.head())
print(lab.describe())

# Step 2: filter with one condition - samples that are acidic (pH below 7)
print(lab[lab["pH"] < 7])

# Step 3: sort by temperature, warmest first
sorted_lab = lab.sort_values("temperature", ascending=False)
print(sorted_lab)

# Step 4: groupby - average temperature and pH for each site
site_avg = lab.groupby("site")[["temperature", "pH"]].mean()
print(site_avg)

# Step 5: save the grouped result to a CSV file
site_avg.to_csv("lab_site_averages.csv")
print("Saved lab_site_averages.csv")
