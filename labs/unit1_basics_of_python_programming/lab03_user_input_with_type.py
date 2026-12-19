"""
Lab Experiment 3: Accept user input and display each value with its type using type()

AIM
To accept the name, age, height and student status from the user and
display each value along with its data type.

ALGORITHM
  1. Start.
  2. Read the name as a string.
  3. Read the age and convert it to int.
  4. Read the height and convert it to float.
  5. Read the student status (yes/no) and convert it to a boolean.
  6. Display each value along with type() of the variable.
  7. Stop.

SAMPLE INPUT (type these values when asked):
  Meena
  19
  5.3
  yes

VIVA QUESTIONS
  1. What type does input() always return?
  2. How did we create a boolean value from the text typed by the user?
  3. What is the use of the type() function?

Run:  python lab03_user_input_with_type.py
"""

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in feet: "))
status = input("Are you a student (yes/no)? ").strip().lower()
is_student = (status == "yes")

print("\n--- Details entered ---")
print("Name       :", name, "->", type(name))
print("Age        :", age, "->", type(age))
print("Height     :", height, "->", type(height))
print("Is student :", is_student, "->", type(is_student))
