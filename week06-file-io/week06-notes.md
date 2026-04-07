# Lecture 6: File I/O
- - -

## Overview

- File I/O
- `open`
- `with`
- CSV
- Binary Files and PIL
- Summing Up

## File I/O
- - -

Up until now, everything we’ve programmed has stored information in memory. Once the program ends, any data collected or generated is lost.

**File I/O** (File Input/Output) is the ability for a program to:

- **read** data from files (input)
- **write** data to files (output)

### Example: collecting multiple names in memory

Start with a simple program:

```python
name = input("What's your name?" )
print(f"hello, {name}")
```

To accept multiple names, you can store them in a list:

```python
names = []

for _ in range(3):
    name = input("What's your name?" )
    names.append(name)
```

Or more compactly:

```python
names = []

for _ in range(3):
    names.append(input("What's your name?" ))
```

You can sort and print them:

```python
names = []

for _ in range(3):
    names.append(input("What's your name?" ))

for name in sorted(names):
    print(f"hello, {name}")
```

But after the program ends, the list is gone. File I/O allows you to store that information for later use.

## `open`
- - -

Python’s built-in `open` function lets you open a file for reading or writing.

### Writing to a file (overwrite mode)

```python
name = input("What's your name? ")

file = open("names.txt", "w")
file.write(name)
file.close()
```

- `"w"` means **write**
- it **overwrites** the file each time you run the program

### Appending to a file

To keep adding names, use append mode `"a"`:

```python
name = input("What's your name? ")

file = open("names.txt", "a")
file.write(name)
file.close()
```

Now new names are added to the end, but they might run together. Add a newline:

```python
name = input("What's your name? ")

file = open("names.txt", "a")
file.write(f"{name}
")
file.close()
```

A common mistake is forgetting to close the file, which is why `with` is useful.

## `with`
- - -

The keyword `with` automatically closes the file when you’re done.

### Appending safely with `with`

```python
name = input("What's your name? ")

with open("names.txt", "a") as file:
    file.write(f"{name}
")
```

### Reading from a file

You can open a file for reading with `"r"`:

```python
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print("hello,", line)
```

This prints extra blank lines because each line already ends with `
`. Fix it with `rstrip()`:

```python
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print("hello,", line.rstrip())
```

Even simpler:

```python
with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
```

### Sorting names from a file

```python
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")
```

## CSV
- - -

CSV stands for **Comma-Separated Values**.

A CSV file might look like:

```text
Hermione,Gryffindor
Harry,Gryffindor
Ron,Gryffindor
Draco,Slytherin
```

### Reading CSV manually

```python
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")
```

A clearer version uses unpacking:

```python
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        print(f"{name} is in {house}")
```

### Sorting output

You can store strings and sort them:

```python
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")

for student in sorted(students):
    print(student)
```

### Using dictionaries for records

Instead of strings, store each student as a dict:

```python
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append({"name": name, "house": house})

for student in students:
    print(f"{student['name']} is in {student['house']}")
```

### Sorting a list of dictionaries

To sort dictionaries, tell `sorted` what key to use:

```python
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append({"name": name, "house": house})


def get_name(student):
    return student["name"]


for student in sorted(students, key=get_name):
    print(f"{student['name']} is in {student['house']}")
```

Or with a lambda function:

```python
for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}")
```

### Why CSV parsing gets tricky

If a field contains a comma (like `"Number Four, Privet Drive"`), splitting on commas breaks:

```text
Harry,"Number Four, Privet Drive"
Ron,The Burrow
Draco,Malfoy Manor
```

To handle commas inside quoted fields, use Python’s `csv` module.

### `csv.reader`

```python
import csv

students = []

with open("students.csv") as file:
    reader = csv.reader(file)
    for row in reader:
        students.append({"name": row[0], "home": row[1]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
```

### `csv.DictReader` with headers

If your CSV includes headers:

```text
name,home
Harry,"Number Four, Privet Drive"
Ron,The Burrow
Draco,Malfoy Manor
```

You can use `DictReader`:

```python
import csv

students = []

with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['home']}")
```

### Writing CSV with `csv.DictWriter`

```python
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
```

## Binary Files and PIL
- - -

Binary files store data as **1s and 0s**, used for things like:

- images
- audio
- video

A popular Python library for images is **PIL / Pillow**.

### Creating an animated GIF (concept)

With two GIF images (e.g., `costume1.gif`, `costume2.gif`), you can combine them:

```python
import sys
from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costumes.gif", save_all=True, append_images=[images[1]], duration=200, loop=0
)
```

- `sys.argv[1:]` uses slicing to skip the script name
- images are loaded and stored in a list
- `save_all=True` and `append_images=...` create an animation

## Summing Up
- - -

In this lecture, you learned about:

- File I/O (reading and writing files)
- `open`
- `with`
- CSV (manual parsing and using the `csv` module)
- Binary files and image manipulation with PIL/Pillow
