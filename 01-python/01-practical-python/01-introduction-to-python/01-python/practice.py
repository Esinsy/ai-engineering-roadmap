# %% [markdown]
# # 1.1 Python — Practice
#
# Source: Practical Python Programming by David Beazley — https://github.com/dabeaz-course/practical-python (CC BY-SA 4.0).
# Exercises 1.1–1.4 below are restated from Notes/01_Introduction/01_Python.md.
# Lesson text (Turkish, local only): `lesson.tr.md` — read it first.
#
# Where things go in this lesson:
# - [Terminal — Python REPL `>>>`]: open the terminal (Terminal → New Terminal), run
#   `source .venv/bin/activate`, then `python`. You get the `>>>` prompt. Leave with `exit()`.
# - [practice.py — code cell]: the empty cell under each task. Click **Run Cell** above it,
#   then **Run Cell** on the test cell below it.

# %% [markdown]
# ## Exercises (from the book)

# %% [markdown]
# ### Exercise 1.1: Using Python as a calculator
# Lucky Larry bought 75 shares of Google at $235.14 per share. Today the price is $711.25.
# 1. [Terminal — Python REPL `>>>`] Use Python as a calculator to find Larry's profit if he sells all shares.
# 2. [Terminal — Python REPL `>>>`] Use `_` (the result of the last calculation) to find what is left
#    after his broker takes 20% of the profit.
# 3. [practice.py — code cell] Store both results in variables `profit` and `profit_after_fee`.
#    (`_` only exists in the REPL, so here use the variable names.)

# %%
profit = (711.25-235.14)*75
print(profit)
profit_after_fee = profit * 0.80
profit_after_fee

# %%
assert round(profit, 2) == 35708.25
assert round(profit_after_fee, 2) == 28566.6
print("Exercise 1.1 passed ✓")

# %% [markdown]
# ### Exercise 1.2: Getting help
# 1. [Terminal — Python REPL `>>>`] Run `help(abs)`, then `help(round)`. Press `q` to leave a help page.
# 2. [Terminal — Python REPL `>>>`] Type `help()` alone to enter the interactive help browser; type `quit` to leave.
# 3. [Terminal — Python REPL `>>>`] Try `help(for)` (you get a SyntaxError), then `help("for")`.
# 4. Browser: on https://docs.python.org find the documentation for `abs()`
#    (Library Reference → Built-in Functions).
# 5. [practice.py — code cell] As a comment, write what the second argument of `round()` does.
#    Guess the result of `round(2.5)`, check it in the REPL, and store Python's answer in `round_2_5`.

# %%
round_2_5 = round(2.5) #round 2 decimal point

round(3.5)
round(4.5)
# %%
assert round_2_5 == round(2.5)
print("Exercise 1.2 passed ✓ — was your guess right?")

# %% [markdown]
# ### Exercise 1.3: Cutting and pasting
# The book wants you to *type* examples yourself; this exercise shows how to paste when you must.
#
# [Terminal — Python REPL `>>>`] Enter these three statements, one at a time.
# Copy or type **only the code after `>>>`** — never the `>>>` or `...` prompts and never the output lines.
#
# ```
# >>> 12 + 20                 ← type: 12 + 20        then Enter → you see 32
# >>> (3 + 4                  ← type: (3 + 4         then Enter → Python shows ...
#          + 5 + 6)           ← type: + 5 + 6)       then Enter → you see 18
# >>> for i in range(5):      ← type: for i in range(5):   then Enter → Python shows ...
#         print(i)            ← type 4 spaces, then print(i), then Enter
#                             ← press Enter on the empty line → the loop runs and prints 0 1 2 3 4
# ```
#
# Note: the basic REPL accepts one statement at a time; paste them one by one.
#
# [practice.py — code cell] As comments, answer: what does the `...` prompt mean, and why does the
# `for` loop need an empty line before it runs? # .... is indented line

# %%


# %% [markdown]
# ### Exercise 1.4: Where is my bus? (optional)
# The book's original example downloads live bus times from the Chicago Transit Authority, parses
# the XML and prints the minutes until the next bus. That API is gone; the replacement needs an
# API key (https://www.transitchicago.com/developers/bustracker/), so this exercise is optional.
#
# ```python
# import urllib.request
# u = urllib.request.urlopen('http://www.ctabustracker.com/bustime/api/v2/getpredictions?key=ADD_YOUR_API_KEY_HERE&rt=22&stpid=14791')
# from xml.etree.ElementTree import parse
# doc = parse(u)
# print("Arrival time in minutes:")
# for pt in doc.findall('.//prdctdn'):
#     print(pt.text)
# ```
#
# [practice.py — code cell] Without running it, explain each line as a comment: what does `urlopen`
# return, what does `parse` do, what does `findall('.//prdctdn')` look for?
# Extra exercise 3 lets you try the same idea without an API key.

# u = urllib.request.urlopen(url) -> connects to the URL and returns a file-like object (HTTPResponse);
#     we can read the server's answer from u like reading a file
#     u is like an open file-like object that we can read the response from
# u = urllib.request.urlopen(...) -> url
# doc = parse(u) -> reads the XML text from u and builds a tree of elements (an ElementTree)
# print(...) -> prints a header line before the results
# "Arrival time in minutes"
# doc.findall('.//prdctdn') -> returns a list of ALL <prdctdn> elements, at any depth in the tree
#     ('.//' means "search everywhere below here"); the for loop takes them one by one as pt
# %%

# %% [markdown]
# ## Extra exercises

# %% [markdown]
# ### Extra 1: Portfolio profit and loss with commission
# A small portfolio (name, shares, buy price, current price):
#
# | name | shares | buy   | now    |
# |------|--------|-------|--------|
# | AA   | 100    | 32.20 | 39.48  |
# | IBM  | 50     | 91.10 | 106.28 |
# | CAT  | 150    | 83.44 | 35.46  |
#
# [practice.py — code cell] Using only arithmetic and variables (no lists or loops yet), compute:
# - `total_cost`  — money paid for all positions
# - `total_value` — value today
# - `pnl`         — `total_value - total_cost`
# - `pnl_net`     — `pnl` after a 0.5% sales commission taken on `total_value`
# - `pnl_pct`     — `pnl_net` as a percentage of `total_cost`, rounded to 2 decimals

# %%
aa_cost = 100 * 32.20
ibm_cost = 50 * 91.10
cat_cost = 150 * 83.44
total_cost = aa_cost + ibm_cost + cat_cost
print(total_cost)

aa_value = 100 * 39.48
ibm_value = 50 * 106.28
cat_value = 150 * 35.46
total_value = aa_value + ibm_value + cat_value
print(total_value)

pnl = total_value - total_cost
print(pnl)
pnl_net = pnl - total_value * 0.005
print(pnl_net)
pnl_pct = round(pnl_net / total_cost * 100, 2)
print(pnl_pct)
# %%
assert round(total_cost, 2) == 20291.0
assert round(total_value, 2) == 14581.0
assert round(pnl, 2) == -5710.0
assert round(pnl_net, 2) == round(-5710.0 - 14581.0 * 0.005, 2)
assert pnl_pct == round(pnl_net / total_cost * 100, 2)
print("Extra 1 passed ✓")

# %% [markdown]
# ### Extra 2: The float surprise
# Sales of three products: 0.1, 0.2 and 0.3 (thousand €).
# 1. Set `naive_check = (0.1 + 0.2 == 0.3)` and look at its value. Why?
# 2. Set `safe_check` to a comparison that correctly answers "are these equal?".
#    Hint: the `math` module has a function for "close enough" (`help(math)` or `dir(math)`).
# 3. Set `exact_total` to the exact sum of 0.1 and 0.2 using the `decimal` module
#    (it should equal `Decimal("0.3")`).

# %%
from decimal import Decimal

# %%
from decimal import Decimal

assert naive_check is False
assert safe_check is True
assert exact_total == Decimal("0.3")
print("Extra 2 passed ✓")

# %% [markdown]
# ### Extra 3: Download → parse → extract (no API key)
# Same idea as the bus exercise, but with a local XML string instead of a web request.
# [practice.py — code cell] Parse `xml_text` with `xml.etree.ElementTree` and build a list
# `arrivals` with the minutes inside each `<prdctdn>` tag, as **integers**, in document order.
# You may use a `for` loop and `.append()` (lists come in 1.5).
# Hint: `parse` expects a file; the same module has a function that parses a string.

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
print("Extra 3 passed ✓")

# %% [markdown]
# ## Application
# ### Portfolio cost by hand in the REPL
# `Work/Data/portfolio.csv` is the course's main dataset.
# 1. [Terminal — shell `%`] Look inside it: `cat 01-python/01-practical-python/Work/Data/portfolio.csv`
# 2. [Terminal — Python REPL `>>>`] Start with the first row's cost (`100 * 32.20`). For every next row type
#    `_ + shares * price` to keep a running total — a real use of `_`.
# 3. [practice.py — code cell] Store:
#    - `total_cost` — the total cost
#    - `total_shares` — the total number of shares
#    - `avg_cost` — `total_cost / total_shares`, rounded to 2 decimals
#    - `msft_cost` — MSFT appears twice; the total cost of both MSFT rows
#    - `version` — this environment's Python version from the `sys` module
#      (hint: `help(sys)` or `dir(sys)`; look for `version_info`)
#
# Expected: total cost 44671.15, average 59.96, MSFT 13501.0. Remember 44671.15 —
# in 1.6 and 1.7 you will get the same number by reading the file with code.

# %%


# %%
import sys

assert round(total_cost, 2) == 44671.15
assert total_shares == 745
assert avg_cost == 59.96
assert round(msft_cost, 2) == 13501.0
assert version == sys.version_info and version >= (3, 6)
print("Application passed ✓")

# %% [markdown]
# ## Questions
# Answer in English in the cell under each question (start each line with `#`), then type `check` in Claude Code.

# %% [markdown]
# **1.** What does it mean that Python is an "interpreted" language? What happens to your code
# between typing `python file.py` and it running on the machine?

# %% [markdown]
# My answer:
#

# %% [markdown]
# **2.** What does `_` do in the REPL, and why doesn't it work when the same code runs from a `.py` file?

# %% [markdown]
# My answer:
#

# %% [markdown]
# **3.** Why does `help(for)` fail while `help("for")` and `help(abs)` work? What is the difference?

# %% [markdown]
# My answer:
#

# %% [markdown]
# **4.** Why doesn't `(711.25 - 235.14) * 75 * 0.80` give exactly `28566.6`? How could this cause a
# problem in a sales report?

# %% [markdown]
# My answer:
#

# %% [markdown]
# **5.** How can you make sure that typing `python` in the terminal opens this project's `.venv` Python?

# %% [markdown]
# My answer:
#
