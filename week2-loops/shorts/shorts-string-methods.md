# CS50P Short: String Methods
- - -

This short introduces common **string methods** (functions that belong to strings) using a list of messy TV show titles as an example.

## Scenario: `shows.py` (cleaning up show titles)
- - -

You have a list of strings representing show titles. Some titles contain:

- leading spaces
- trailing spaces
- inconsistent capitalization

These are common issues when working with real-world data, especially user-entered data.

A `main` function iterates over each title and prints it. The goal is to **clean up** each title.

## Method: `.capitalize()`
- - -

`capitalize` uppercases only the **first character** of the string and lowercases the rest.

Important detail:

- If the string starts with a space, capitalizing doesn’t “fix” the title because the first character is still a space.
- It also doesn’t title-case every word.

Use case:

- simple capitalization when you only want the first letter uppercase (not ideal for titles with multiple words).

## Method: `.title()`
- - -

`title` converts the string to **title case**, meaning it capitalizes the first letter of each word.

Use case:

- formatting titles where you want each word capitalized.

This gets much closer to “proper” show title formatting than `capitalize`.

## Method: `.strip()`
- - -

`strip` removes **leading and trailing whitespace** (spaces, tabs, etc.) from a string.

Use case:

- cleaning up accidental spaces before/after user input.

However, if you use `strip` alone, you still might not have the capitalization you want.

## Chaining methods (e.g., `.strip().title()`)
- - -

You can **chain** string methods by calling one after another.

Concept idea:

1. remove leading/trailing whitespace
2. title-case the result

This gives you “the best of both worlds”:

- cleaned spacing
- clean capitalization

## Building a new cleaned list
- - -

Instead of printing cleaned strings immediately, you can build a new list, for example:

- start with an empty list (e.g., `cleaned_shows`)
- add each cleaned title to that list

Now you have a cleaned list of show titles, separate from the original.

## Method: `.join(...)`
- - -

Printing a list directly shows Python’s list formatting (brackets, quotes), which isn’t user-friendly.

`join` helps you combine a list of strings into **one single string**.

Key idea:

- You pick a separator string (like `" "` or `", "`)
- Then join takes a list of strings and inserts the separator between each element

Examples of separators:

- `" "` (space): titles separated by spaces
- `", "` (comma + space): titles separated by commas

Use case:

- “pretty printing” a list of strings for the user.

## Methods shown in this short
- - -

- `capitalize`  
  Capitalize only the first character (limited usefulness for multi-word titles).

- `title`  
  Capitalize the first letter of each word.

- `strip`  
  Remove whitespace at the beginning and end.

- chaining  
  Combine operations like stripping + title-casing in a single expression.

- `join`  
  Convert a list of strings into one formatted string using a separator.

## Key takeaways
- - -

- String methods are essential for cleaning and formatting text.
- `strip` is great for removing accidental whitespace.
- `title` is better than `capitalize` for multi-word titles.
- Chaining methods makes cleanup concise and readable.
- `join` is the go-to tool for user-friendly output from a list of strings.
