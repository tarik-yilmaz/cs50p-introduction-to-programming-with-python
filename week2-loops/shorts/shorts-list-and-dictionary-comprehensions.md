# CS50P Short: List and Dictionary Comprehensions
- - -

In Python, a **comprehension** is a quick way to build a **new list** or **new dictionary** from data you already have.

This short uses a text-analysis example: John F. Kennedy’s inauguration address in a file called `address.txt`.

## Scenario: `comprehensions.py` (counting words)
- - -

- A helper function `get_words(...)` returns a **list of words** from `address.txt`.
- The goal is to build a dictionary named `counts` such that:

  - **key** = a word (e.g., `"the"`)
  - **value** = how many times that word appears

- The results are saved to a CSV file (e.g., `counts.csv`), showing something like:

  - `the` appears many times
  - `of`, `and`, etc.

## Bug: Case sensitivity
- - -

Without normalization, `"The"` and `"the"` are treated as different words.

Fix idea: convert all words to **lowercase** before counting.

## List Comprehensions
- - -

A **list comprehension** builds a new list from an existing iterable (like a list).

### 1) Transform a list (lowercase every word)

Goal: take `words` and create a new list where every word is lowercased.

This reads like English:

- “Give me `word.lower()` for each `word` in `words`.”

### 2) Filter a list (only keep some elements)

You can add an `if` at the end to filter.

Example idea from the short:

- keep only words where `len(word) > 4`

This reads like:

- “Give me `word.lower()` for each `word` in `words`, **if** its length is greater than 4.”

## Dictionary Comprehensions
- - -

A **dictionary comprehension** builds a new dictionary from an iterable.

The short replaces a loop that repeatedly updates counts with a single expression that:

- iterates over words
- creates keys for words
- assigns values based on how often the word appears

Conceptually:

- “For each word in `words`, map it to how many times it appears.”

### Note (performance)
The approach shown in the short uses “count how many times this word appears in the list” as part of the comprehension. That’s very compact and fine for learning, but for very large lists it can be slower because it re-counts many times.

## Why comprehensions are useful
- - -

- **Less repetitive code**: fewer lines than manual loops.
- **Readable once you get used to them**: “transform every element” and “filter elements” are very common tasks.
- **Great for data cleaning**: like making everything lowercase before analyzing.

## Key takeaways
- - -

- List comprehensions build lists quickly:
  - transform: apply an operation to each element
  - filter: include only elements that match a condition
- Dictionary comprehensions build dicts quickly:
  - generate key–value pairs from existing data
- Normalizing input (like lowercasing) helps avoid subtle counting bugs.
