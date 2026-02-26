# CS50P Short: While Loops
- - -

This short explains **while loops** using a real-world example: checking soil moisture to decide when to water a plant.

## Motivation: Watering a plant
- - -

A plant should be watered when the soil is “dry enough”.

- Soil moisture can be measured as a **percentage**
- In the example, soil is considered **dry** when moisture is **20% or less**
- The goal: keep checking moisture until it is time to water

A helper function (called `sample` in the short) is assumed to exist:

- it “samples” the soil (pretend this happens once per day)
- it returns the current moisture percentage

You don’t need to know how that function works for this short.

## The problem with checking only once
- - -

If a program samples moisture one time and prints it, it only tells you the moisture **today**.

But you want something more useful:

- keep checking again and again
- stop as soon as the soil is dry enough
- then tell you: **time to water**

This is exactly the situation where a **while loop** is a good fit.

## What a while loop is for
- - -

A `while` loop repeats a block of code **while a condition is true**.

Use a `while` loop when:

- you want to repeat something
- but you **don’t know in advance** how many times it will repeat
- you do know the condition that should eventually stop it

In this example:

- keep looping **while moisture is greater than 20**
- stop when moisture is **20 or less**

## How the loop works in this scenario
- - -

Conceptually:

1. Take an initial sample
2. Print the moisture
3. While the soil is still “wet enough” (`moisture > 20`):
   - sample again (next day)
   - print the moisture again
4. When the condition becomes false (`moisture <= 20`):
   - exit the loop
   - print a message like “time to water”

Because the moisture can change unpredictably (weather, sun, etc.), you don’t know whether it will take:

- 2 days
- 3 days
- 6 days
- …

But the while loop stops correctly as soon as the condition is no longer true.

## Tracking how many days passed
- - -

To make the output more informative, the short adds a `days` counter:

- start at day `0`
- each time the loop repeats, increase `days` by `1`
- print the day number along with the moisture reading

This shows clearly that different runs might take different numbers of “days” until the soil becomes dry enough.

## Key takeaways
- - -

- Use a **while loop** when you want to repeat something and you **don’t know how many repetitions** will be needed.
- The loop continues as long as the condition is **true**.
- As soon as the condition becomes **false**, the loop stops automatically.
- Adding a counter (like `days`) can help you understand how many iterations happened.
