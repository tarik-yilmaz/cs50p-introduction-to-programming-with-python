# Raising Exceptions
- - -

This short explains how to **raise your own exceptions** in Python when a function is used incorrectly, using a Boston Marathon pace example.

## Scenario: `pace.py` (minutes per mile)
- - -

Boston Marathon qualification can depend on running a marathon within a certain time.

A helper function `get_pace(miles, minutes)` returns:

- minutes per mile = `minutes / miles`

Example idea:

- 26.2 miles in 180 minutes → a pace of about 6.87 minutes per mile

## What can go wrong?
- - -

Some inputs don’t make sense:

- `minutes = 0` produces an impossible pace (division still works, but result is meaningless)
- `minutes < 0` is also invalid

So the function should **reject** invalid values instead of returning nonsense.

This is a common programming situation:

- the input is the correct type (a number)
- but it’s outside the acceptable range

## The `raise` keyword
- - -

Python lets you create (raise) your own exceptions with `raise`.

Conceptually:

- “Stop the function and signal that something is wrong.”

You can raise:

- a generic `Exception` (works, but not very specific)
- a more specific exception type that better matches the problem

## Use the right exception type
- - -

For invalid numeric ranges (right type, wrong range), a common choice is:

- `ValueError`

This tells the programmer:

- “The value you provided is not acceptable.”

## Adding an error message
- - -

When raising an exception, you can include a message to explain what went wrong, such as:

- “invalid value for minutes”
- or “minutes must be greater than 0”

Different projects have different conventions for wording, but the idea is:

- make the error clearer and more informative than a generic crash.

## Key takeaways
- - -

- You can use `raise` to create your own exceptions.
- Prefer specific exception types (like `ValueError`) over generic `Exception`.
- Use a message to clearly explain what input was invalid and why.
- Raising exceptions is useful for enforcing function requirements (like “minutes must be > 0”).
