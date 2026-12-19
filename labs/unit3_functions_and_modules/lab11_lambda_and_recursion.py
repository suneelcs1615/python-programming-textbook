"""
Lab Experiment 11: Illustrate lambda and recursive functions

AIM
To write a program that illustrates lambda functions and recursive
functions.

ALGORITHM
  1. Start.
  2. Create lambda functions for the square, cube and maximum of two numbers.
  3. Use map() and filter() with lambda on a list.
  4. Define a recursive function for factorial and one for the sum of the first n natural numbers.
  5. Display the results. Stop.

VIVA QUESTIONS
  1. What is an anonymous function?
  2. What is the base case in recursion and why is it needed?
  3. How many expressions can a lambda function contain?

Run:  python lab11_lambda_and_recursion.py
"""

# ----- Lambda functions -----
square = lambda x: x ** 2
cube = lambda x: x ** 3
bigger = lambda a, b: a if a > b else b

print("Square of 7      :", square(7))
print("Cube of 3        :", cube(3))
print("Bigger of 12, 19 :", bigger(12, 19))

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
print("Squares (map)    :", list(map(square, numbers)))
print("Odd numbers      :", list(filter(lambda n: n % 2 == 1, numbers)))

# ----- Recursive functions -----
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def sum_natural(n):
    return 0 if n == 0 else n + sum_natural(n - 1)

print("Factorial of 6   :", factorial(6))
print("Sum of 1 to 10   :", sum_natural(10))
