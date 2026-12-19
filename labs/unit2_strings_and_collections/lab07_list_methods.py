"""
Lab Experiment 7: Apply list methods append(), extend(), insert(), remove(), pop(), sort()

AIM
To apply the list methods append(), extend(), insert(),
remove(), pop() and sort() on a list.

ALGORITHM
  1. Start.
  2. Create a list of subjects.
  3. Apply each method one by one and print the list after every step.
  4. Stop.

VIVA QUESTIONS
  1. What is the difference between remove() and pop()?
  2. What happens if you call remove() with a value that is not in the list?
  3. How does insert(0, x) differ from append(x)?

Run:  python lab07_list_methods.py
"""

subjects = ["Maths", "Physics"]
print("Initial list      :", subjects)

subjects.append("Chemistry")
print("After append      :", subjects)

subjects.extend(["Biology", "English"])
print("After extend      :", subjects)

subjects.insert(1, "Computer Science")
print("After insert at 1 :", subjects)

subjects.remove("Physics")
print("After remove      :", subjects)

removed = subjects.pop()
print("Popped item       :", removed)
print("After pop         :", subjects)

subjects.sort()
print("After sort        :", subjects)
