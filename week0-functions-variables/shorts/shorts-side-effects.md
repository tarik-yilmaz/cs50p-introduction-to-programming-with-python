## Side Effects in Python (Quick Study Notes)

### Outputs of a function
- **Return value**: a value a function gives back to the caller using `return`.
- **Side effect**: anything else the function changes while running (not the return value), e.g.:
  - printing to the terminal
  - modifying global state (global variables)

---

## Example: printing as a side effect
- `say()` takes an input (`phrase`) and prints text. Printing is a **side effect**.

```python
emoticon = ":("

def say(phrase):
    print(phrase + " " + emoticon)

def main():
    say("Is anyone there?")
    say("Oh, hi!")

main()
```

### Local vs global

- `phrase` is local to `say()` (parameter / local variable).
- `emoticon` is global (defined at top-level) and can be read inside functions.

### Example: modifying global state as a side effect

- Assigning to a global variable inside a function requires global.
- Without `global`, Python treats the name as a local variable inside that function.

```python
emoticon = ":("

def say(phrase):
    print(phrase + " " + emoticon)

def main():
    global emoticon
    say("Is anyone there?")

    emoticon = ":D"   # side effect: changes global state

    say("Oh, hi!")

main()
```

