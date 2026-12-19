"""
Lab Experiment 1: Display a welcome message using print()

AIM
To write a Python program that displays a welcome message on the screen
using the print() function.

ALGORITHM
  1. Start.
  2. Use print() to display a heading line.
  3. Use print() to display a welcome message.
  4. Use print() with two values separated by a comma to see how Python joins them with a space.
  5. Stop.

VIVA QUESTIONS
  1. What does the print() function do?
  2. What is the purpose of the end argument of print()?
  3. What does "=" * 40 produce?

Run:  python lab01_welcome_message.py
"""

print("=" * 40)
print("   WELCOME TO PYTHON PROGRAMMING LAB")
print("=" * 40)
print("Hello, Student!")
print("Today we begin", "our first", "experiment.")
print("Python version is easy.", end=" ")
print("This line continues on the same row.")
