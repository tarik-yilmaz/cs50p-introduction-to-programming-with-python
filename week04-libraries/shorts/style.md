# Style (PEP 8, Linters, and Formatters)
- - -

This short introduces **code style** in Python: not just writing correct code, but writing code that is readable and consistent.

## What is “style”?
- - -

Even if your code is:

- **correct** (it works)
- **well designed** (it solves the problem cleanly)

…it can still be written in a messy way:

- inconsistent indentation
- overly long lines
- messy whitespace
- hard-to-read structures

Style matters because **readability counts**. Readable code is easier to maintain and less likely to accumulate bugs later.

## PEP 8
- - -

Python’s most widely used style guide is **PEP 8** (a Python Enhancement Proposal).

PEP 8 tries to standardize common style rules, including:

- **indentation**: 4 spaces (no tabs)
- **line length**: avoid very long lines
- **blank lines**: separate logical sections for readability
- **whitespace**: consistent spacing
- **imports**: organize and place them consistently

A key point from the short:

- Consistency with the style guide is good
- Consistency within a project is even more important
- Consistency within a single module or function is the most important

So these are guidelines, not absolute laws, but they help keep code readable.

## Linters
- - -

A **linter** is a tool that analyzes code for:

- style issues
- potential mistakes
- suspicious patterns

One popular linter is **pylint**.

However, pylint can be “noisy” and overwhelming for beginners because it reports many suggestions even when your code is correct.

## Formatters
- - -

A **formatter** automatically rewrites your code to match a style standard.

Two commonly mentioned tools:

- **pycodestyle** (related historically to PEP 8 checking)
- **black** (very popular, “opinionated” formatter)

### Black’s philosophy
Black is intentionally **opinionated**: it makes decisions for you.

The short references the idea:

- you can have any formatting you want… as long as it’s *black’s* formatting

The benefit:

- fewer arguments about style
- more focus on correctness and solving problems

## Example: formatting code automatically
- - -

The short shows a file like `students.py` that works but is poorly styled:

- a dictionary on one extremely long line
- inconsistent indentation (not 4 spaces)

Running the formatter (e.g., `black students.py`) automatically:

- breaks the long dictionary into multiple readable lines
- fixes indentation to 4 spaces
- adds helpful trailing commas (to make future edits less error-prone)

The code still behaves the same, but is much easier to read.

## Key takeaways
- - -

- Style is about readability and maintainability.
- PEP 8 is the common Python style guide.
- Linters (like pylint) analyze code and warn about issues.
- Formatters (like black) automatically fix style for you.
- Using a formatter can save time and reduce bugs caused by messy formatting.
