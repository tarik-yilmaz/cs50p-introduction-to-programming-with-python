## Variables in Python

### Why variables?
- Some values in a program may **change while the program runs** (e.g., time, time zone).
- A **variable** is a **name** that refers to a value that can change.

---

## Creating a variable (assignment)
- Use `=` (assignment operator) to store a value in a variable.
- Quotes (`" "`) indicate a **string** (text).

```python
time = "7:00 AM"
print(time)          # prints the value, not the word "time"
```

### Multiple variables
= You can store and reuse multiple changing values

```python
time = "7:00 AM"
timezone = "US/Eastern"

print(time)
print(timezone)
```

### Updating (reassigning) variables
- You can change the value later by assigning a new one

```python
time = "7:00 AM"
timezone = "US/Eastern"

time = "4:45 PM"
timezone = "Asia/Kathmandu"

print(time)
print(timezone)
```

### Combining strings (concatenation)

- With strings, `+` means concatenate (join text).
- Often you include spaces as part of strings: `" in "`.

```python
time = "4:45 PM"
timezone = "Asia/Kathmandu"

print(time + " in " + timezone)
```

### Variables can store numbers too

-Variables are not limited to strings.
- Example: time stored as seconds since January 1, 1970 (Unix timestamp).

### Using `+` with numbers (addition)

- With numbers, `+` means math addition.
- Example: add 60 seconds (1 minute).

```python
time = 1741604400
time = time + 60
print(time)
```
