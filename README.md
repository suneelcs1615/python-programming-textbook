# Programming with Python: Companion Repository

Slides and laboratory programs for the undergraduate textbook **Programming with Python**.
Everything here follows the five-unit syllabus of the book, so you can read a chapter, open
the matching slides, and run the lab program straight away.

> Repository: https://github.com/suneelcs1615/python-programming-textbook

## What is inside

| Folder | Contents |
|---|---|
| `slides/` | One PowerPoint deck for each of the five units |
| `labs/` | All 15 laboratory experiments, grouped unit-wise, each with a sample output file |
| `README.md` | This guide |
| `LICENSE` | Licence notice (CC BY-NC-SA 4.0) |

### Unit-wise slides

| Unit | Title | File |
|---|---|---|
| Unit 1 | Basics of Python Programming | `slides/Unit1_Basics_of_Python_Programming.pptx` |
| Unit 2 | Strings and Collections | `slides/Unit2_Strings_and_Collections.pptx` |
| Unit 3 | Functions and Modules | `slides/Unit3_Functions_and_Modules.pptx` |
| Unit 4 | Exception Handling | `slides/Unit4_Exception_Handling.pptx` |
| Unit 5 | File Handling and Database Connectivity | `slides/Unit5_File_Handling_and_Database_Connectivity.pptx` |

### Laboratory experiments

| Exp. | Title | Unit | File |
|---|---|---|---|
| 1 | Display a welcome message using print() | Unit 1 | `labs/unit1_basics_of_python_programming/lab01_welcome_message.py` |
| 2 | Declare and use identifiers belonging to strings, integers, floats and booleans | Unit 1 | `labs/unit1_basics_of_python_programming/lab02_identifiers_and_data_types.py` |
| 3 | Accept user input and display each value with its type using type() | Unit 1 | `labs/unit1_basics_of_python_programming/lab03_user_input_with_type.py` |
| 4 | Perform operations like .upper(), .find(), .replace() on strings | Unit 2 | `labs/unit2_strings_and_collections/lab04_string_methods.py` |
| 5 | Reverse a string, count vowels and words | Unit 2 | `labs/unit2_strings_and_collections/lab05_reverse_vowels_words.py` |
| 6 | Slicing, sorting and list comprehension | Unit 2 | `labs/unit2_strings_and_collections/lab06_slicing_sorting_comprehension.py` |
| 7 | Apply list methods append(), extend(), insert(), remove(), pop(), sort() | Unit 2 | `labs/unit2_strings_and_collections/lab07_list_methods.py` |
| 8 | Create tuples to store student data and perform operations | Unit 2 | `labs/unit2_strings_and_collections/lab08_student_tuples.py` |
| 9 | Create a dictionary with student roll numbers as keys and names/marks as values | Unit 2 | `labs/unit2_strings_and_collections/lab09_student_dictionary.py` |
| 10 | Demonstrate variable length arguments | Unit 3 | `labs/unit3_functions_and_modules/lab10_variable_length_arguments.py` |
| 11 | Illustrate lambda and recursive functions | Unit 3 | `labs/unit3_functions_and_modules/lab11_lambda_and_recursion.py` |
| 12 | Demonstrate globals(), locals() and reload() functions | Unit 3 | `labs/unit3_functions_and_modules/lab12_globals_locals_reload.py` |
| 13 | Demonstrate exception handling and assertions | Unit 4 | `labs/unit4_exception_handling/lab13_exceptions_and_assertions.py` |
| 14 | Copy the contents of one file into another in reverse order | Unit 5 | `labs/unit5_file_handling_and_database_connectivity/lab14_copy_file_in_reverse.py` |
| 15 | Connect to a database and retrieve information using SQL commands | Unit 5 | `labs/unit5_file_handling_and_database_connectivity/lab15_database_connectivity.py` |

Each lab file starts with a docstring that gives the **aim**, **algorithm**, **sample input** (where the program
asks for input) and **viva questions**, followed by the program. The folder `sample_output/` next to each
program shows the exact output the program produced when it was tested.

## Requirements

* Python 3.8 or later (tested with Python 3.12). Download it from <https://www.python.org>.
* No extra packages are needed. Experiment 15 uses `sqlite3`, which ships with Python.

## How to run a lab program

1. Download the repository (green **Code** button, then **Download ZIP**) or clone it:

   ```
   git clone https://github.com/suneelcs1615/python-programming-textbook.git
   ```

2. Open a terminal in the experiment's folder, for example:

   ```
   cd python-programming-textbook/labs/unit1_basics_of_python_programming
   ```

3. Run the program:

   ```
   python lab01_welcome_message.py
   ```

   (On some Linux or macOS systems use `python3` instead of `python`.)

4. For programs that ask for input, type the sample values shown at the top of the file, or your own.

> **Note**
>
> Experiments 12, 14 and 15 create small files (`config.py`, `source.txt`, `college.db` and so on) in the
folder where you run them. Run them inside a scratch folder if you want to keep your folders tidy.

## Suggested way to study

1. Read the chapter in the textbook and watch the unit slides.
2. Run the lab program and compare your output with `sample_output/`.
3. Change values, break things on purpose, and fix them. That is the fastest way to learn.
4. Answer the viva questions in the file header without looking at the book.

## Contributing

Found a typo or have a better example? Open an issue or send a pull request.

## Licence

The slides, lab programs and all files in this repository are licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Licence (CC BY-NC-SA 4.0)**, the same licence as the textbook. You may share and adapt them for non-commercial purposes with credit to the author, and adaptations must use the same licence. See `LICENSE` or <https://creativecommons.org/licenses/by-nc-sa/4.0/>. For commercial use, contact the author at suneelcs@gcrjy.ac.in.
