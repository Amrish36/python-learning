"""
Lesson 1: Python Basics — Variables, Types, and Printing
Run this file with: python lesson_01_basics.py
"""

# 1. Variables & basic data types
name = "Amrish"         # str (text)
age = 16                # int (whole number)
height_m = 1.72         # float (decimal number)
learning_python = True  # bool (True or False)

# 2. Printing with f-strings (formatted strings)
print(f"Hello, {name}!")
print(f"Learning Python: {learning_python}")

# 3. Simple math
lessons_done = 1
total_lessons = 10
percent = (lessons_done / total_lessons) * 100
print(f"Progress: {lessons_done}/{total_lessons} ({percent:.0f}%)")

# --- YOUR TURN (Try editing below!) ---
# Challenge:
# 1. Create a variable `favorite_hobby` with your hobby as text.
# 2. Create a variable `hours_per_week` with a number.
# 3. Print a sentence using an f-string with both variables.
