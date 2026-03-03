# Handling Exceptions
- - -

This short demonstrates how to **handle exceptions** (runtime errors) using `try` and `except`, with a program that looks up spacecraft distances and converts them to meters.

## Scenario: `distances.py` (convert AU to meters)
- - -

You have a dictionary of spacecraft distances (in astronomical units, AU). The goal:

1. Ask the user for a spacecraft name
2. Look up its distance in AU
3. Convert AU to meters using a conversion function
4. Print the result

A helper function `convert(au)` multiplies AU by a constant to get meters.

## Bug 1: Distances stored as strings
- - -

Some distances are stored as strings (text), e.g.:

- `"163"` instead of `163`

If you multiply a **string** by a huge number, Python repeats the string that many times. This can lead to a **MemoryError** because the program tries to create an enormous string.

Fix idea:

- convert the string to a number first (e.g., using `float(...)`) before calling `convert`.

## Bug 2: Values that cannot be converted to numbers
- - -

Some distances contain extra text, e.g.:

- `"80 AU"` (includes letters)

Trying to convert `"80 AU"` to a float causes a **ValueError** because `AU` is not numeric.

This is a runtime exception you can handle.

## Handling errors with `try` / `except`
- - -

A `try` block lets you “try” code that might fail. If an exception occurs, control jumps to the matching `except` block.

### Handling `ValueError`

If converting the distance to a float fails, you can catch the `ValueError` and display a friendly message instead of a traceback.

Then you can stop the program early (e.g., by returning from `main`).

## Another possible exception: `KeyError`
- - -

What if the user enters a spacecraft name that is not in the dictionary?

If the code tries to access a key that doesn’t exist, Python raises a **KeyError**.

So the same “lookup + convert” line might raise:

- `ValueError` (bad numeric format like `"80 AU"`)
- `KeyError` (spacecraft not found)

## Handling multiple exceptions
- - -

You can add multiple `except` blocks after one `try` block.

- one handler for `ValueError`
- one handler for `KeyError`

Each handler can print a different friendly message and exit early.

## Best practice: be specific
- - -

Instead of catching a broad exception (like a generic `Exception`), it’s usually better to catch the **specific** exceptions you expect:

- `ValueError`
- `KeyError`

This makes your error handling clearer and avoids hiding unrelated bugs.

## Key takeaways
- - -

- Messy data can cause runtime errors (strings instead of numbers, extra text like `"AU"`).
- `try` / `except` lets you handle errors gracefully without crashing.
- Different problems raise different exceptions:
  - `ValueError` when conversion fails
  - `KeyError` when a dictionary key is missing
- Catch specific exceptions when possible for clearer, safer error handling.
