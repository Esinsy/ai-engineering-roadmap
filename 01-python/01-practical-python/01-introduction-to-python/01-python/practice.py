# %% [markdown]
# # 1.1 Python — Practice
#
# Source: Practical Python Programming by David Beazley — https://github.com/dabeaz-course/practical-python (CC BY-SA 4.0)
# Notes: `../../_reference-repo/Notes/01_Introduction/01_Python.md`
#
# Exercises 1.1–1.3 are meant for the interactive `>>>` prompt. Do them there first
# (`python` in the terminal), then copy your final expression into the cells below
# so the `assert` checks can run.

# %% [markdown]
# ## Exercise 1.1: Using Python as a Calculator
# Task (after Beazley): Larry bought 75 shares at $235.14 each. Today the price is $711.25.
# 1. In the `>>>` prompt, compute his profit if he sells everything.
# 2. Using `_` (the last result), compute what's left after the broker takes a 20% cut.
#
# Then store the two results below as `profit` and `profit_after_fee`
# (in a script `_` does not exist — use the variable names instead).

# %%


# %%
assert profit == 35708.25
assert round(profit_after_fee, 2) == 28566.6
print("1.1 OK")

# %% [markdown]
# ## Exercise 1.2: Getting help
# Task (after Beazley): Use `help()` on `abs` and on `round`. Then try `help()` with no
# argument (type `quit` to leave). Try `help("for")` — why does `help(for)` fail?
# Find `abs()` on https://docs.python.org (Library Reference → Built-in Functions).
#
# Answer in the comments: what does `round()` take as its second argument, and what is
# `round(2.5)`? Then set `round_2_5` to the value Python gives you.

# %%


# %%
assert round_2_5 == round(2.5)
print("1.2 OK — was it what you expected?")

# %% [markdown]
# ## Exercise 1.3: Cutting and Pasting
# Task (after Beazley): In the `>>>` prompt, type (don't paste) these one at a time:
# `12 + 20`, then the multi-line `(3 + 4` / `+ 5 + 6)`, then a `for i in range(5): print(i)` loop.
# Notice the `...` continuation prompt and that you need an empty line to end the loop.
# Nothing to assert here — write in a comment what `...` means.

# %%


# %% [markdown]
# ## Exercise 1.4: Where is My Bus?
# Task (after Beazley): The original Chicago bus API is gone; the course's updated version
# needs a personal API key. Optional — read the code in the notes and make sure you can
# explain each line (`urllib.request.urlopen`, `parse`, `findall`). The extra exercise 3
# below gives you the same "download → parse → extract" idea without an API key.

# %%


# %% [markdown]
# ## Teacher's extra exercises

# %% [markdown]
# ### Extra 1: Portfolio P&L with commission
# A small portfolio (name, shares, buy price, current price):
#
# | name | shares | buy   | now   |
# |------|--------|-------|-------|
# | AA   | 100    | 32.20 | 39.48 |
# | IBM  | 50     | 91.10 | 106.28|
# | CAT  | 150    | 83.44 | 35.46 |
#
# Using only arithmetic and variables (no lists or loops yet), compute:
# - `total_cost`  — money paid for all positions
# - `total_value` — value today
# - `pnl`         — total_value - total_cost
# - `pnl_net`     — pnl after a 0.5% commission on the *sale* (commission is charged on total_value)
# - `pnl_pct`     — pnl_net as a percentage of total_cost, rounded to 2 decimals

# %%


# %%
assert round(total_cost, 2) == 20291.0
assert round(total_value, 2) == 14581.0
assert round(pnl, 2) == -5710.0
assert round(pnl_net, 2) == round(-5710.0 - 14581.0 * 0.005, 2)
assert pnl_pct == round(pnl_net / total_cost * 100, 2)
print("Extra 1 OK")

# %% [markdown]
# ### Extra 2: Floating point surprise
# Sales of three items: 0.1, 0.2 and 0.3 (thousand €).
# 1. Set `naive_check = (0.1 + 0.2 == 0.3)` and look at the value. Why?
# 2. Set `safe_check` to a comparison that answers "are they equal?" correctly.
#    Hint: the `math` module has a function for "close enough".
# 3. Set `exact_total` to the exact sum `0.1 + 0.2` using the `decimal` module
#    (it must equal `Decimal("0.3")`).

# %%


# %%
from decimal import Decimal
assert naive_check is False
assert safe_check is True
assert exact_total == Decimal("0.3")
print("Extra 2 OK")

# %% [markdown]
# ### Extra 3: Download → parse → extract (no API key)
# The same idea as the bus exercise, using a local XML string instead of a web request.
# Parse `xml_text` with `xml.etree.ElementTree` and build `arrivals`: a list of the
# integer minutes inside each `<prdctdn>` tag, in document order.
# (You may use a `for` loop and `.append()` — we will cover lists properly in 1.5.)

# %%
xml_text = """
<bustime-response>
  <prd><rt>22</rt><prdctdn>6</prdctdn></prd>
  <prd><rt>22</rt><prdctdn>18</prdctdn></prd>
  <prd><rt>22</rt><prdctdn>28</prdctdn></prd>
</bustime-response>
"""

# %%


# %%
assert arrivals == [6, 18, 28]
print("Extra 3 OK")
