"""
Lesson 1 (AI/ML Track): List Comprehensions & Data Prep
-------------------------------------------------------
In AI/ML, you constantly clean, filter, and scale lists of numbers.
A list comprehension builds a new list in ONE clean line:

    [expression for item in iterable if condition]
"""

# 1. Scaling numbers (Normalization — used before feeding data to neural nets!)
raw_scores = [20, 45, 80, 100, 65]

# Old loop way:
# scaled = []
# for s in raw_scores:
#     scaled.append(s / 100)

# List comprehension way:
scaled_scores = [s / 100 for s in raw_scores]
print("Scaled (0 to 1):", scaled_scores)

# 2. Filtering data (Removing bad/missing values)
temps_c = [22, -999, 25, 19, -999, 30]
clean_temps = [t for t in temps_c if t != -999]
print("Clean temps:", clean_temps)

# 3. Transforming + filtering together (e.g., Celsius -> Fahrenheit for clean data)
temps_f = [round((t * 9 / 5) + 32, 1) for t in temps_c if t != -999]
print("Clean temps (F):", temps_f)

# 4. Working with a list of dicts (just like your DARK_SHADOW enemies!)
enemies = [
    {"name": "Goblin", "hp": 42},
    {"name": "Skeleton", "hp": 55},
    {"name": "Troll", "hp": 80},
]
strong_enemies = [e["name"] for e in enemies if e["hp"] >= 50]
print("Strong enemies (HP >= 50):", strong_enemies)

# 5. Amrish's exercises
dumb = [10, 25, 72.5, 181.25]
ahh = [z / 2.5 for z in dumb]
print("Amrish's exercise 1:", ahh)

dumb2 = [10, 25, 72.5, 181.25, 453.125]
ahh2 = [z / 2.5 for z in dumb2 if z != 181.25]
print("Amrish's exercise 2:", ahh2)

ahh3 = [z * 3.658492175642012543598657425324932 for z in dumb2]
print("Amrish's exercise 3:", ahh3)

ahh4 = [fy * 34567890.1234 for fy in dumb2]
print("Amrish's exercise 4:", ahh4)
