# CS50P Short: String Slicing
- - -

This short introduces **string slicing** in Python: how to take a **substring** (part of a string) from a larger string.

## Scenario: `phone.py` (extract parts of a phone number)
- - -

A phone number is often stored as a **string** because it may include characters besides digits, like:

- dashes (`-`)
- spaces
- country codes (e.g., `+1`)

Even though you store the whole phone number as one string, you might want specific parts, such as:

- the **area code** (often the first 3 digits)
- the **last 4 digits** (often used for identity checks)

String slicing lets you extract those parts.

## Slicing basics: `s[start:end]`
- - -

Slicing uses brackets with a colon:

- `s[start:end]`

Important rules:

- `start` is **inclusive** (the character at this index is included)
- `end` is **exclusive** (you go up to, but **not including**, this index)

So:

- `s[0:3]` includes indices `0, 1, 2` (3 characters total)

### Example idea: first 3 digits (area code)

If the phone number begins with the area code, slicing from `0` to `3` returns the first three characters.

## Omitting start or end
- - -

You can leave out either side:

### Omit start
- `s[:3]` means “from the beginning up to (but not including) index 3”.

### Omit end
- `s[8:]` means “from index 8 all the way to the end”.

This avoids having to type the full length of the string as the `end`.

## Why counting indices is annoying
- - -

Manually counting positions like “the last 4 digits start at index 8” is fragile.

If the phone number format changes (for example, adding a country code like `+1`), all the index positions shift and your slicing breaks.

## Negative indexing (count from the end)
- - -

Python supports **negative indexes**:

- `-1` is the last character
- `-2` is the second-to-last
- `-3` is the third-to-last
- ...

### Example idea: last 4 digits

Instead of counting from the front, you can slice relative to the end:

- `s[-4:]` means “take the last 4 characters”.

This stays correct even if the string grows at the beginning (like adding `+1`), because the last four characters are still the last four characters.

## Key takeaways
- - -

- Slicing syntax: `s[start:end]`
  - start inclusive, end exclusive
- `s[:end]` starts at the beginning
- `s[start:]` goes to the end
- Negative indexes make it easy to slice from the end:
  - `s[-4:]` for the last 4 characters
- Negative indexing is more robust when string prefixes can change (like country codes).
