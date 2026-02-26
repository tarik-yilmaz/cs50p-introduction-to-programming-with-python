# CS50P Short: Dictionary Methods
- - -

This short introduces common **dictionary methods** in Python by building a small “Spelling Bee”-style game.

## Scenario: `bee.py` (Spelling Bee-style guessing game)
- - -

You have a set of letters, and the user tries to guess valid words.

Example idea:

- letters: `A I P C R H G`
- valid words and points (points = word length):
  - `pair` → 4
  - `hair` → 4
  - `chair` → 5
  - bonus word: `graphic` → 7 (uses all letters)

A dictionary is a good fit:

- **keys**: the words (e.g., `"pair"`)
- **values**: the points for each word (e.g., `4`)

You can also use `len(...)` to determine how many words remain (how many keys are in the dict).

## Method: `.keys()`
- - -

`d.keys()` gives you a view of all keys in a dictionary `d`.

Use case in the game:

- check whether the user's guess is one of the dictionary’s keys.

Conceptually:

- “Is the guess in the keys of the dictionary?”

Note: In Python, looping over a dictionary already loops over its keys, so keys are central to how dictionaries behave.

## Method: `.pop()`
- - -

`d.pop(key)` does two things:

1. **returns** the value associated with `key`
2. **removes** that key (and its value) from the dictionary

Use case in the game:

- if the guess is valid, get the points **and** remove the word so it can’t be guessed again.

After popping, the dictionary has one fewer key, so the “words left” count goes down.

## Method: `.clear()`
- - -

`d.clear()` removes **all** keys and values from a dictionary.

Use case in the game:

- if the user guesses a “super word” (e.g., `graphic`), end the game immediately by clearing the dictionary.

After `clear()`, the dictionary becomes empty, so `len(d)` is `0`.

## Method: `.items()`
- - -

`d.items()` gives you a view of **(key, value)** pairs.

Use case:

- after the game (or “the next day”), list every possible word and how many points it was worth.

This is useful for looping over both keys and values at once:

- `word` (key)
- `points` (value)

## Summary of methods shown
- - -

- `len(d)`  
  Counts how many keys are in the dictionary.

- `d.keys()`  
  Lets you work with all keys (useful for membership checks and iteration).

- `d.pop(key)`  
  Returns the value for `key` and removes the key from the dictionary.

- `d.clear()`  
  Removes everything from the dictionary.

- `d.items()`  
  Gives key–value pairs so you can iterate over both at the same time.

## Key takeaways
- - -

- Dictionaries are great for mapping **things to associated data** (e.g., word → points).
- If you want to prevent repeated guesses, remove the guessed word using `pop`.
- If you want to end a “round” instantly, `clear` empties the entire dictionary.
- If you want to print a report of everything in the dictionary, iterate over `items`.
