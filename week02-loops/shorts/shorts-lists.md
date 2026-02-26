# CS50P Short: Lists
- - -

This short introduces **lists** in Python and several common list methods by using a “race results” example inspired by *Super Mario Kart*.

## What is a list?
- - -

A **list** stores values in a specific order.

- Lists are written with square brackets: `[...]`
- Items are separated by commas

Example idea: race finish order

- 1st: Mario
- 2nd: Luigi
- 3rd: Princess
- …

A list can represent that order directly.

## Creating a list
- - -

You can create a list by assigning it to a variable and placing items inside `[...]` in the order you want them to appear.

The order matters: the first element is “first place”, the next is “second place”, etc.

## Indexing (0-based)
- - -

Lists are indexed starting at `0`:

- index `0` → first element
- index `1` → second element
- index `2` → third element
- …

So if Mario is the first element, Mario is at index `0`.

## Adding one item: `.append()`
- - -

`append` adds **one element** to the **end** of the list.

Use case in the race:

- add the next racer when they finish (one at a time)

Conceptually:

- list grows by exactly one item at the end

## Adding many items: `.extend()`
- - -

A common mistake is trying to add multiple items by appending a list.

- If you append a list, you add the **list itself** as a single element, creating a “list inside a list”.

If you want to add all items from another list as separate elements, use `extend`.

`extend` takes a list and adds **each element** from it to the end of your original list.

Use case in the race:

- if you receive multiple finishers at once, add them as separate racers (not as a nested list)

## Removing an item: `.remove()`
- - -

`remove` searches the list for the **first occurrence** of a value and removes it.

Use case:

- remove Bowser from the standings if he’s disqualified

Important detail:

- if the value appears multiple times, only the first match is removed

## Inserting at a position: `.insert(index, value)`
- - -

`insert` lets you place an element at a specific index.

- items at that position (and after) shift to the right

Use case:

- “Bowser cheats” by inserting himself into first place (index `0`)

Key idea:

- insertion is based on 0-based indexing

## Reversing the list: `.reverse()`
- - -

`reverse` flips the list **in place**:

- first becomes last
- last becomes first

Use case:

- turn the standings upside down

## Methods shown in this short
- - -

- `append` → add **one** item to the end
- `extend` → add **many** items from another list (no nesting)
- `remove` → delete the **first matching** item by value
- `insert` → add an item at a specific position
- `reverse` → reverse the list in place

## Key takeaways
- - -

- Lists are good when **order matters** (like race results).
- Use `append` for a single new element.
- Use `extend` when you want to add multiple elements from another list.
- Use `insert` when you need to place an element at a specific index.
- Use `remove` to delete by value (first match).
- Use `reverse` to flip the list’s order.
