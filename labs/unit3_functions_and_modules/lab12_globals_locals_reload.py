"""
Lab Experiment 12: Demonstrate globals(), locals() and reload() functions

AIM
To write a program that demonstrates the working of the globals(),
locals() and reload() functions.

ALGORITHM
  1. Start.
  2. Create global variables and a function with local variables. Print locals() inside and globals() entries outside.
  3. Create a module file config.py containing a message.
  4. Import the module and print the message.
  5. Change the module file while the program is running, then call reload() to read the new version.
  6. Stop.

VIVA QUESTIONS
  1. What is the difference between globals() and locals()?
  2. Why does a second import not pick up the changes made to a module file?
  3. In which module is reload() available in Python 3?

Run:  python lab12_globals_locals_reload.py
"""

import importlib, sys
sys.dont_write_bytecode = True

# ---- Part 1: globals() and locals() ----
college = "ABC College"
year = 2024

def show_scopes(x, y):
    total = x + y
    print("Local names and values:", locals())
    print("Is 'college' a local name?", "college" in locals())
    print("Is 'college' a global name?", "college" in globals())

show_scopes(10, 20)
user_globals = {k: v for k, v in globals().items() if k in ("college", "year")}
print("Selected globals:", user_globals)

# ---- Part 2: reload() ----
with open("config.py", "w") as f:
    f.write('MESSAGE = "Version 1: Welcome"\n')

import config
print("\nFirst import :", config.MESSAGE)

with open("config.py", "w") as f:             # edit the module file
    f.write('MESSAGE = "Version 2: Welcome back, updated message!"\n')

importlib.invalidate_caches()
print("Before reload:", config.MESSAGE)       # old value still in memory
importlib.reload(config)
print("After reload :", config.MESSAGE)       # new value
