# %% [markdown]
# # Conditional Statements in Python (if/elif/else) — Exercises
#
# Write the lesson's exercises and your own-data practice here. Don't let Claude write the solution; ask it to review yours.

# %% [markdown]
# ## Lesson exercises

# %%
grade = 30

# %%
if grade >= 50:
    print("You fixed")
print("Grading done!")

# %%
if grade < 50:
    print("You failed :( ")
print("Grading done!")

# %%
"""The starter code defines a variable number. Your job is to print whether it’s positive, negative, or zero using if, elif, and else.

For the starter value of -5, the program should print:

negative
Requirements
If number is greater than zero, print positive
If number is less than zero, print negative
If number is exactly zero, print zero

"""
#%%
number = -5

if number > 0:
    print("positive")
elif number < 0:
    print("negative")
elif number == 0:
    print("zero")