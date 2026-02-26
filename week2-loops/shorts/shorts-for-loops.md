# CS50P Short: For Loops
- - -

This short shows how **for loops** help you avoid repeating code by doing something **for each item** in a list.

## Scenario: `letters.py` (sending invitations)
- - -

Princess Peach wants to invite guests to a ball at Peach’s Castle.

A function `write_letter(receiver, sender)` returns a formatted letter using an f-string, e.g.:

- `"Dear Mario,"`
- `"Sincerely, Princess Peach"`

Initially, the program prints multiple letters by repeating similar lines of code (copy/paste), which becomes tedious as the guest list grows.

## Step 1: Store guests in a list
- - -

Instead of hardcoding multiple calls, store all guest names in a list, for example:

- Mario
- Luigi
- Daisy
- Yoshi

Now the program can write one letter per guest by looping.

## Step 2: Loop with indexes (`range` + `len`)
- - -

One way to iterate over a list is to loop over its **indexes**.

Key ideas:

- `range(n)` produces `0, 1, 2, ..., n-1`
- `len(names)` gives the number of items in the list

So using `range(len(names))` yields the valid indexes of `names`.

Then you can access each guest with:

- `names[i]`

This works, but it’s a little more “mechanical” and less readable when you don’t actually need the index.

## Step 3: Loop directly over the list (most readable)
- - -

Python allows you to iterate over a list **directly**, without indexes.

Instead of looping over `0..len(names)-1`, you loop over the actual items:

- first: Mario
- then: Luigi
- then: Daisy
- then: Yoshi

This is usually clearer and more “English-like”.

Example style:

- `for name in names: ...`

Inside the loop, `name` is already the current guest, so you don’t need `names[i]`.

## Why this is useful
- - -

- Adds flexibility: to invite someone new, you only add a name to the list (no new copy/paste blocks).
- Improves readability: looping over items is cleaner than looping over indexes when the index is not needed.
- Works for any “iterable”: for loops are great whenever you want to do something for each item in a collection.

## Key takeaways
- - -

- Use a **for loop** when you want to do something repeatedly, especially **once per item** in a list.
- `range(len(list))` is useful when you need indexes.
- `for item in list` is usually the cleanest approach when you just need the items.
