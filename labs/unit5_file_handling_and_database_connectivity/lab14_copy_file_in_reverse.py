"""
Lab Experiment 14: Copy the contents of one file into another in reverse order

AIM
To write a Python program that copies the contents of one file into
another file in reverse order.

ALGORITHM
  1. Start.
  2. Create the source file source.txt with a few lines of text.
  3. Open source.txt in read mode and read all lines with readlines().
  4. Reverse the list of lines.
  5. Open destination.txt in write mode and write the reversed lines (each line is also reversed character by character in the second part).
  6. Display both files. Stop.

VIVA QUESTIONS
  1. Why is the with statement preferred for working with files?
  2. What is the difference between readlines() and read()?
  3. Which file mode would you use to add data to the end of an existing file?

Run:  python lab14_copy_file_in_reverse.py
"""

# Step 1: create a source file
lines = ["Python is simple\n", "Files store data\n", "Programs read and write\n",
         "Last line without newline"]
with open("source.txt", "w") as f:
    f.writelines(lines)

# Step 2: copy the lines in reverse order
with open("source.txt", "r") as src:
    content = src.readlines()

if content and not content[-1].endswith("\n"):
    content[-1] += "\n"              # make sure the last line ends properly

with open("destination.txt", "w") as dest:
    dest.writelines(reversed(content))

# Step 3: copy the whole text with the characters reversed
with open("source.txt") as src:
    text = src.read()
with open("destination_chars.txt", "w") as dest:
    dest.write(text[::-1])

# Step 4: display the files
for name in ("source.txt", "destination.txt", "destination_chars.txt"):
    print("-----", name, "-----")
    with open(name) as f:
        print(f.read())
