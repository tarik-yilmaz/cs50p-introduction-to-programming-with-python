# CS50P Short: Dictionaries
- - -

## What is a dictionary?

A **dictionary** stores related information as **key–value pairs**.

- A **key** is a label (usually a string) used to look up data.
- A **value** is the data associated with that key.

Syntax:

- Lists use `[...]`
- Dictionaries use `{...}`

Example:

```python
spacecraft = {
    "name": "Voyager 1",
    "distance": 163
}
```

## Example 1: `report.py` (a dictionary describing one spacecraft)
- - -

A spacecraft can be represented well as a dictionary because it has multiple “attributes” like:

- `name`
- `distance` (e.g., in AU)

### Accessing values with bracket notation

You can access a value by using brackets and the key:

```python
spacecraft["name"]      # -> "Voyager 1"
spacecraft["distance"]  # -> 163
```

This is commonly used inside f-strings to generate a report:

```python
f"Name: {spacecraft['name']}"
f"Distance: {spacecraft['distance']} AU"
```

### What can go wrong? `KeyError`

If you try to access a key that does not exist, you get a **KeyError**.

Example scenario:

```python
spacecraft = {
    "name": "James Webb Space Telescope"
    # "distance" missing here
}
```

If code tries to do:

```python
spacecraft["distance"]
```

Python raises:

```text
KeyError: 'distance'
```

### Adding a missing key (assignment)

You can add a key later like this:

```python
spacecraft["distance"] = 0.01
```

### Safer access with `.get()`

Instead of bracket notation, you can use:

```python
spacecraft.get("distance", "Unknown")
```

- If `"distance"` exists: returns the value
- If it does not exist: returns `"Unknown"` (or any default you provide)

Example idea in a report:

```python
f"Distance: {spacecraft.get('distance', 'Unknown')} AU"
```

### Adding multiple keys at once with `.update()`

You can update a dictionary with another dictionary:

```python
spacecraft.update({
    "distance": 0.01,
    "orbit": "Sun"
})
```

Then you can safely access:

```python
spacecraft.get("orbit", "Unknown")
```

## Example 2: `distances.py` (mapping names to distances)
- - -

A dictionary can also represent a relationship like:

- **spacecraft name** → **distance from Earth (AU)**

Example:

```python
distances = {
    "Voyager 1": 163,
    "Voyager 2": 136,
    "Pioneer 10": 80,
    "New Horizons": 58,
    "Pioneer 11": 44
}
```

### Looping over keys

Dictionaries can return their keys via `.keys()`:

```python
for name in distances.keys():
    print(name)
```

Often you can also just do:

```python
for name in distances:
    print(name)
```

To print name **and** distance:

```python
for name in distances:
    print(f"{name} is {distances[name]} AU from Earth")
```

### Looping over values

You can loop over just the values with `.values()`:

```python
for distance in distances.values():
    print(distance)
```

### Converting AU to meters (concept)

If you have a conversion function (AU → meters), you can apply it to each value in `.values()`.

A commonly used constant is:

```python
METERS_PER_AU = 149_597_870_700
```

Conceptually:

- loop through each `distance` in AU
- convert it to meters
- print both

## Key takeaways
- - -

- Dictionaries store **key–value pairs**: `{key: value}`
- Use `dict[key]` when you’re sure the key exists
- Use `dict.get(key, default)` when the key might be missing
- Add a key with `dict[key] = value`
- Add multiple keys with `dict.update({...})`
- Looping:
  - keys: `for k in d` or `for k in d.keys()`
  - values: `for v in d.values()`
