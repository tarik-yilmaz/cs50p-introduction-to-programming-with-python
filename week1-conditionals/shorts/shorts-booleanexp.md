## Boolean Expressions in Python (Quick Study Notes)

### What is a Boolean expression?
- A Boolean expression is a **question** that evaluates to:
  - `True`
  - `False`
- Example:
  - `difficulty == "Difficult"`

---

## Boolean operators in Python
Python lets you combine Boolean expressions with:

- `or` → true if **at least one** condition is true
- `and` → true if **both** conditions are true
- `not` → flips `True`/`False`

---

## Example: validating user input with `or` + `not`
Goal: ensure `difficulty` is either `"Difficult"` or `"Casual"`.

```python
if not (difficulty == "Difficult" or difficulty == "Casual"):
    print("Enter a valid difficulty")
    return
```

**Why this works**

- `(difficulty == "Difficult" or difficulty == "Casual")`
    checks if the input is one of the valid options.
- `not (...)` means:
  - if input is not valid, run the error branch.

### Another validation example (players)

Goal: ensure `players` is either `"Multiplayer"` or `"Single-player"`.

```python
if not (players == "Multiplayer" or players == "Single-player"):
    print("Enter a valid number of players")
    return
```

## Why `return` is useful here

- After invalid input, the program should stop early.
- `return` exits the function (usually `main()`), so the rest of the code does not run.

## Refactoring conditionals with `and`

Instead of deeply nested `if`s, combine conditions into one line.

### Before (nested style)

```python
if difficulty == "Difficult":
    if players == "Multiplayer":
        recommend("Poker")
    elif players == "Single-player":
        recommend("Klondike")
elif difficulty == "Casual":
    if players == "Multiplayer":
        recommend("Hearts")
    elif players == "Single-player":
        recommend("Clock")
```

### After (combined Boolean expressions)

```python
if difficulty == "Difficult" and players == "Multiplayer":
    recommend("Poker")
elif difficulty == "Difficult" and players == "Single-player":
    recommend("Klondike")
elif difficulty == "Casual" and players == "Multiplayer":
    recommend("Hearts")
else:
    recommend("Clock")
```

### Full example (validation + recommendations)

```python
def recommend(game):
    print("You might like " + game)

def main():
    difficulty = input("Difficult or Casual? ")
    players = input("Multiplayer or Single-player? ")

    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Enter a valid difficulty")
        return

    if not (players == "Multiplayer" or players == "Single-player"):
        print("Enter a valid number of players")
        return

    if difficulty == "Difficult" and players == "Multiplayer":
        recommend("Poker")
    elif difficulty == "Difficult" and players == "Single-player":
        recommend("Klondike")
    elif difficulty == "Casual" and players == "Multiplayer":
        recommend("Hearts")
    else:
        recommend("Clock")

main()
```

## Important notes

- `==` is comparison (checks equality)
- `=` is **assignment** (stores a value)
- String comparisons are **case-sensitive**
  - `"Difficult"` is different from `"difficult"`
