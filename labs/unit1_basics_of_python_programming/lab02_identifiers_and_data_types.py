"""
Lab Experiment 2: Declare and use identifiers belonging to strings, integers, floats and booleans

AIM
To declare variables of type string, integer, float and boolean and use
them in a program.

ALGORITHM
  1. Start.
  2. Declare a string variable course, an integer variable students, a float variable fee and a boolean variable is_open.
  3. Perform a simple calculation using the integer and the float.
  4. Display all values.
  5. Stop.

VIVA QUESTIONS
  1. Is it necessary to declare the type of a variable in Python?
  2. Why is 1student not a valid identifier?
  3. What is the type of the value True?

Run:  python lab02_identifiers_and_data_types.py
"""

# String, integer, float and boolean identifiers
course = "Python Programming"
students = 60
fee = 1250.50
is_open = True

total_fee = students * fee

print("Course name      :", course)
print("Number of students:", students)
print("Fee per student  :", fee)
print("Admissions open  :", is_open)
print("Total fee collected:", total_fee)
