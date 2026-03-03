# Debugging
- - -

This short introduces **debugging**: how to find and fix bugs (mistakes) in your code. It demonstrates two common approaches:

- debugging with `print`
- debugging with a built-in debugger (VS Code)

## What is a bug?
- - -

A **bug** is an error in your program.

Common types:

- **Syntax errors**: the program doesn’t run at all (e.g., missing quotes, missing parentheses).
- **Logical errors**: the program runs, but produces the wrong output.

If reading your code top-to-bottom doesn’t reveal the issue, you can use tools to inspect what the program is doing step by step.

## Example problem: Mario-style pyramid
- - -

Goal: print a “pyramid” of height `n` using `#` characters.

For `n = 3`, expected output is:

- 1 `#`
- 2 `#`
- 3 `#`

A sample program asks the user for `height` and then calls a function like `pyramid(height)`.

Inside `pyramid(n)`, a `for` loop iterates `n` times and prints a line of `#` characters each iteration.

## Debugging Tool #1: Print debugging
- - -

A quick way to debug is to temporarily **print values** while the program runs.

Example idea:

- print the loop counter (`i`)
- print the output next to it

This helps you confirm what values your variables actually have when the program produces wrong output.

### What the print debug reveals

If the loop variable `i` starts at `0`, then printing `"#" * i` prints:

- `"#" * 0` → prints nothing (blank line)
- `"#" * 1` → one `#`
- `"#" * 2` → two `#`

So for `n = 3`, you get:

- blank line
- `#`
- `##`

That explains why the pyramid looks “too short”.

### Fixing the off-by-one bug

Because the loop starts at `0`, you need one more `#` than `i` in each row.

Conceptually:

- use “`i + 1` hashes” instead of “`i` hashes”

After fixing, the pyramid prints correctly.

### Important note

Print debugging is usually **temporary**:

- you add prints to inspect values
- then remove them once you understand the bug

It’s great for quick checks, but can become messy in larger programs.

## Debugging Tool #2: The VS Code debugger
- - -

When programs get larger, print statements can be tedious. A debugger helps you inspect the program **without** adding print statements everywhere.

### Breakpoints

A **breakpoint** tells the debugger:

- “Pause execution just before this line runs.”

In VS Code, you can click next to a line number to set a breakpoint (a red dot).

### Running in debug mode

Instead of running the program normally, you use **Run and Debug**.

When execution reaches the breakpoint, the program pauses and you can:

- inspect variables (locals and globals)
- step through the code line by line

### Stepping controls

Common debugger actions:

- **Continue**: run until the next breakpoint (or program ends)
- **Step Into**: enter the next function call (useful for your own functions)
- **Step Over**: execute the current line without entering called functions
  - useful for built-in functions like `input`, `int`, `range`, `print`

### Watching variables change

As you step through:

- you can see when variables are created
- you can see their current values
- you can observe the loop counter `i` becoming `0`, then `1`, then `2`, ...

This makes it easier to notice mistakes like:

- printing `0` hashes first (blank line)
- off-by-one logic errors

## Key takeaways
- - -

- Bugs can be **syntax errors** (won’t run) or **logic errors** (runs but wrong output).
- `print` is a simple, effective first tool for debugging.
- A debugger (like in VS Code) lets you:
  - pause execution with breakpoints
  - step through code
  - inspect variables live
- Use **Step Into** for your own code and **Step Over** for built-ins.
- Debugging becomes easier when you can see what the computer is actually doing.
