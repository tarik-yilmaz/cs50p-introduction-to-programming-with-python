# CS50P Short: List Methods
- - -

This short introduces a few **list methods** (functions that manipulate lists) using a game example inspired by **Sokoban**.

## Scenario: `sokoban.py` (tracking a history of actions)
- - -

In Sokoban, a player moves:

- up
- down
- left
- right

A program can store the player's moves as a **history** of actions, which is a great use case for a list.

As the user inputs actions, the program stores them in a list (e.g., `history`).

## Method: `.append()`
- - -

`append` adds **one new element** to the **end** of a list.

Use case:

- when the user enters a move like `up` or `left`, add it to the history.

This builds a sequence of moves over time.

## Feature: Undo (using `.pop()`)
- - -

In many games, you can undo your last move.

If the user types `"undo"`, you **do not** want to store `"undo"` in the list. Instead, you want to remove the **most recent move** from the history.

### Method: `.pop()`

`pop` removes the **last element** from the list and also returns it.

Use case:

- remove the last move from `history`
- optionally store that removed move (e.g., to display “undone right”)

If the user types `undo` multiple times, the list keeps losing the most recent actions until it becomes empty.

## Feature: Restart (using `.clear()`)
- - -

If the user wants to restart the game, you want to delete the entire history.

### Method: `.clear()`

`clear` removes **all elements** from the list.

Use case:

- user types `"restart"`
- reset the history back to an empty list

Unlike `pop`, `clear` removes everything at once and does not return a useful value.

## Summary of methods shown
- - -

- `append`  
  Add one element to the end of the list.

- `pop`  
  Remove (and return) the last element of the list.

- `clear`  
  Remove all elements from the list.

## Key takeaways
- - -

- Lists are useful for storing an ordered history (like moves in a game).
- Use `append` to record new actions.
- Use `pop` to implement “undo” by removing the last action.
- Use `clear` to implement “restart” by resetting the history.
