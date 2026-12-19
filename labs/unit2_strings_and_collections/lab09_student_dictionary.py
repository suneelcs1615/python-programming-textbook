"""
Lab Experiment 9: Create a dictionary with student roll numbers as keys and names/marks as values

AIM
To create a dictionary using roll numbers as keys and name/marks as
values, then (a) access, add, update and delete key-value pairs, and (b)
iterate through keys, values and items.

ALGORITHM
  1. Start.
  2. Create a dictionary of three students.
  3. Access a value by key; add a new student; update marks; delete a student.
  4. Iterate through keys, values and items and print them.
  5. Stop.

VIVA QUESTIONS
  1. Can two entries in a dictionary have the same key? What happens?
  2. What is the difference between d[key] and d.get(key)?
  3. Why can a list not be used as a dictionary key?

Run:  python lab09_student_dictionary.py
"""

students = {
    101: {"name": "Asha", "marks": 88},
    102: {"name": "Ravi", "marks": 72},
    103: {"name": "Meena", "marks": 95},
}

# (a) Access, add, update, delete
print("Student 102:", students[102])
students[104] = {"name": "Kiran", "marks": 65}      # add
students[102]["marks"] = 80                         # update
del students[103]                                   # delete
print("After changes:", students)

# (b) Iteration
print("\nKeys:")
for roll in students.keys():
    print(roll, end=" ")

print("\n\nValues:")
for info in students.values():
    print(info)

print("\nItems:")
for roll, info in students.items():
    print(f"Roll {roll}: {info['name']} scored {info['marks']}")
