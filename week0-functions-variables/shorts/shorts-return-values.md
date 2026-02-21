## Return Values in Python (Quick Study Notes)

### Problem: side effects vs. reusable results
- A function can:
  - **print** something (a *side effect*), but you **can’t reuse** that printed value in calculations.
  - **return** a value, so the caller can **store and reuse** it.

---

## Example without return (only prints)
- This prints the area, but the caller cannot use the result for further math.

```python
def area(length, width):
    print(str(length * width) + " square feet")

def main():
    area(50, 20)   # house
    area(50, 50)   # yard

main()
```

### Adding a return value (reusable output)

- `return` sends a value back to the caller.

```python
def area(length, width):
    return length * width

def main():
    house = area(50, 20)
    yard = area(50, 50)
    total = house + yard

    print(str(total) + " total square feet")

main()
```
### Important: `return` ends the function

- Code after `return` will never run

```python
def area(length, width):
    return length * width
    print("This will never run")  # unreachable
```

### If you want both: print + return

- Put `print` before `return`

```python
def area(length, width):
    print(str(length * width) + " square feet")
    return length * width

def main():
    house = area(50, 20)
    yard = area(50, 50)
    total = house + yard

    print(str(total) + " total square feet")

main()
```
