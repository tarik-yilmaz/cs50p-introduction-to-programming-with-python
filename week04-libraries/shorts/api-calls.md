# API Calls
- - -

This short introduces **API calls**: how your program can talk to another service over the internet to retrieve data, using the **Art Institute of Chicago API** as an example.

## What is an API?
- - -

An **API** (Application Programming Interface) is a way to interact with another application or service.

In this short, the program sends requests over the internet to a web API and receives data back.

## Example API: Art Institute of Chicago
- - -

The Art Institute of Chicago provides an API that lets you access information about artworks in their collection.

The short focuses on one endpoint:

- `/artworks/search`

This endpoint lets you search artworks in their database.

## Making a request with `requests`
- - -

The program uses the third-party library `requests` to send an HTTP GET request.

Conceptually:

1. Send a GET request to the API URL
2. Receive a response
3. Check the HTTP status code (e.g., `200` means OK)

Printing the response shows a status like `200`, meaning the request succeeded.

## JSON responses
- - -

APIs often return data in **JSON** format (JavaScript Object Notation).

- JSON is structured as keys and values (similar to Python dictionaries and lists).

`requests` provides a method to convert the response to JSON:

- `response.json()` returns Python data structures (dicts/lists).

## Accessing the returned data
- - -

According to the API documentation, the JSON response includes a key like:

- `"data"`

That key contains a list of artworks.

The program can iterate over that list and print information such as:

- each artwork’s `"title"`

Key idea:

- You need to read the API documentation to know which keys exist and what structure to expect.

## Making requests safer: error handling
- - -

Network requests can fail for many reasons:

- no internet connection
- slow connection
- server errors
- invalid responses

Best practice: verify that the response succeeded.

`requests` provides:

- `response.raise_for_status()`

If the status code is not successful, this method raises an HTTP-related exception (an HTTPError), which you can catch with `try` / `except`.

This avoids confusing output and lets you show a friendly message like “couldn’t complete request”.

## Using query parameters
- - -

APIs become more useful when you add parameters.

The Art Institute endpoint supports parameters like:

- `q` (a search query)

Example concept:

- search for “Monet” and return artworks matching that query.

In `requests.get(...)`, you can pass query parameters as a dictionary. The library builds the URL properly.

## Letting the user choose the query
- - -

Instead of hardcoding the artist name, the program can:

1. prompt the user for an artist/search term
2. send that term as the `q` parameter
3. print the resulting artwork titles

This makes your program interactive and flexible.

## Key takeaways
- - -

- APIs let your program retrieve data from other systems over the internet.
- Use `requests.get(...)` to send HTTP GET requests.
- Use `response.json()` to parse JSON into Python dicts/lists.
- Use API docs to understand response structure (e.g., `"data"`, `"title"`).
- Use `response.raise_for_status()` + `try/except` for robust error handling.
- Query parameters (like `q`) let you search/filter results.
- You can make your program interactive by letting the user choose the query term.
