"""
Lab Experiment 4: Perform operations like .upper(), .find(), .replace() on strings

AIM
To perform string operations using the methods upper(), find() and
replace() (and a few related methods).

ALGORITHM
  1. Start.
  2. Read a sentence from the user.
  3. Display the sentence in upper case and lower case.
  4. Ask for a word to find and display its first position using find().
  5. Ask for an old word and a new word and display the result of replace().
  6. Stop.

SAMPLE INPUT (type these values when asked):
  Python makes programming simple
  simple
  simple
  easy

VIVA QUESTIONS
  1. What does find() return when the substring is absent?
  2. What is the difference between find() and index()?
  3. Why does s.upper() not change s?

Run:  python lab04_string_methods.py
"""

text = input("Enter a sentence: ")
print("Upper case :", text.upper())
print("Lower case :", text.lower())
print("Title case :", text.title())

word = input("Word to find: ")
pos = text.find(word)
if pos == -1:
    print(word, "not found")
else:
    print("'" + word + "' found at index", pos)

old = input("Word to replace: ")
new = input("New word: ")
print("After replace:", text.replace(old, new))
