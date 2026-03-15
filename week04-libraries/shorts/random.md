# The `random` Module
- - -

This short introduces Python’s built-in `random` module, which you can use to add **chance** and **randomness** to your programs.

The examples use a small “deck” of cards:

- `["jack", "queen", "king"]`

## Importing `random`
- - -

To use the module, you import it:

- `import random`

Then you can call functions like `random.choice(...)`, `random.sample(...)`, etc.

## `random.choice(seq)`
- - -

`random.choice(seq)` returns **one random element** from a sequence (like a list).

Example idea:

- choose one card from the deck
- print it

Running the program repeatedly will give different results by chance.

## `random.choices(seq, k=...)`
- - -

`random.choices` (plural) lets you choose **multiple elements** from a list.

- `k` = how many items you want

Important behavior:

- `choices` samples **with replacement**
- meaning the same item can appear more than once

Example observation:

- you might get `"queen", "queen"` even though the deck only has one queen, because each pick is independent.

## `random.sample(seq, k=...)`
- - -

`random.sample` chooses **multiple items without replacement**.

- results are unique (no duplicates)
- like dealing cards from a deck: once a card is taken, it’s not available again

So with the deck `["jack", "queen", "king"]` and `k=2`, you’ll always get two different cards.

## Weighting outcomes with `weights` (for `choices`)
- - -

`random.choices` supports a `weights` argument.

- `weights` is a list of numbers
- same length as the list of options
- higher weight means higher chance of being chosen

Example idea:

- make `"jack"` much more likely than `"queen"` or `"king"`
- or even force `"jack"` to happen almost always by giving it a weight and giving others zero

This lets you “bias” randomness.

## Debugging randomness with `random.seed`
- - -

Randomness can make debugging hard because outputs change each run.

To make results repeatable, you can set a **seed**:

- `random.seed(n)`

If the seed is the same every run, the random results become predictable:

- same seed → same sequence of “random” outcomes

This is useful for:

- testing
- debugging
- reproducing bugs reliably

## Key takeaways
- - -

- `random.choice(seq)` → one random element
- `random.choices(seq, k=...)` → multiple picks **with replacement** (duplicates possible)
- `random.sample(seq, k=...)` → multiple picks **without replacement** (unique)
- `weights` can bias probabilities in `choices`
- `random.seed(n)` makes randomness repeatable for debugging
