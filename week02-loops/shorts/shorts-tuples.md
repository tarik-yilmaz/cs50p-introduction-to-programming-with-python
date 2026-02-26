# CS50P Short: Tuples
- - -

This short introduces **tuples** in Python and shows how they can be used to group multiple values together, using geographic coordinates as an example.

## Motivation: Coordinates (latitude, longitude)
- - -

A location on Earth can be described by two values:

- **latitude**: how far north or south you are
- **longitude**: how far east or west you are

Example (decimal degrees):

- latitude: `42.376`
- longitude: `-71.115`

These two values naturally belong together as one “coordinates” value.

## What is a tuple?
- - -

A **tuple** is an ordered collection of values.

- It is often written with parentheses: `( ... )`
- Items are separated by commas, like a list

A tuple can hold latitude and longitude together as one value:

- first element: latitude
- second element: longitude

## Indexing into a tuple
- - -

Tuples support indexing just like lists:

- index `0` → first element (latitude)
- index `1` → second element (longitude)

So you can store coordinates as a tuple and still access each part individually.

## Tuple unpacking
- - -

Tuples can be **unpacked** into separate variables.

Conceptually:

- the first value in the tuple goes into `latitude`
- the second value goes into `longitude`

This is useful when you want to “split” a tuple into individual variables without manually indexing.

## Key difference from lists: immutability
- - -

Tuples are **immutable**, meaning:

- you cannot change an element after creation
- you cannot add new elements after creation

If you try to assign to an index inside a tuple, Python raises an error (item assignment is not supported).

This is a major difference from lists, which are mutable.

## Why use tuples?
- - -

Even though tuples behave similarly to lists in some ways (ordered, indexable, unpackable), tuples have a trade-off:

- **Pros**: more memory-efficient for fixed collections of data
- **Cons**: cannot be modified

The short demonstrates this by comparing memory usage:

- using `sys.getsizeof(...)` to measure bytes used by:
  - a tuple holding `(latitude, longitude)`
  - a list holding `[latitude, longitude]`

The tuple uses fewer bytes than the list in that example.

This difference becomes important when storing many entries (e.g., millions of coordinate pairs).

## Key takeaways
- - -

- Tuples group values together in a fixed order (like coordinates).
- You can index into tuples (`0`, `1`, …) just like lists.
- You can unpack tuples into variables.
- Tuples are immutable (no changing or adding items).
- Tuples can be more memory-efficient than lists when the data is fixed.
