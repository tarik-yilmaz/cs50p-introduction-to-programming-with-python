# Einstein
- - -

Even if you haven’t studied physics (recently or ever!), you might have heard that $E=mc^2$, wherein $E$ represents energy 
(measured in Joules), 𝑚 represents mass (measured in kilograms), and 𝑐 represents the speed of light (measured 
approximately as 300000000 meters per second), per [Albert] (https://en.wikipedia.org/wiki/Albert_Einstein) et al. Essentially, the formula means that mass and energy are equivalent.

In a file called `einstein.py`, implement a program in Python that prompts the user for mass as an integer (in kilograms) and 
then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.

**Hints**
- Recall that `input` returns a `str`, per [doc python functions] (https://docs.python.org/3/library/functions.html#input).
- Recall that `int` can convert a `str` to an `int`, per [doc python functions] (https://docs.python.org/3/library/functions.html#int).
- Recall that Python comes with several built-in functions, per [doc python function] (https://docs.python.org/3/library/functions.html).

# Before You Begin
- - -

Execute `cd` by itself in your terminal window. You should find that your terminal window’s prompt resembles the below:

```text
$
```

Next execute

```text
mkdir einstein
```

to make a folder called `einstein` in your codespace.

Then execute

```text
cd einstein
```

to change directories into that folder. You should now see your terminal prompt as `einstein/ $`. You can now execute

```text
code einstein.py
```

to make a file called `einstein.py` where you'll write your program.

# How to Test
- - -

Here’s how to test your code manually:

- Run your program with `python einstein.py`. Type `1` and press Enter. Your program should output:

```text
90000000000000000
```

- Run your program with `python einstein.py`. Type `14` and press Enter. Your program should output:

```text
1260000000000000000
```

- Run your program with `python einstein.py`. Type `50` and press Enter. Your program should output

```text
4500000000000000000
```

You can execute the below to check your code using `check50`, a program that CS50 will use to test your code when you submit. 
But be sure to test it yourself as well!

```text
check50 cs50/problems/2022/python/einstein
```

Green smilies mean your program has passed a test! Red frownies will indicate your program output something unexpected. 
Visit the URL that `check50` outputs to see the input `check50` handed to your program, what output it expected, and what 
output your program actually gave.

# How to Submit
- - -

In your terminal, execute the below to submit your work.

```text
submit50 cs50/problems/2022/python/einstein
```