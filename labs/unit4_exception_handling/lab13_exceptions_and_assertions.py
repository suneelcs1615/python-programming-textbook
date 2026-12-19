"""
Lab Experiment 13: Demonstrate exception handling and assertions

AIM
To write a Python program that demonstrates exception handling (try,
except, else, finally, raise) and assertions.

ALGORITHM
  1. Start.
  2. Define a function divide_text(a, b) that converts two texts to numbers and divides them. Use try, multiple except blocks, else and finally.
  3. Test the function with valid input, division by zero and invalid text.
  4. Define a function that raises an exception for a negative number, and handle it.
  5. Use assert to test a function and handle the AssertionError.
  6. Stop.

VIVA QUESTIONS
  1. When does the else block of a try statement execute?
  2. Is the finally block executed when an exception is not raised?
  3. What is the difference between raise and assert?

Run:  python lab13_exceptions_and_assertions.py
"""

def divide_text(a, b):
    try:
        x, y = float(a), float(b)
        result = x / y
    except ValueError:
        print("  ValueError: please enter numbers only")
    except ZeroDivisionError:
        print("  ZeroDivisionError: divisor cannot be zero")
    else:
        print("  Result =", result)
    finally:
        print("  [finally] attempt completed")

print("Case 1: valid input")
divide_text("20", "4")
print("Case 2: division by zero")
divide_text("8", "0")
print("Case 3: invalid text")
divide_text("abc", "3")

def check_positive(n):
    if n < 0:
        raise ValueError("negative numbers are not allowed")
    return n

print("\nUsing raise:")
for value in (5, -2):
    try:
        print("  accepted", check_positive(value))
    except ValueError as e:
        print("  rejected", value, "->", e)

def percentage(marks, total):
    assert total > 0, "total marks must be positive"
    assert 0 <= marks <= total, "marks must lie between 0 and total"
    return marks * 100 / total

print("\nUsing assert:")
print("  ", percentage(45, 50))
try:
    percentage(60, 50)
except AssertionError as e:
    print("  AssertionError:", e)
