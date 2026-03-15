# Creating Modules and Packages
- - -

This short explains how to **refactor code into modules** and how to group modules into a **package** for reuse, using an Art Institute of Chicago search program as the example.

## Starting point: `search.py`
- - -

The program `search.py` can search the Art Institute of Chicago’s collections.

It contains a function like `get_artworks(query, limit)` that:

- makes an API call to the Art Institute
- uses a search query
- returns up to `limit` results

This is an example of **abstraction**: write a function once, ensure it works, and reuse it.

But at first, the function lives only inside `search.py`, so it can’t easily be reused in other programs.

## Creating a module
- - -

A **module** in Python is simply a `.py` file you can import.

To make `get_artworks` reusable:

1. Create a new file, e.g. `artwork.py`
2. Move `get_artworks(...)` into that file
3. Keep any required imports (like `requests`) inside `artwork.py`

Now, in `search.py`, you can import the function:

- `from artwork import get_artworks`

This keeps `search.py` cleaner and lets other programs also use `get_artworks`.

## Adding another module (e.g., artists)
- - -

If you want similar functionality for searching artists, you can make another module:

- `artists.py`

and define something like `get_artists(...)` that:

- calls a different API endpoint
- returns matching artists

Now `search.py` can import both functions:

- `from artwork import get_artworks`
- `from artists import get_artists`

The program can prompt the user and display results accordingly.

## Import styles and name conflicts
- - -

Two common import styles:

### Style 1: Import specific functions

- `from artists import get_artists`

Then you call the function directly:

- `get_artists(...)`

### Style 2: Import the whole module

- `import artists`

Then call with module prefix:

- `artists.get_artists(...)`

The short notes a common pitfall: **shadowing**.

If you name a variable the same as your module (e.g., `artists = ...`), you can accidentally overwrite the module reference and cause confusion or errors.

So choose variable names that don’t conflict with module names.

## Creating a package
- - -

If you end up with multiple related modules (like `artists.py` and `artwork.py`), you can group them into a **package**.

A **package** is a folder containing multiple modules.

Steps:

1. Create a folder, e.g. `museum/`
2. Move `artists.py` and `artwork.py` into `museum/`
3. Add a special file:
   - `__init__.py`

This file can be empty. Its purpose is to indicate to Python that the folder is a package.

Now the import path includes the package name:

- `from museum.artists import get_artists`
- `from museum.artwork import get_artworks`

This organizes your code and makes it easier to share/reuse as a group.

## Key takeaways
- - -

- A **module** is a Python file (`.py`) you can import.
- Moving reusable functions into modules improves organization and reuse.
- You can import:
  - specific functions (`from module import func`)
  - or whole modules (`import module`)
- Watch out for **name shadowing** (variables named the same as modules).
- A **package** is a folder of modules plus `__init__.py`.
- Packages provide a clean namespace like `museum.artists`, helping structure larger projects.
