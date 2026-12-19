"""
Lab Experiment 6: Slicing, sorting and list comprehension

AIM
To write a program that demonstrates list slicing, sorting and list
comprehension.

ALGORITHM
  1. Start.
  2. Create a list of numbers.
  3. Show different slices of the list.
  4. Sort the list in ascending and descending order.
  5. Use list comprehensions to create a list of squares and a list of even numbers.
  6. Stop.

VIVA QUESTIONS
  1. What is the difference between sort() and sorted()?
  2. What does data[::-1] do?
  3. Write a list comprehension for the cubes of the numbers 1 to 5.

Run:  python lab06_slicing_sorting_comprehension.py
"""

data = [45, 12, 78, 34, 90, 23, 67, 5]
print("Original list      :", data)

# Slicing
print("First three items  :", data[:3])
print("Last three items   :", data[-3:])
print("Middle part [2:6]  :", data[2:6])
print("Alternate items    :", data[::2])
print("Reversed           :", data[::-1])

# Sorting
print("Ascending order    :", sorted(data))
print("Descending order   :", sorted(data, reverse=True))

# List comprehension
squares = [n ** 2 for n in data]
evens = [n for n in data if n % 2 == 0]
print("Squares            :", squares)
print("Even numbers       :", evens)
