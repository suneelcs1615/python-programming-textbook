"""
Lab Experiment 5: Reverse a string, count vowels and words

AIM
To write a program that reverses a string, counts the vowels in it and
counts the number of words.

ALGORITHM
  1. Start.
  2. Read a string.
  3. Reverse it using slicing [::-1].
  4. Loop through the characters; increase a counter for every vowel (a, e, i, o, u in either case).
  5. Use split() to get the words and use len() to count them.
  6. Display all three results. Stop.

SAMPLE INPUT (type these values when asked):
  Programming in Python is fun

VIVA QUESTIONS
  1. How does the slice [::-1] reverse a string?
  2. Why does split() with no argument handle multiple spaces well?
  3. How would you count only the consonants?

Run:  python lab05_reverse_vowels_words.py
"""

text = input("Enter a string: ")

# 1. Reverse
reversed_text = text[::-1]

# 2. Count vowels
vowels = "aeiouAEIOU"
count = 0
for ch in text:
    if ch in vowels:
        count += 1

# 3. Count words
words = text.split()

print("Reversed string :", reversed_text)
print("Number of vowels:", count)
print("Number of words :", len(words))
