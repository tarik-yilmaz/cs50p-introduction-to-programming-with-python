## Conditionals in Python (Quick Study Notes)

### What are conditionals?
- Conditionals let a program **ask questions** and **take different paths** depending on the answers.
- Main keywords:
  - `if` → test a condition
  - `elif` → test another condition if previous one was false
  - `else` → fallback when none of the above matched

---

## Example scenario: recommending a card game
The program asks the user for:
- preferred difficulty (`"Difficult"` or `"Casual"`)
- number of players (`"Multiplayer"` or `"Single-player"`)

Then it recommends a game.

---

## Getting user input

```python
difficulty = input("Difficult or Casual? ")
players = input("Multiplayer or Single-player? ")
````

## A simple recommendation function

```python
def recommend(game):
    print("You might like " + game)

```

## Basic conditional structure `if` / `else`

- `if` checks a Boolean expression (a yes/no question).
- Indented code runs only if the condition is `True`.

```python
if difficulty == "Difficult":
    # code for difficult games
else:
    # code for everything else
```

## Nested conditionals

You can place one conditional inside another to make more specific decisions.

```python
if difficulty == "Difficult":
    if players == "Multiplayer":
        recommend("Poker")
    else:
        recommend("Klondike")
else:
    if players == "Multiplayer":
        recommend("Hearts")
    else:
        recommend("Clock")
```

**Problem with this version**

- `else` catches everything not matched, including invalid inputs.
- Example:
  - difficulty = `"Medium"`
  - players = `"Two-player"`
- The program may still recommend a game incorrectly.

** Better version: use `elif` for explicit checks

- `elif` lets you test additional valid options.
- `else` can then handle invalid input safely.

```python
def recommend(game):
    print("You might like " + game)

difficulty = input("Difficult or Casual? ")
players = input("Multiplayer or Single-player? ")

if difficulty == "Difficult":
    if players == "Multiplayer":
        recommend("Poker")
    elif players == "Single-player":
        recommend("Klondike")
    else:
        print("Enter a valid number of players")

elif difficulty == "Casual":
    if players == "Multiplayer":
        recommend("Hearts")
    elif players == "Single-player":
        recommend("Clock")
    else:
        print("Enter a valid number of players")

else:
    print("Enter a valid difficulty")
```

## Key idea: `==` means comparison

- `==` checks whether two values are equal.
- Do **not** confuse it with `=` (assignment).

```python
if players == "Multiplayer":
    print("valid")
```

## Flow

- Ask for `difficulty`
- Ask for `players`
- If difficulty is valid:
  - check players
  - recommend correct game
- Otherwise:
  - print an error message