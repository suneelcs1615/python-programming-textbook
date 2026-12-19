"""
Lab Experiment 10: Demonstrate variable length arguments

AIM
To write a program that demonstrates variable-length positional
(*args) and keyword (**kwargs) arguments.

ALGORITHM
  1. Start.
  2. Define find_average(*marks) that returns the average of any number of marks.
  3. Define show_details(**info) that prints any number of key-value details.
  4. Call both functions with different numbers of arguments.
  5. Stop.

VIVA QUESTIONS
  1. What type of object is args inside a function defined with *args?
  2. What is kwargs? What is its data type?
  3. In what order must parameters appear in a function header?

Run:  python lab10_variable_length_arguments.py
"""

def find_average(*marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)

def show_details(**info):
    for key, value in info.items():
        print(f"  {key.title():<10}: {value}")

print("Average of 3 marks :", find_average(80, 90, 70))
print("Average of 5 marks :", find_average(55, 65, 75, 85, 95))
print("Average of no marks:", find_average())

print("\nStudent 1 details:")
show_details(name="Asha", age=19, course="BCA")
print("Student 2 details:")
show_details(name="Ravi", city="Chennai")
