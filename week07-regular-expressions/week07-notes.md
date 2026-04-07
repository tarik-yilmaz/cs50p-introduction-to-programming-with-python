# Lecture 7: Regular Expressions
- - -

## Overview

- Regular Expressions
- Case Sensitivity
- Cleaning Up User Input
- Extracting User Input
- Summing Up

## Regular Expressions
- - -

Regular expressions (regexes) allow you to check **patterns** in text, e.g., validating email addresses.

### Starting simple: `validate.py`

```python
email = input("What's your email? ").strip()

if "@" in email:
    print("Valid")
else:
    print("Invalid")
```

This is too weak because `@@` would count as valid.

Add a dot check:

```python
email = input("What's your email? ").strip()

if "@" in email and "." in email:
    print("Valid")
else:
    print("Invalid")
```

Still too weak: `@.` becomes “valid”.

Split into username and domain:

```python
email = input("What's your email? ").strip()

username, domain = email.split("@")

if username and "." in domain:
    print("Valid")
else:
    print("Invalid")
```

Check `.edu`:

```python
email = input("What's your email? ").strip()

username, domain = email.split("@")

if username and domain.endswith(".edu"):
    print("Valid")
else:
    print("Invalid")
```

Still weak: `malan@.edu` passes.

### Using Python’s `re` module

```python
import re

email = input("What's your email? ").strip()

if re.search("@", email):
    print("Valid")
else:
    print("Invalid")
```

This doesn’t help yet; regex is powerful because of special symbols.

### Regex vocabulary (non-exhaustive)

- `.` any character except a newline  
- `*` 0 or more repetitions  
- `+` 1 or more repetitions  
- `?` 0 or 1 repetition  
- `{m}` exactly m repetitions  
- `{m,n}` m through n repetitions  

Example:

```python
import re

email = input("What's your email? ").strip()

if re.search(".+@.+", email):
    print("Valid")
else:
    print("Invalid")
```

This checks “something before @” and “something after @”.

### Escaping `.` and using raw strings

If you do:

```python
re.search(".+@.+.edu", email)
```

the `.` before `edu` means “any character”, so `harvard?edu` would match.

Use `\.` to match a literal dot, and use a raw string `r"..."`:

```python
import re

email = input("What's your email? ").strip()

if re.search(r".+@.+\.edu", email):
    print("Valid")
else:
    print("Invalid")
```

### Anchors: start and end of string

- `^` start of string  
- `$` end of string  

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^.+@.+\.edu$", email):
    print("Valid")
else:
    print("Invalid")
```

Now a sentence like `"My email is malan@harvard.edu."` won’t pass.

### Preventing multiple `@`

`malan@@@harvard.edu` still matches `.+@.+`.

Use character sets:

- `[]` set of characters  
- `[^]` complement of a set  

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^[^@]+@[^@]+\.edu$", email):
    print("Valid")
else:
    print("Invalid")
```

### Restrict allowed characters

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
    print("Valid")
else:
    print("Invalid")
```

Shortcut: `\w` is the same as `[a-zA-Z0-9_]`

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^\w+@\w+\.edu$", email):
    print("Valid")
else:
    print("Invalid")
```

More patterns:

- `\d` decimal digit  
- `\D` not a digit  
- `\s` whitespace  
- `\S` not whitespace  
- `\w` word character  
- `\W` not word character  

You can also use grouping and alternation:

- `A|B` either A or B  
- `(...)` group  
- `(?:...)` non-capturing group  

Example:

```python
re.search(r"^\w+@\w.+\.(com|edu|gov|net|org)$", email)
```

## Case Sensitivity
- - -

You can make regex case-insensitive with `re.IGNORECASE`:

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")
```

Supporting subdomains like `milan@cs50.harvard.edu`:

```python
import re

email = input("What's your email? ").strip()

if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")
```

Note: A “fully correct” email regex is much more complex.

## Cleaning Up User Input
- - -

Users don’t always type clean input.

### Example: formatting names

```python
name = input("What's your name? ").strip()
print(f"hello, {name}")
```

If user types `"Malan, David"`, you can normalize:

```python
name = input("What's your name? ").strip()
if "," in name:
    last, first = name.split(", ")
    name = f"{first} {last}"
print(f"hello, {name}")
```

But `"Malan,David"` fails. Use regex:

```python
import re

name = input("What's your name? ").strip()
matches = re.search(r"^(.+), (.+)$", name)
if matches:
    last, first = matches.groups()
    name = first + " " + last
print(f"hello, {name}")
```

Or use `.group`:

```python
import re

name = input("What's your name? ").strip()
matches = re.search(r"^(.+), (.+)$", name)
if matches:
    name = matches.group(2) + " " + matches.group(1)
print(f"hello, {name}")
```

Allow optional spaces after comma:

```python
matches = re.search(r"^(.+), *(.+)$", name)
```

Walrus operator `:=` lets you combine assignment and condition:

```python
if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
```

## Extracting User Input
- - -

Example: extracting a Twitter username from a URL.

### Naive approach: `replace`

```python
url = input("URL: ").strip()

username = url.replace("https://twitter.com/", "")
print(f"Username: {username}")
```

Better: `removeprefix`

```python
url = input("URL: ").strip()

username = url.removeprefix("https://twitter.com/")
print(f"Username: {username}")
```

### Using `re.sub`

```python
import re

url = input("URL: ").strip()

username = re.sub(r"https://twitter.com/", "", url)
print(f"Username: {username}")
```

Handle optional protocol and `www`:

```python
username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
```

### Using `re.search` for structured extraction

```python
import re

url = input("URL: ").strip()

matches = re.search(r"^https?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
if matches:
    print("Username:", matches.group(2))
```

Using a non-capturing group and walrus operator:

```python
import re

url = input("URL: ").strip()

if matches := re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
    print("Username:", matches.group(1))
```

Restrict username characters:

```python
if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE):
    print("Username:", matches.group(1))
```

## Summing Up
- - -

You learned how regex can help you:

- validate patterns (like emails)
- handle case sensitivity
- clean messy user input
- extract parts of user input (like usernames)
