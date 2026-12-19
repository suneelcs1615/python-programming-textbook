"""
Lab Experiment 8: Create tuples to store student data and perform operations

AIM
To create tuples to store student (name, age, course) data and (a)
access elements using indexing and slicing, (b) demonstrate immutability
by attempting to modify a tuple, and (c) create and navigate nested
tuples.

ALGORITHM
  1. Start.
  2. Create a tuple with the student's name, age and course.
  3. Access elements with indexing and slicing.
  4. Try to modify an element and display the error produced.
  5. Create a nested tuple of several students and print it using loops.
  6. Stop.

VIVA QUESTIONS
  1. Why can a tuple be used as a dictionary key while a list cannot?
  2. How do you create a tuple with a single element?
  3. How can you "change" a tuple if you really need to?

Run:  python lab08_student_tuples.py
"""

# Tuple holding one student's data
student = ("Kavya", 19, "BCA")

# (a) Indexing and slicing
print("Name   :", student[0])
print("Age    :", student[1])
print("Course :", student[-1])
print("Slice [0:2] :", student[0:2])
print("Reversed    :", student[::-1])

# (b) Immutability
try:
    student[1] = 20
except TypeError as err:
    print("Cannot modify a tuple ->", err)

# (c) Nested tuples
class_list = (("Kavya", 19, "BCA"), ("Rahul", 20, "BSc"), ("Sneha", 18, "BCom"))
print("\nNested tuple:", class_list)
print("Second student:", class_list[1])
print("Name of third student:", class_list[2][0])
print("\nAll students:")
for name, age, course in class_list:
    print(f"{name:<8}{age:<5}{course}")
